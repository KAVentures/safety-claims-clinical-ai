# No harm found, but how did they look? (version 5, 30 December 2026)

Exploratory comparison of harm reporting in 152 clinical AI trials and 108 non-AI trials of non-drug care. AI-assisted, not yet checked by a physician.

- `manuscript.md`: the paper
- `trials.csv`: one row per trial with PMC ID, link, coding and the quoted safety statement
- `corrections.csv`: every code changed after a second reading or a consistency check, with the reason
- `excluded.txt`: candidates that were excluded or could not be opened
- `analyse.py`: run `python analyse.py` in this folder (needs scipy); output is saved in `results.txt`
- `physician_check_form.xlsx`: blank form for two physicians, without the AI coding. Rows 1 to 60 are a random sample; start there.

Notes on the columns:

- `working_label` is our short name, not the published title. Use the link to identify a paper.
- `methods` is yes, partial or no. "no" means not found in the main text, not that harms were not collected. A safety committee mentioned without further detail is partial.
- `reassuring` is yes when the paper says the intervention was safe, or that no adverse, serious or related events occurred in the trial.
- `ai_type` is `unclear` when the paper does not say.
- `domain` was assigned by us from the topic of the trial.

Check before use: the diabetes trial counts (Supplement 2, eTables 9 and 20a), which could not be reopened for this version, and the quotes.
