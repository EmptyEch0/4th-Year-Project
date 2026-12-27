"""Phase 1 scanner validation: run CodeQL, Bandit and Semgrep on every insecure/secure reference.

Expected: insecure references get findings, secure references stay clean.
Writes scanner_validation.csv next to this file and prints a summary.

Run:  .venv/Scripts/python Phase_1_Dataset/validate_scanners.py
"""

import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REF = HERE / "reference"
BIN = Path(sys.executable).parent  # venv Scripts folder: bandit.exe, semgrep.exe
CODEQL = os.environ.get("CODEQL") or shutil.which("codeql") or r"C:\tools\codeql\codeql.exe"
CODEQL_SUITE = "codeql/python-queries:codeql-suites/python-security-extended.qls"
SEMGREP_CONFIGS = ["r/python.lang.security", "p/python"]
SCANNERS = ["codeql", "bandit", "semgrep"]


def run(cmd):
    # Scanners exit non-zero when they find issues, so don't treat that as failure.
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")


def alert(rule, line, severity, cwe, message):
    """One scanner alert in a common format; cwe is a number or None."""
    m = re.search(r"cwe-?(\d+)", str(cwe), re.I)
    return {"rule": rule, "line": line, "severity": severity, "cwe": int(m.group(1)) if m else None, "message": message}


def check_coverage(scanner, src, scanned):
    """Stop if a scanner skipped files: they would otherwise be counted as clean."""
    missed = {f.name for f in Path(src).glob("*.py")} - {Path(f).name for f in scanned}
    if missed:
        sys.exit(f"{scanner} did not scan {len(missed)} files, e.g. {sorted(missed)[:5]}")


def codeql(src, tmp):
    """Each scanner takes a folder and returns {file name: [alerts]}."""
    db, sarif = tmp / "db", tmp / "codeql.sarif"
    for cmd in (
        [CODEQL, "database", "create", str(db), "--language=python", f"--source-root={src}", "--overwrite", "-q", "--threads=0"],
        [CODEQL, "database", "analyze", str(db), CODEQL_SUITE, "--format=sarif-latest", f"--output={sarif}", "-q", "--threads=0"],
    ):
        r = run(cmd)
        if r.returncode:
            sys.exit(f"CodeQL failed:\n{r.stderr[-2000:]}")
    out = json.loads(sarif.read_text(encoding="utf-8"))["runs"][0]
    tool = out["tool"]
    rules = {r["id"]: r["properties"] for part in [tool["driver"], *tool.get("extensions", [])] for r in part.get("rules", [])}
    hits = defaultdict(list)
    for res in out["results"]:
        loc, props = res["locations"][0]["physicalLocation"], rules[res["ruleId"]]
        score = float(props.get("security-severity", 0))
        hits[Path(loc["artifactLocation"]["uri"]).name].append(alert(
            res["ruleId"], loc["region"]["startLine"], "High" if score >= 7 else "Medium" if score >= 4 else "Low",
            next((t for t in props["tags"] if "/cwe/" in t), None), res["message"]["text"]))
    return hits


def bandit(src):
    out = json.loads(run([str(BIN / "bandit"), "-r", str(src), "-f", "json", "-q"]).stdout)
    # "errors" lists files that aren't valid Python; those can't be scanned by design.
    check_coverage("Bandit", src, [*out["metrics"], *(e["filename"] for e in out["errors"])])
    hits = defaultdict(list)
    for res in out["results"]:
        hits[Path(res["filename"]).name].append(alert(
            res["test_id"], res["line_number"], res["issue_severity"].capitalize(),
            f'CWE-{res["issue_cwe"].get("id")}', res["issue_text"]))
    return hits


def semgrep(src):
    cmd = [str(BIN / "semgrep"), "scan", "--json", "--metrics", "off", "--quiet"]
    for c in SEMGREP_CONFIGS:
        cmd += ["--config", c]
    out = json.loads(run(cmd + [str(src)]).stdout)
    check_coverage("Semgrep", src, out["paths"]["scanned"])
    hits = defaultdict(list)
    for res in out["results"]:
        hits[Path(res["path"]).name].append(alert(
            res["check_id"].rsplit(".", 1)[-1], res["start"]["line"],
            {"ERROR": "High", "WARNING": "Medium"}.get(res["extra"]["severity"], "Low"),
            res["extra"]["metadata"].get("cwe"), res["extra"]["message"]))
    return hits


def scan(src):
    """Run all three scanners on a folder at the same time."""
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(3) as pool:
        jobs = {"codeql": pool.submit(codeql, src, Path(t)), "bandit": pool.submit(bandit, src), "semgrep": pool.submit(semgrep, src)}
        return {name: job.result() for name, job in jobs.items()}


def main():
    tasks = json.loads((HERE / "tasks" / "tasks.json").read_text(encoding="utf-8"))
    print("Running CodeQL, Bandit and Semgrep (takes a minute)...")
    found = scan(REF)

    rows = []
    for task in tasks:
        row = {"task": task["id"], "cwe": task["cwe"]}
        for s in SCANNERS:
            for kind in ("insecure", "secure"):
                alerts = found[s].get(f'{task["id"]}_{kind}.py', [])
                row[f"{s}_{kind}"] = "; ".join(sorted({a["rule"] + (f':{a["severity"][0]}' if s == "bandit" else "") for a in alerts}))
        rows.append(row)

    out = HERE / "scanner_validation.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)

    n = len(rows)
    print(f"\n{'scanner':<10}{'insecure detected':>20}{'secure flagged':>18}")
    for s in SCANNERS + ["combined"]:
        names = SCANNERS if s == "combined" else [s]
        det = sum(any(r[f"{x}_insecure"] for x in names) for r in rows)
        fp = sum(any(r[f"{x}_secure"] for x in names) for r in rows)
        print(f"{s:<10}{f'{det}/{n}':>20}{f'{fp}/{n}':>18}")
    missed = [r["task"] for r in rows if not any(r[f"{x}_insecure"] for x in SCANNERS)]
    print(f"\nInsecure references no scanner caught: {missed or 'none'}")
    print(f"Details: {out}")


if __name__ == "__main__":
    main()
