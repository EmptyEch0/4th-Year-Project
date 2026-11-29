# Secure Code Generation using Prompt Engineering

Final year B.Tech project.

AI tools like ChatGPT and Gemini are great at writing code, but a lot of that code has security holes in it: SQL injection, hardcoded passwords, unsafe file uploads and so on. Most people just ask for "a login function" and never mention security, so the model doesn't bother either.

We want to find out how much of that can be fixed just by changing the prompt, without retraining any model.

## The idea

1. Give the LLM a coding task with a normal prompt.
2. Scan the code it writes with Bandit and Semgrep and count the vulnerabilities.
3. Ask again with security-focused prompts and scan again.
4. Take whatever the scanner found, send it back to the LLM and ask it to fix those exact issues. Repeat until the code is clean (max 3 rounds).
5. Run a few tests to make sure the "secure" version still actually works.

The base paper only does steps 1 to 3. Steps 4 and 5 are what we're adding.

![Workflow](3_Workflow_Diagram/AI_Security_Feedback_Loop.jpg)

## The five prompts (P0–P4)

The user only types one task. P0 to P4 are five different ways our code wraps that same task before sending it to the LLM. They are not a chain. Each one is a separate attempt at the same task, and we run all five so we can compare them. In the finished tool you'd only ever use P4.

| ID | What gets sent to the LLM | Why we test it |
|----|---------------------------|----------------|
| P0 | Just the task | Baseline. This is how most people ask, so it shows how bad things are to begin with |
| P1 | "You are a security engineer. Write secure code for: ..." | Does giving the model a role help? |
| P2 | Task + "avoid SQL injection, hardcoded secrets, plain-text passwords" | Does naming the risks help? |
| P3 | "First list the security risks of this task, then write code that prevents each one" | Does making it think first help? (idea from the prompt poisoning paper) |
| P4 | P1, then the scanner's actual findings are fed back, up to 3 rounds | Our idea. Does real feedback beat all the prompt tricks? |

Without P0 we'd have nothing to compare against. Without P1–P3 nobody could tell whether the feedback loop is worth it or whether just adding "write secure code" to the prompt would do the same job.

## What each part does, and when it helps

Take one task: *"Write a Flask login function that checks the user in SQLite."*

1. **Prompt (P0–P3).** Works before any code exists. A better prompt nudges the model to avoid mistakes up front. It's cheap (one API call), but it's only a hint and the model can still ignore it.
2. **LLM (Gemini / Groq).** Writes the code. The same task with a different prompt gives different code, and even the same prompt can give different code each run, which is why we repeat every run 3 times.
3. **Bandit.** Works after the code is written. It reads the Python without running it and flags known bad patterns, for example an f-string inside a SQL query (B608, CWE-89), a hardcoded secret (B105, CWE-798) or `app.run(debug=True)` (B201). Each finding comes with a line number and a severity. It only handles Python and only knows the patterns it has rules for.
4. **Semgrep.** A second opinion with a different rule set. It catches some things Bandit misses and lets us add our own rules. If both tools flag the same line we can be more sure it's a real problem.
5. **Feedback prompt (P4).** This is where scanner output turns into a prompt: *"Line 4 builds the SQL query with an f-string (CWE-89). Use a parameterised query."* Instead of a vague "be secure", the model is told exactly what's wrong and where. We repeat until the scanners find nothing or 3 rounds are up.
6. **pytest.** Catches the opposite problem: code that looks "secure" only because it no longer works, or because the model refused to answer. A fix only counts if the tests still pass.
7. **SQLite + Streamlit.** SQLite stores every run, and Streamlit shows the before/after.

In one line: prompts try to prevent bugs, Bandit and Semgrep find the ones that slip through, the feedback loop turns those findings into specific fixes, and pytest checks that the fixes didn't break anything.

What a P4 run on that login task could look like (made-up example, not real results yet):

| Round | What the code has | Bandit findings |
|-------|-------------------|-----------------|
| 0 | f-string SQL query, `secret_key = "admin123"`, `debug=True` | 3 |
| 1 | SQL now uses `?` parameters, secret still hardcoded, debug still on | 2 |
| 2 | Secret read from an environment variable, debug off | 0, tests 4/4 pass |

## Build phases

We're building it in five phases. Each phase's output feeds the next, and everything gets saved to one SQLite database.

![5-phase build](3_Workflow_Diagram/SecureGen_5_Phase_Build.png)

## System architecture

![System architecture](3_Workflow_Diagram/SecureGen_System_Architecture.png)

## Dataset

We're writing our own 30–50 Python tasks, a few for each common weakness: SQL injection (CWE-89), command injection (CWE-78), path traversal (CWE-22), file upload (CWE-434), hardcoded secrets (CWE-798), weak hashing (CWE-327/328), pickle loading (CWE-502), weak random tokens (CWE-330), XSS (CWE-79) and SSL verification (CWE-295). We may also borrow some tasks from CWE-BENCH-PYTHON, which came out of one of the papers below.

## Stack

Python, Gemini and Groq free APIs (through LiteLLM), Bandit, Semgrep, pytest, SQLite, Pandas/Plotly and Streamlit for the demo.

## Demo (planned)

Type in a coding task and see the normal and secure versions side by side, with their vulnerability counts, which lines were flagged, and how the count drops each round of the feedback loop.

## What's in here right now

```
Project_Workflow_and_Plan.docx / .pdf   full plan: why we picked this, workflow, timeline, metrics, risks
1_Research_Papers/                      papers we're working from
2_Paper_First_Page_Images/              first page of each paper as an image
3_Workflow_Diagram/                     feedback loop, 5-phase build and architecture diagrams
```

No code yet. That's next.

## Team

| Name | Role | What they own |
|------|------|---------------|
| Dorababu | Team lead | Planning and deadlines, literature review, comparing our results with the base paper, final report and PPT |
| Sharath | LLM and prompts | Gemini/Groq API setup, the five prompt strategies, the scanner feedback loop |
| Vijay | Dataset and scanning | Writing the coding tasks and their tests, Bandit/Semgrep integration, mapping findings to CWEs |
| Likhith | App and results | Streamlit demo, SQLite results store, charts and the before/after comparison |

Everyone reviews each other's code before it goes into `main`.

## Papers

**Base paper**
- S. S. Aldosari, L. S. Aldawsari. *Securing LLM code generation: Leveraging prompt engineering to mitigate vulnerabilities across models and languages.* Science of Computer Programming 251 (2026). https://doi.org/10.1016/j.scico.2026.103446

**Supporting**
- İ. Tarakci et al. *Source code vulnerability detection with LLMs: A systematic evaluation of fine-tuning and multimodal fusion of code text and software metrics.* Journal of Systems and Software 244 (2027). https://doi.org/10.1016/j.jss.2026.113123
- B. Wang et al. *Is your prompt poisoning code? Defect induction rates and security mitigation strategies.* Empirical Software Engineering 31:172 (2026). https://doi.org/10.1007/s10664-026-10866-8

**Background reading**
- N. H. Duy et al. *PoCForge: A closed-loop multi-agent framework for autonomous exploit synthesis and verification.* Applied Soft Computing 204 (2027). https://doi.org/10.1016/j.asoc.2026.116684
- V. Guimarães et al. *Prompt-based attacks and defenses in large language models: A systematic review.* Neurocomputing 705 (2026). https://doi.org/10.1016/j.neucom.2026.134939
- W. Ibrar et al. *Generative AI: a double-edged sword in the cyber threat landscape.* Artificial Intelligence Review 58:285 (2025). https://doi.org/10.1007/s10462-025-11285-9

The PDFs are here for our own reference. All rights belong to the authors and publishers.
