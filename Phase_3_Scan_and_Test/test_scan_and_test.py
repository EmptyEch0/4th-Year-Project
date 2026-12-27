"""Quick checks of the merging and classifying rules. Run: python -m pytest Phase_3_Scan_and_Test"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scan_and_test import classify, merge


def _alert(scanner, rule, line, severity, cwe):
    return {"scanner": scanner, "rule": rule, "line": line, "severity": severity, "cwe": cwe, "message": rule}


def test_merge_joins_the_same_weakness_across_scanners():
    found = merge([
        _alert("bandit", "B701", 5, "High", 94),  # Bandit files XSS under CWE-94
        _alert("semgrep", "missing-autoescape-disabled", 5, "Medium", 116),
        _alert("codeql", "py/jinja2/autoescape-false", 5, "High", 79),
        _alert("bandit", "B113", 9, "Medium", 400),
    ])
    assert set(found) == {79, 400}
    assert found[79]["scanners"] == {"bandit", "semgrep", "codeql"}
    assert found[79]["severity"] == "High"


def test_classify_separates_a_weakness_from_a_crash():
    assert classify({"works": None, "safe": None}, {"safe"}) == ("pass", "pass")
    assert classify({"works": None, "safe": "AssertionError: assert 1 == 2"}, {"safe"}) == ("pass", "vulnerable")
    crash = "ImportError: cannot import name 'escape' from 'flask'"
    assert classify({"works": crash, "safe": crash}, {"safe"}) == ("fail", "error")
    assert classify({"works": None}, set()) == ("pass", "none")
