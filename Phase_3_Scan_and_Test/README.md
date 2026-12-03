# Phase 3 – Scan & Test (Vijay, weeks 6–8)

CodeQL is the primary scanner when integration is feasible; Bandit and Semgrep provide complementary Python checks. If CodeQL cannot be integrated within the timeline, Bandit and Semgrep become the primary configured scanners and the report describes this as a lightweight methodological extension.

Normalize findings, deduplicate overlaps, map CWEs, prioritize by severity and manually review unique findings used in the main evaluation. Preserve raw per-scanner counts and provenance. Run pytest in a sandbox with a timeout.

Input: generated code. Output: raw alerts, triaged and reviewed findings, and functional pass/fail saved in `results.db`. Static analysis limitations, including possible false positives and false negatives, must be reported.
