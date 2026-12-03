# Phase 4 – Feedback Loop (Sharath + Dorababu, weeks 9–10)

P0–P3 are independent experimental conditions. P4 is the iterative feedback condition: scan → triage and review findings → remediation prompt → regenerate, for at most 3 rounds. Use the same coding tasks, model, temperature and test suite across all conditions. Run all tasks × P0–P4 × models × 3 runs for the experiment; the user-facing demo defaults to P4.

Stop feedback when no unresolved findings remain from the configured scanners or the round limit is reached. Report the result as “No unresolved findings detected by the configured security scanners,” not “vulnerability-free.”

Output: complete raw and reviewed findings, functional results, and run metadata in `results.db`.
