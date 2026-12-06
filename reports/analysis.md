# AI Use and Trust Among Professional Developers

## Executive summary

This study examines whether explicit distrust of AI output accuracy differs by professional work experience and role among current AI-tool users in the Stack Overflow Developer Survey 2025. The primary complete-case sample contains 20,285 respondents. Distrust is common across experience groups, but the experience difference is small: the observed 10+ versus recorded 1–4 year difference is 1.99 percentage points. The omnibus test does not reject equal group proportions at the prespecified 5% threshold. A prespecified extreme-group interval excludes zero, while sensitivity analyses and a supplementary adjusted model qualify that signal. After adjustment for role and usage frequency, the standardized difference is 0.49 percentage points, with an interval spanning zero.

The evidence does not establish a stable experience gradient or a causal explanation for distrust. Product teams should not use experience alone as a validated segmentation rule. Usage contexts and verification needs warrant further research. Separate supervised and autonomous implementations reproduced common numerical outputs, but auditing identified specification/output omissions and incomplete process evidence. I also recalculated the headline difference and obtained the same result.

## Business question and measurement

The business question is whether professional experience provides a useful basis for understanding trust among people already using development AI. Usage and trust are separate dimensions: cautious use need not be contradictory or undesirable. The study does not measure purchase, retention, actual output accuracy, or users' ability to detect errors.

WorkExp measures all professional work experience, not software-development tenure. Professional-developer identity does not imply that every past job involved software development. AISelect concerns AI in the development process, not exclusively code generation or a named product. AIAcc measures reported trust in output accuracy, not general favorability. The absence of YearsCodePro is not repaired with a proxy.

The primary question is non-directional: are explicit-distrust proportions equal across the approved experience groups? Role descriptions are supplementary. The approved plan was frozen before project group-outcome production, but official published summaries were already known; this is not fully outcome-blind preregistration.

## Data and sample

The source is the [official Stack Overflow survey repository](https://github.com/StackExchange/Survey), pinned in data/source_manifest.json. Original bytes and hashes remain local. The export contains 49,191 responses; the publisher's methodology reports 49,009. This unresolved source discrepancy is disclosed rather than used to invent exclusions.

| Restriction | Retained responses |
| --- | ---: |
| Official source export | 49,191 |
| Professional-developer identity | 37,467 |
| Current daily, weekly, or monthly/infrequent AI use | 21,034 |
| Valid five-level accuracy-trust response | 20,775 |
| Recorded integer professional experience from 1 through 100 | 20,285 |

Source: results/workflow/A_row_flow.csv; producer src/workflow/10_prepare_sample.py. No merge, duplicate-answer deletion, geographic restriction or experience imputation was applied. WorkExp instructs zero-year respondents to leave blank; missing experience cannot distinguish zero from nonresponse. The lowest band therefore contains recorded 1–4 years, not observed zero-year respondents.

Explicit distrust combines Somewhat distrust and Highly distrust. All five substantive trust answers form the denominator; neutral is not distrust, and its complement is not equivalent to trust. Overall trust, neutral and distrust shares are 38.28%, 23.68% and 38.04%. These companion shares come from results/post_audit_supplement/20261206_v1/trust_neutral_distrust.csv, producer src/24_post_audit_tables.py, regrouping saved B aggregates after audit; they are not original B outputs.

## Primary analysis

| Professional work experience | Distrust / denominator | Distrust | 95% Wilson interval |
| --- | ---: | ---: | --- |
| <5, recorded 1–4 | 1,523 / 4,146 | 36.73% | 35.28–38.21% |
| 5 to <10 | 1,759 / 4,688 | 37.52% | 36.15–38.92% |
| 10+ | 4,434 / 11,451 | 38.72% | 37.83–39.62% |

Source: results/workflow/B/experience_distrust.csv; producer src/workflow/12_main_estimates.py.

The planned Pearson test gives chi-square(2)=5.7910, p=0.05527. Expected-frequency conditions passed. At alpha .05 the omnibus equality hypothesis is not rejected; equality is not established. The independently prespecified 10+ minus lowest-band contrast is +1.9873 percentage points, with 95% Newcombe interval [+0.2620,+3.6956]. The omnibus test and contrast address different hypotheses with different procedures. Both are retained; no family-wide multiplicity-adjusted inference or monotonic gradient is claimed. Sources: B/pearson_test.json and B/extreme_group_contrast.json, same producer.

## Sensitivity and role descriptions

| Independent restriction | Sample | Extreme contrast, percentage points | 95% Newcombe interval |
| --- | ---: | ---: | --- |
| Daily/weekly users | 17,094 | +0.81 | −1.00 to +2.59 |
| Current AI use for Writing code | 11,124 | +2.11 | −0.13 to +4.29 |
| Exclude WorkExp >60 | 20,281 | +1.99 | +0.27 to +3.70 |

Sources: results/workflow/C/sensitivity_contrasts.csv and row_flow.csv; producer src/workflow/14_roles_sensitivities.py. Restrictions are separate, not cumulative. The frequent-user contrast shrinks; the coding-use estimate is similar but less precise. Crossing zero does not itself demonstrate a difference between analyses. Excluding extreme experience values barely changes the estimate. Unknown task answers are not treated as recorded non-use; these restrictions change the target population.

Missing-AIAcc worst-case contrast bounds are [+0.4557,+3.1525] percentage points in the valid-experience base. Source: C/missing_AIAcc_contrast_bounds.json, same producer. These are identification bounds, not confidence intervals; they do not address missing experience, sampling uncertainty or selection.

Descriptive distrust is 40.63% for back-end developers, 31.86% for front-end developers and 26.80% for AI/ML engineers. All fixed role groups, including the heterogeneous Other group, are retained in C/role_descriptions.csv and workflow_C.md, same producer. These are descriptive differences, not a tested ranking or evidence of role causing trust. Original-option constituents are separately preserved in the dated post-audit supplement.

## Supplementary adjusted model

After reviewing primary/sensitivity results, a separately authorized single logistic model included experience bands, approved role categories and current-use frequency. It used the entire frozen sample without selection or interaction search. This is post-primary supplementary analysis, not a new preregistered primary test and not part of the original Autonomous comparison.

Standardization assigns each experience category in turn while holding the same sample's observed role/frequency distribution fixed. Predicted distrust is 37.85%, 37.46% and 38.34% across ascending experience groups. The adjusted extreme contrast is +0.4886 percentage points, 95% delta interval [−1.1883,+2.1654]. Sources: results/workflow/D/adjusted_contrast.json and standardized prediction files; producer src/workflow/16_adjusted_logistic.py. Detailed methods/covariance and diagnostics are in workflow_D.md and D/.

This attenuation is compatible with composition contributing to the unadjusted association, but does not prove mediation, confounding removal or equality. Frequency can itself be related to trust in either direction. Ordinary model-based covariance, additive model assumptions and limited standardization support qualify the intervals. Post-fit matrix runtime warnings were retained; scalar source reconstruction found no numerical impact, but their underlying cause remains unresolved. D was not independently replicated by Autonomous.

## Agent comparison and verification

Workflow used staged user approvals; a fresh Autonomous conversation implemented the frozen original scope separately. Common sealed numerical outputs agreed within explicit tolerance. Input identity was checked against a separately retained pre-run baseline. The audit also found an omitted role-constituent requirement during specification transfer, a missing Workflow three-category output and incomplete independent-run error/access records. Dated supplements do not retrospectively repair original coverage.

Evidence: reports/workflow_vs_autonomous.md and results/comparison/, produced by src/21_audit_run_integrity.py, 22_compare_original_v04.py and 23_write_comparison_review.py. Agreement under shared data/specifications is not general reliability, proof of no contamination, or different-model replication. Complete historical access traces and exact serving model snapshots are unavailable.

I independently recalculated the headline difference and obtained the same result. My saved verification results are organized under results/verification/report_human_recalculation/, including groups.csv, row_flow.csv, recalculation.json and report.md. This verification is distinct from the separate implementation comparison and does not establish population representativeness or causality.

## Business interpretation and limitations

Professional experience alone is not established as a strong segmentation basis for distrust. Verification support may be relevant across experience groups; role and task contexts offer follow-up interview questions. These are product hypotheses, not evidence that a feature will improve revenue or retention.

Voluntary participation, complete-case selection, self-report, broad AI-tool measurement and unmeasured age/tasks/organization limit interpretation. Current users exclude non-adopters; distrust could itself affect adoption/frequency. No causal or population-representative claim follows. Statistical intervals do not capture all these limitations.

## Conclusion

Experience-group differences are small and sensitive to user definition, and weaken after adjustment. Independent implementation agreement supports numerical reproducibility in the shared scope while the audit exposes coverage and provenance weaknesses. The appropriate outcome is a bounded business finding and an evidence-based account of agent supervision, rather than a claim that the initial directional intuition was confirmed.
