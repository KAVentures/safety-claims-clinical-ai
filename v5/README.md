# No harm found, but how did they look? (version 5, 31 December 2026)

Exploratory comparison of harm reporting in 150 clinical AI trials and 106 non-AI trials of non-drug care. Coded by two AI systems, Claude and ChatGPT. No independent human check.

- `manuscript.md`: the paper
- `trials.csv`: one row per trial with PMC ID, link, first coding (Claude) and the quoted safety statement
- `second_coder.csv`: second coding (ChatGPT), as received; `second_coder_draft.csv` is its earlier version
- `compare_coders.py` and `coder_agreement.txt`: agreement, and the comparison repeated with the second coding alone
- `harm_direction.csv`: harm numbers for the 28 AI trials that gave results by group
- `corrections.csv`: every first code changed after re-reading or comparison, with the reason
- `excluded.txt`: candidates that were excluded or could not be opened
- `analyse.py`: run `python analyse.py` in this folder (needs scipy); output is saved in `results.txt`
- `coding_form.xlsx`: the blank coding form. Four of its 260 rows were later excluded.

Notes on the columns:

- `working_label` is our short name, not the published title. Use the link to identify a paper.
- `methods` is yes, partial or no. "no" means not found in the main text, not that harms were not collected.
- `reassuring` is yes when the paper says the intervention was safe, or that no adverse, serious or related events occurred in the trial.
- `ai_type` is `unclear` when the paper does not say.
- `domain` was assigned by us from the topic of the trial.

The author confirmed the diabetes trial adverse event counts against Supplement 2, eTable 20a.
