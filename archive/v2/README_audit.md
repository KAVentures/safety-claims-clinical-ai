# Secondary checks on the two identical v2 uploads

Run python audit_v2.py in the extracted rare_harm_v2 directory after running its analyse.py. This audit supplements the original files. No primary data have been changed. The 22 review tasks flag questions or discrepancies. They do not represent independent clinical adjudication. The numerical summaries reproduce the supplied classifications and should not be used as pooled estimates. The original upper bounds combine different quantities.

For a zero count with true risk p, independent equal ascertainment q, independent participants and no false positives, the probability of observing zero is (1-pq)^n. The minimum q to reach the 0.001 limit is (1-0.05^(1/n))/0.001. Values above one mean impossible. Strict exclusion requires exceeding the boundary. This calculation is hypothetical. It does not repair missing surveillance, clustering, timing or outcome mismatch.

Source checks to prioritise
- Pavel https://pubmed.ncbi.nlm.nih.gov/32861271/
- MASAI compare the quoted 2023 report with the later interval-cancer publication https://pubmed.ncbi.nlm.nih.gov/?term=Gommers+MASAI+interval+cancer+2026
- Tandem trial https://pubmed.ncbi.nlm.nih.gov/37952555/
- CONCERN https://pmc.ncbi.nlm.nih.gov/articles/PMC12818231/
- COLO-DETECT https://eprints.ncl.ac.uk/301001
- Manz https://pmc.ncbi.nlm.nih.gov/articles/PMC9857721/
- Agweyu https://pmc.ncbi.nlm.nih.gov/articles/PMC13472850/

For re-extraction use one record per publication, claim, outcome, population and time window. Preserve original language, location, protocol and supplement evidence, ascertainment and missingness, actual unit of analysis, original effect measure and interval, and rationale for matching. Distinguish observation, attribution, broad safety conclusions and formal noninferiority. Use an unresolved category when matching fails.
