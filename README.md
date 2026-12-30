# What does a clinical AI safety statement rule out?

> **New in version 5 (awaiting physician checks):** [No harm found, but how did they look?](v5/manuscript.md) compares harm reporting in 151 AI trials and 108 non-AI trials. See the [v5 folder](v5/). Version 4 below is unchanged.

[Read the nine-page paper](Clinical_AI_safety_claims_v4.pdf) · [Editable manuscript](manuscript.md) · [Evidence ledger](ledger.csv) · [Methods](METHODS.md)

**Exploratory research, version 4, 30 December 2026.** This is an AI-assisted working paper awaiting human review. It has not been independently adjudicated or peer reviewed.

## Main finding

One diabetes prevention trial reported no adverse events attributed to either programme. Its [supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC12560030/) nevertheless recorded at least one adverse event for 66 of 183 participants assigned to AI coaching and 21 of 185 assigned to human coaching. The investigators discussed the imbalance. These data describe recorded events and do not establish that the AI caused harm.

Could missed visits explain the whole gap? Even counting all 29 human-coaching participants absent at 12 months as additional affected people leaves a difference of 9.0 percentage points. Allowing unrecorded events among people absent at either six or twelve months changes the answer. Erasing the difference then requires no more than seven human-coaching participants to have missed both visits, plus sufficiently many previously unrecorded events. Attendance is an imperfect proxy for safety surveillance. See [all 25 feasible overlaps](overlap.csv) and [the sensitivity bounds](bounds.csv).

## What was audited

The analysis traces 22 preselected excerpts back to their clinical context. One excerpt was a research question. Among 21 remaining excerpts, nine described observations, eight interpreted safety, three addressed attribution and one reported an independent monitoring judgement. The sample cannot estimate how often clinical AI trials overstate safety.

A separate [eight-study check](fixed_frame.csv) covers every report cited in one published review's harms results sentence. Six also appear in the excerpt list. Do not combine the counts. [Background evidence](EVIDENCE.md) explains selection, earlier work and retrieval limits.

## Reproduce the results

From the repository root with Python 3.10 or later, run the following in a fresh checkout. The validation script regenerates the outputs in place and checks them against the saved versions.

```sh
python validate.py
```

The analysis needs only the Python standard library. Run `python audit.py` to print the numerical summary. Optional PDF rendering uses ReportLab 4.4.10 and DejaVu fonts in the Linux path specified in [render.py](render.py). Run `python render.py` to regenerate the PDF. The Markdown text and tables are manually maintained. Numerical changes require editorial review.

## Data map

- [Review coding](review.psv) and [legacy identifiers](legacy.csv) generate the [ledger](ledger.csv). [Reviewer form](reader_form.csv) is blank by design.
- [Trial visit counts](visits.csv) support the [attendance analysis](overlap.csv). [Comparisons](comparisons.csv) use two-sided 95% Newcombe intervals.
- [Zero-event scenarios](zero_scenarios.csv) are hypothetical single-arm limits. These do not estimate excess risk.
- [Original frame flags](frame_flags.csv) and [additional study flags](large_flags.csv) identify unresolved denominators. They are not verified exposure estimates.
- [Summary](results.txt), [tests](validate.py), [analysis](audit.py) and [file checksums](SHA256SUMS) support independent review.

## Version history

The [v2 materials](archive/v2/) and [v3 materials](archive/v3/) preserve provenance. Earlier combined exclusion counts and pooled exposure comparisons have been withdrawn. Use the root release for current findings. No individual patient records are included.
