# Phase 5 – App & Report (Likhith + Dorababu, weeks 11–16)

## Web app

A small Flask app with three pages. It shows no experiment results; those belong in the report.

| Page | What it does |
|---|---|
| Home | Explains the idea with one example you can switch on and off |
| Try it | Describe the code, choose one of the four ways to ask (P0–P3) and get code from Gemini, or compare all four in tabs (four Gemini requests) |
| About | The project, the team and the base paper |

```powershell
.venv/Scripts/python Phase_5_App_and_Report/app.py      # then open http://127.0.0.1:5000
python -m pytest Phase_5_App_and_Report                 # offline checks, no API calls
```

The app needs `GEMINI_API_KEY` in `.env`. It uses Gemini only, because Groq's daily limit is needed for the experiment. Generated code is shown, not run or scanned. The P4 feedback loop can be added as a fifth way to ask once Phase 4 is built.

Fonts are stored in `static/fonts` so the app looks the same without internet: Familjen Grotesk and Red Hat Mono, both under the SIL Open Font License.

## Report

Charts, CSV/PDF export, final report and PPT, from `results.db`.

Show raw scanner counts separately from unique, manually reviewed findings. Include scanner provenance and limitations, functional pass rate, remediation success rate and regression rate. Describe High = 3, Medium = 2, Low = 1 as project-defined experimental weights and show raw severity counts alongside the weighted score.

Use the result wording “No unresolved findings detected by the configured security scanners.”
