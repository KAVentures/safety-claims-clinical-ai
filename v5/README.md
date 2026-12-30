# No harm found, but how did they look? (version 5, 30 December 2026)

Exploratory comparison of harm reporting in 151 clinical AI trials and 108 non-AI trials of non-drug care. Coded first by Claude, then by the physician author with ChatGPT drafting the answers. No independent physician check yet.

- `manuscript.md`: the paper
- `trials.csv`: one row per trial with PMC ID, link, coding and the quoted safety statement
- `corrections.csv`: every code changed after a second reading or a consistency check, with the reason
- `excluded.txt`: candidates that were excluded or could not be opened
- `analyse.py`: run `python analyse.py` in this folder (needs scipy); output is saved in `results.txt`
- `second_coder.csv`: coding by the physician author with ChatGPT, as received (its notes still read "AI draft")
- `compare_coders.py` and `coder_agreement.txt`: agreement, and the comparison repeated with the second coder alone
- `physician_check_form.xlsx`: blank form for two physicians, without the AI coding. Rows 1 to 60 are a random sample; start there. Skip PMC9873107 (row 49), which was excluded after the form was made.

Notes on the columns:

- `working_label` is our short name, not the published title. Use the link to identify a paper.
- `methods` is yes, partial or no. "no" means not found in the main text, not that harms were not collected. A safety committee mentioned without further detail is partial.
- `reassuring` is yes when the paper says the intervention was safe, or that no adverse, serious or related events occurred in the trial.
- `ai_type` is `unclear` when the paper does not say.
- `domain` was assigned by us from the topic of the trial.

The physician author confirmed the diabetes trial adverse event counts against Supplement 2, eTable 20a. Quotes still need checking.
