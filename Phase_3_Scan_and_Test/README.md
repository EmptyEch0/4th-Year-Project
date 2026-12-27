# Phase 3 – Scan & Test (Vijay, weeks 6–8)

CodeQL is the primary scanner when integration is feasible; Bandit and Semgrep provide complementary Python checks. If CodeQL cannot be integrated within the timeline, Bandit and Semgrep become the primary configured scanners and the report describes this as a lightweight methodological extension.

Normalize findings, deduplicate overlaps, map CWEs, prioritize by severity and manually review unique findings used in the main evaluation. Preserve raw per-scanner counts and provenance. Run pytest in a sandbox with a timeout.

Input: generated code. Output: raw alerts, triaged and reviewed findings, and functional pass/fail saved in `results.db`. Static analysis limitations, including possible false positives and false negatives, must be reported.

## How to use

```powershell
.venv/Scripts/python Phase_3_Scan_and_Test/scan_and_test.py              # evaluates new outputs only, safe to re-run
.venv/Scripts/python Phase_3_Scan_and_Test/scan_and_test.py --redo T09   # evaluate a task again after changing its test
.venv/Scripts/python Phase_3_Scan_and_Test/scan_and_test.py --approve 12 # test a held output after reading its code
```

| Table in `results.db` | Contents |
|---|---|
| `alerts` | every raw scanner alert: scanner, rule, line, severity, CWE |
| `evaluations` | functional and security test result per output; `security = vulnerable` only if the code ran and showed the weakness |
| `findings` | alerts about the same weakness in one output merged into one, weighted High 3, Medium 2, Low 1; `on_target` = the CWE the task was written for |

**Manual review:** open `review.csv`, put `real` or `false` in the `verdict` column, save, close it and run the script again. The prompt and model are left out so the review stays unbiased. Findings marked `false` drop out of the summary.

**Limits:** tests run in a separate process with a time limit and temporary folder, not a real sandbox. Outputs that make risky calls (shell commands, file deletion) are held until someone approves them. The tests ran on Windows, so Linux-only code (e.g. `os.statvfs`) counts as not working.
