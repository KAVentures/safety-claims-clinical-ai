# What does a clinical AI safety statement rule out?
## A methodological audit of 22 candidate statements
Koyar Afrasyab, M.D., with AI assistance • Author review draft • 30 December 2026

## Abstract
**Objective.** Determine when statements about the safety of clinical artificial intelligence (AI) can support quantitative conclusions about excess patient harm.

**Design.** Exploratory reanalysis of 22 candidate excerpts assembled from review-derived reports and a targeted expansion favouring large studies. We examined the wording, endpoint, denominator and analysis behind each excerpt and revisited the numerical assumptions in an earlier analysis.

**Results.** One excerpt described a research objective. Of 21 remaining excerpts, nine described observations, eight interpreted safety, three addressed attribution and one reported a monitoring judgement. The earlier analysis applied zero-event limits to 17 records. Two zeros were hypothetical and one record was the objective. The other 14 required outcome-specific qualifications. Under a hypothetical model with complete ascertainment, two of the 14 supplied denominators would yield an upper limit below 1 per 1,000. At 50% ascertainment only one would. Neither calculation estimates excess risk against a control arm.

**Example.** In a diabetes prevention trial, investigators attributed no adverse events to either programme. At least one adverse event was nevertheless recorded for 66 of 183 participants referred to AI coaching and 21 of 185 referred to human coaching. The unadjusted difference was 24.7 percentage points (95% confidence interval 16.2 to 32.8). Attribution and occurrence address distinct questions. This exploratory comparison does not establish an AI-related mechanism.

**Conclusion.** Safety statements require different evidence depending on whether they concern occurrence, attribution, monitoring or a comparative claim. A defensible quantitative audit starts by matching each statement to its exact endpoint and population. The sample cannot estimate the prevalence of unsupported claims.

## Why wording matters
An investigator can correctly report that no event was attributed to a device even when several participants experienced serious events. Equally, a monitored population can be too small to exclude a clinically important excess. CONSORT Harms advises documenting how harms are collected and reporting harms irrespective of attribution [1]. We examine what happens when an analyst collapses these distinctions.
---
# Methods
## Sampling and source checks
The input was a fixed list of 22 excerpts from an earlier exploratory dataset. Thirteen came from reports linked to two systematic reviews [2,3], including three common to both. Nine came from a targeted expansion prioritising large trials. Neither the sampling frame nor the selection of individual statements was exhaustive. This was a post hoc methodological study. No protocol was registered.

We searched by article identifiers, study names, source phrases and outcomes. We used primary articles, abstracts, indexed passages and selected supplementary materials. The accompanying ledger records the evidence used and unresolved questions for each row. Material was reviewed by one AI system without independent human extraction. This design tests the internal logic of an existing analysis. It cannot certify full reporting compliance.

## Classification
We assigned each candidate fragment one predominant function. An observation describes events or reports. Attribution links events to an intervention. A signal review reports a monitoring judgement. An interpretation draws a wider inference about safety. We excluded research questions from the count of findings. We classified the supplied excerpt rather than every assertion in its article. For example, a monitoring statement can coexist with a broader conclusion in the same abstract.

For each record we considered the outcome, who was at risk, the observation period, the method of detection and the available comparison. We retained the reported scale for adjusted and subgroup analyses. We did not convert hazard ratios or adjusted odds ratios to absolute differences using a crude control risk.

## Analysis
We reconstructed unadjusted risk differences where two examples had explicit participant counts for both groups. We used two-sided 95% Newcombe intervals combining independent Wilson score limits [4]. These examples were selected to demonstrate the distinction between people and episodes and between occurrence and attribution. They were not prespecified efficacy or safety tests.

We separately examined previous calculations that assumed zero events. Let p be the probability of at least one qualifying event in a fixed period and q the probability of detecting such a case. Assuming independent people, common probabilities and no false positives, the probability of zero detections in n people is (1 − pq)ⁿ. The exact one-sided 95% upper limit is the smaller of 1 and [1 − 0.05^(1/n)] / q. We varied q from 0.10 to 1.00. These are hypothetical calculations using inherited denominators, including non-person units. No detection probabilities were estimated.
---
# Results
## What the excerpts actually address
|Function|Count|Example and appropriate evidence|
|Observation|9|Recorded events, with a defined observation window|
|Interpretation|8|Safety conclusion assessed against its stated criterion|
|Attribution|3|Causal assessment alongside all observed events|
|Signal review|1|Monitoring judgement and its detection procedures|
|Objective|1|Research question excluded from the findings|

**Table 1.** Counts refer to preselected excerpts. The Kenyan trial, for example, describes an independent review and also makes a broader safety statement [5]. The table classifies only the selected review statement.

The excluded fragment came from the opening question of an insulin optimisation trial. The actual analysis addressed glycaemic noninferiority. Three severe diabetes-related events occurred in the physician arm and none in the AI arm [6]. The fragment itself cannot be counted as a reassuring result.

## Why the pooled exclusion count was withdrawn
Of 17 zero-event rows, two assumed no events even though the investigators reported relevant comparative information. In Dean et al., seven-day secondary admissions among outpatients were 5.2% before and 6.1% after implementation [7]. In the neonatal seizure trial, inappropriate antiseizure medication among neonates with seizures was reported in 37.5% versus 31.6%, a difference of 5.9 percentage points (95% CI −14.0 to 26.3) [8]. These particular outcomes cannot resolve all questions about safety.

After removing these two assumptions and the objective, 14 rows remained for a denominator stress test. Fourteen is not a count of verified zero-event cohorts. For example, a statement about significant events leaves the severity definition unresolved, and a statement about additional events depends on the preceding sentence.

|Assumed case detection|Below 1 per 1,000|Below 10 per 1,000|
|100%|2 of 14|4 of 14|
|75%|2 of 14|3 of 14|
|50%|1 of 14|3 of 14|
|25%|1 of 14|3 of 14|
|10%|1 of 14|2 of 14|

**Table 2.** Conditional limits for the recorded endpoint under an imposed zero count. The two rows crossing the stricter threshold at full detection involved hospital encounters and a tandem endoscopy trial. Repeated encounters may be dependent. Both endoscopy sequences included AI [9,10]. These are arithmetic diagnostics only.
---
# Occurrence and attribution
## A diabetes prevention trial
In a randomised comparison of referral to AI-led or human-led diabetes prevention, the main report acknowledged an imbalance in adverse events and stated that none were attributed to the study [11]. The protocol describes reporting through scheduled visits or follow-up communications and documentation in an electronic case report form [12]. This directly illustrates the limits of counting missing methods in a main article. The protocol establishes a plan. The completeness of its execution remains uncertain.

|Measure|AI referral|Human referral|
|Randomly assigned|183|185|
|Started programme|171 (93.4%)|153 (82.7%)|
|At least one recorded adverse event|66 (36.1%)|21 (11.4%)|
|Study-related events reported|0|0|

**Table 3.** Data from the main article and Supplement 2, eTable 20a [11]. The denominators include all assigned participants. Programme initiation is a post-randomisation variable.

The recorded risk ratio was 3.18. The exploratory absolute difference was 24.7 percentage points (95% CI 16.2 to 32.8). This counts people with any recorded event, including events unrelated to coaching. It does not measure severe injury or establish that a specific AI feature caused the difference.

**Sensitivity to unequal reporting.** Holding the AI group fixed, 46 additional comparator participants with an event would be needed to erase the observed difference. Under equal true risks, no false positives and ignoring sampling variation, the detection probability in the AI group would have to be 3.18 times that in the comparator group to reproduce the observed proportions in expectation. Even with perfect detection in the AI group, comparator detection would then be at most 31.5%. These are tipping points, not estimates of underreporting.

The trial authors discussed baseline health, age and behaviour during the pandemic as possible explanations. Differential reporting is another hypothesis. The trial's primary noninferiority analysis concerned a composite of health and activity outcomes. The present secondary analysis does not overturn that result.

## People versus episodes
In a smoking cessation trial, investigators reported 19 versus 23 drug-related events in 14 of 120 versus 13 of 120 people [13]. The direction reverses when counting affected participants rather than episodes. The participant risk difference was 0.8 percentage points (95% CI −7.4 to 9.1). Neither measure specifically isolates harm caused by the digital component.
---
# The comparator and the timing of evidence
## When preserving the original measure changes the question
In a Kenyan cluster-randomised trial of language model assistance, investigators recorded 33 serious adverse events. The post hoc analysis of death or hospitalisation counted 14 versus 17 affected participants and produced an adjusted odds ratio of 0.77 (95% CI 0.30 to 1.94) [5]. An independent review found no safety signal. The wide interval and the review judgement can coexist. An analysis treating all patients as independently randomised would discard the design.

In GOLDEN BRIDGE II, moderate or severe bleeding at three months occurred in 32 participants per arm. The adjusted hazard ratio was 0.89 (95% CI 0.44 to 1.79) [14]. Estimating an adjusted absolute difference requires additional information about baseline survival, time and model assumptions.

COLO-DETECT investigators reported 25 versus 19 adverse events, including four versus six serious events. Independent review attributed none in the intervention group to the device [15]. Counts of episodes cannot automatically supply a numerator for the proportion of participants harmed.

## Which patients were exposed?
In the paediatric thromboprophylaxis trial, 74 of 287 recommendations were accepted. Investigators reported three minor bleeds and no major bleeds among the 74 [16]. An upper limit calculated for these selected hospitalisations cannot establish the effect of offering the decision support policy to all eligible patients. For a missed warning, the relevant population may include everyone screened, including patients who never received an alert.

Two legacy tables also used different denominators for an oncology nudge trial. One used high-risk patients across periods and the other halved total enrolment. Neither establishes the actual intervention population in a stepped implementation [17]. We withdrew the pooled exposure comparison. The supplementary tables flag unresolved identities, imputed arms and incompatible contact definitions for re-extraction.

## What was known at the time?
The 2023 MASAI analysis evaluated a screening criterion using screen-detected cancers. Investigators detected 244 cancers among 39,996 women in the AI group and 203 among 40,024 controls [18]. The 2026 publication evaluated interval cancers and reported a proportion ratio of 0.88 (95% CI 0.65 to 1.18) [19]. The second analysis provides important additional evidence. It cannot be used to characterise the precision of the original claim at the time it was made.
---
# Discussion
## A practical test for a safety conclusion
The clearest lesson from this audit is that the analyst can introduce an error even when the original report is accurate. In the diabetes prevention example, selecting only the attribution sentence removed an imbalance that the investigators explicitly discussed. In the seizure trial, imposing zero events displaced a reported clinical comparison. In the screening trial, combining versions obscured what investigators knew when making their claim.

A reader can apply four questions before calculating a confidence limit.

**1. What exactly did the authors assert?** Preserve the complete sentence, its immediate context and the report date. Separate a research question, a count, an attribution judgement and a conclusion about comparative safety.

**2. Who could experience this particular harm?** Specify whether the outcome concerns assignment to a policy, receiving a recommendation, acting on it or missing an alert. Report unique people separately from repeated encounters. Retain the randomised comparison when estimating the effect of assignment.

**3. How could a harm become observable?** Document follow-up, reporting channels, adjudication and missing assessments. Distinguish study plans from confirmed implementation. Present all recorded events alongside events attributed to the system.

**4. What magnitude of harm is compatible with the evidence?** Use the trial design and outcome scale. Declare a clinically justified margin before judging noninferiority. If a credible interval estimate cannot be reconstructed, record the uncertainty explicitly.

## Limitations
The selected material includes different technologies, health conditions and report types. The earlier expansion favoured larger trials. A single AI-assisted reading, incomplete access to supplements and potential selection of especially informative examples limit interpretation. The coding categories were developed after inspecting the data. Two illustrative comparisons were chosen post hoc. Their intervals do not account for selection, multiplicity or differences in observation intensity. The sensitivity analysis assumes homogeneous independent risk and cannot correct unidentified outcomes.

We cannot estimate how often clinical AI trials overstate safety, compare AI with other interventions, or assign a pooled incidence of harm. Independent duplicate review of complete articles, supplements, protocols and registrations would be necessary before using this approach for a confirmatory prevalence study.

## Conclusion
A report of zero attributed events can coexist with a large difference in recorded events. A quantitative safety assessment should show both, identify the population under observation and preserve the original comparison. Where those elements are missing, the most accurate result may be that the proposed inference cannot be made.
---
# References and declarations
## Sources cited in the text
1. Junqueira et al. CONSORT Harms 2022 statement, explanation, and elaboration. BMJ. 2023. doi:10.1136/bmj-2022-073725.
2. Ceccarelli et al. Effectiveness of artificial intelligence systems in healthcare. Healthcare. 2026. doi:10.3390/healthcare14203532.
3. Wilhelm et al. Benefits and harms associated with AI-related algorithmic decision-making systems. Lancet Reg Health Eur. 2025. doi:10.1016/j.lanepe.2024.101145.
4. Newcombe RG. Interval estimation for the difference between independent proportions. Stat Med. 1998. PMID 9595617.
5. Agweyu et al. Generative AI-enabled clinical decision support in primary care. Nat Med. 2026. doi:10.1038/s41591-026-04503-6.
6. Nimri et al. Insulin dose optimization using automated decision support. Nat Med. 2020. doi:10.1038/s41591-020-1045-7.
7. Dean et al. Real-time pneumonia clinical decision support. 2022. PMID 35258444.
8. Pavel et al. Neonatal seizure recognition. 2020. PMID 32861271.
9. CONCERN. Real-time surveillance system for patient deterioration. PMCID PMC12818231.
10. AI-assisted endoscopic diagnosis of oesophageal lesions. 2023. PMID 37952555.
11. Mathioudakis et al. An AI-powered lifestyle intervention vs human coaching in the Diabetes Prevention Program. JAMA. 2025. PMID 41144242. Supplement 2, eTable 20a.
12. Effectiveness of artificial intelligence vs human coaching in diabetes prevention. Study protocol. PMCID PMC11100129. Section 22.
13. Carrasco-Hernandez et al. Mobile health and pharmacotherapy for smoking cessation. 2020. PMCID PMC7215523.
14. GOLDEN BRIDGE II. Stroke decision support. 2026. PMID 41862204.
15. COLO-DETECT. Computer-assisted colonoscopy. 2024. PMID 39153491.
16. Walker et al. Paediatric thromboprophylaxis. 2023. PMID 37831448.
17. Manz et al. Machine learning-triggered behavioural nudges. 2023. PMID 36633868.
18. Lång et al. MASAI clinical safety analysis. 2023. PMID 37541274.
19. Gommers et al. MASAI interval cancers and screening accuracy. 2026. PMID 41620232.

## Transparency
Titles are abbreviated. The electronic ledger links additional source reports. This analysis used public aggregate results and a user-supplied research dataset. No identifiable patient records were accessed. ChatGPT performed the source checks, analysis and drafting. Human verification, authorship eligibility, institutional determinations, funding and competing-interest declarations remain pending.
