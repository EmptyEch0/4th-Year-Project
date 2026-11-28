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

## Prompts we're comparing

| ID | Prompt |
|----|--------|
| P0 | Just the task (baseline) |
| P1 | "You are a security engineer..." |
| P2 | Task + list of CWEs to avoid |
| P3 | Think through the risks first, then write the code |
| P4 | P1 + real scanner output, repeated until clean |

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
3_Workflow_Diagram/                     the diagram above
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
