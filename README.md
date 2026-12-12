<<<<<<< HEAD
# Job board application analysis
July–September 2026 | Synthetic dataset

## Reproduce
Use Python 3.10+ in this folder. Run `python -m pip install -r requirements.txt` then `python analysis.py`. The script prints validation and results and regenerates five CSV tables and the chart. The original CSV is unchanged. `manager_note.pdf` summarizes the findings.

## Method
Remove six exact duplicate rows; verify unique application IDs. Normalize nine work-mode labels. Keep 15 missing sources as Unknown, report separately, and exclude from named-source rankings. Parse dates and validate steps, stipends, reply days and hiring funnel. Keep missing reply times as no reply yet (234 after deduplication). Hires per 100 = hires / applications * 100; completion groups use 4 versus 0–3 steps. Paid means stipend > 0. Reply times are calculated only among respondents; no-reply rates use all applications in each pay group. Category comparisons include counts to expose small samples. Exploratory tests assume independent applications and are not causal evidence. No snapshot date or applicant identifiers are provided.

## AI disclosure
ChatGPT generated the Python analysis, chart code, documentation and first draft of the manager note, and executed the analysis on the supplied synthetic CSV. It adjusted cleaning to observed duplicates, missing sources and inconsistent work-mode labels, and retained missing replies. No external data was used. The submitting candidate should independently rerun and review the work and document any changes they personally make before submission.
=======
# Job-Analysis
>>>>>>> b8d69d4f39f88a88c39d77bf96fc6b5b0ffe86e3
