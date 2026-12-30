# Safety claims in clinical AI trials: dataset and code (30 December 2026)

Run `python analyse.py` (needs scipy). It writes the out_*.csv files and results.txt.

- claims.csv: 22 reassuring safety statements, quotes, links and event counts. n1 is the count used for the limit.
- large_trials.csv: 29 AI trials above 1,609 participants, encounters or images. "contact" is the closest count of people the AI reached.
- frame_a_v2.csv: recoding of the 50 participant-level reports in the first draft. frame_a_original.csv is the first draft's input, unchanged.
- read: full, abstract, secondary or metadata. harm_method "none" means none found in the main text; supplements were not opened.
- arm_basis "half assumed" means the AI-arm size was not found and enrolment was halved.

Coding was AI-assisted, single reader, not yet verified by a physician. Check quotes against the linked papers before use.
