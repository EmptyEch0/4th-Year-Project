# Phase 1 – Dataset (Vijay, weeks 3–4)

| Folder | What goes here |
|--------|----------------|
| `datasets/` | Raw public benchmarks we borrow tasks from (SecurityEval, LLMSecEval, CWE-BENCH-PYTHON). Read-only, don't edit. |
| `tasks/` | `tasks.json`: our final 30–50 tasks (id, CWE, category, task text, function name) |
| `tests/` | One pytest file per task, checking that the code works |
| `reference/` | `Txx_insecure.py` and `Txx_secure.py` for every task |

Done when every task has tests, configured scanners surface expected issues in insecure references, and manually reviewed findings distinguish insecure and secure references. Keep raw scanner counts and note that a clean scan does not prove security.

## Downloaded benchmarks (not in git)

`datasets/` is git-ignored because these benchmarks have their own licences. Each teammate downloads them locally:

| Dataset | Get it from | Licence |
|---------|-------------|---------|
| SecurityEval | https://github.com/s2e-lab/SecurityEval | none stated |
| LLMSecEval | https://github.com/tuhh-softsec/LLMSecEval | GPL-3.0 |
| CWE-BENCH-PYTHON | Google Drive link in the *Data Availability* section of Wang et al., EMSE 2026 | see their release |

```powershell
cd Phase_1_Dataset/datasets
git clone --depth 1 https://github.com/s2e-lab/SecurityEval.git
git clone --depth 1 https://github.com/tuhh-softsec/LLMSecEval.git
```
