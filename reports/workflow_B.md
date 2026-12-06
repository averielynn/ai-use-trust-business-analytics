# Workflow B: primary descriptive estimates and approved comparisons

Status: COMPLETED; stopped for report-chat review. User authorization: notes/workflow/B_approval.json. Plan v0.4, frozen A data and results-free specifications were unchanged. No new exclusions, role comparisons, sensitivities or regression were run. Human verification remains PENDING.

## Denominators and definitions

Every table below uses the SAME frozen primary complete-case sample: professional-developer identity, actual current AI use, one of five valid AIAcc answers, and recorded integer WorkExp 1-100. The overall denominator is 20,285, not all AI users or all professional respondents. Each band denominator is its own complete-case count. Missing AIAcc and missing WorkExp are not assigned neutral/zero or included here. WorkExp means **Professional work experience (years)**, including work outside software development; <5 is recorded 1-4, excluding unidentified zero-year/nonresponses. Explicit distrust comprises Somewhat distrust and Highly distrust. Neutral is not distrust; the complement of distrust is not synonymous with trust.

Producer for every analytical number: src/workflow/12_main_estimates.py. Full-precision evidence: results/workflow/B/five_level_distribution.csv, experience_distrust.csv, pearson_test.json and extreme_group_contrast.json. This report is rendered from those files by src/workflow/13_finalize_B_review.py.

## Five-level trust distribution

Cells show count (within-row percentage). Percentages are rounded independently.

| Group | Denominator | Highly trust | Somewhat trust | Neither trust nor distrust | Somewhat distrust | Highly distrust |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Overall primary sample | 20285 | 655 (3.23%) | 7,110 (35.05%) | 4,804 (23.68%) | 5,256 (25.91%) | 2,460 (12.13%) |
| <5 (recorded 1-4) | 4146 | 144 (3.47%) | 1,460 (35.21%) | 1,019 (24.58%) | 1,085 (26.17%) | 438 (10.56%) |
| 5 to <10 | 4688 | 146 (3.11%) | 1,668 (35.58%) | 1,115 (23.78%) | 1,169 (24.94%) | 590 (12.59%) |
| 10+ | 11451 | 365 (3.19%) | 3,982 (34.77%) | 2,670 (23.32%) | 3,002 (26.22%) | 1,432 (12.51%) |

## Explicit distrust and 95% Wilson intervals

| Professional work experience (years) | Distrust numerator | Denominator | Distrust | 95% Wilson CI |
| --- | ---: | ---: | ---: | --- |
| <5 (recorded 1-4) | 1,523 | 4,146 | 36.73% | 35.28% to 38.21% |
| 5 to <10 | 1,759 | 4,688 | 37.52% | 36.15% to 38.92% |
| 10+ | 4,434 | 11,451 | 38.72% | 37.83% to 39.62% |

## Pre-specified comparisons

All six expected counts exceed 5 (minimum 1577.053784); the assumption gate passed before the single 3x2 Pearson test was invoked. Observed and expected tables are in pearson_test.json. No continuity correction or pairwise test search was used.

Pearson chi-square(2) = 5.791025, p = 0.05527069. At alpha .05 the omnibus null of equal proportions is NOT rejected. This is insufficient omnibus evidence of differences, not proof of equality.

The independently pre-specified extreme-group contrast, 10+ minus <5, is **1.987307 percentage points**, with **95% Newcombe interval [0.262009, 3.695553] percentage points**. This unpaired hybrid-score method combines the two Wilson intervals using root-sum-of-squares, without continuity correction. It is not direct subtraction of Wilson endpoints and is not the missing-outcome identification bound.

The contrast interval excludes zero even though the omnibus p exceeds .05. These procedures address different hypotheses with different statistical constructions; the pre-specified contrast is reported as planned, without claiming that the omnibus hypothesis was rejected. No additional testing or method change was performed after seeing this pattern. No multiplicity-adjusted family-wide inference is claimed. Increasing point estimates do not establish a monotonic gradient.

## Integrity, plots and limits

Original source, frozen A files/code, approved plan/confirmation/mapping/specification hashes matched before and after the run. All five-level counts reconcile with denominators and binary counts; manual Pearson-statistic calculation and the df=2 closed-form tail agree with the single SciPy test. Synthetic Wilson boundary/reference checks passed. These are automated same-context checks, not human or Autonomous verification. Output hashes and software versions are in notes/workflow/B_execution.json. requirements-workflow.txt pins the numerical/plotting packages. Both PNG figures were visually reviewed: labels, scale categories and interval annotations are legible, with no cropped content.

Figures: figures/experience_distrust.png and figures/five_level_distribution.png under results/workflow/B/. All respondent-level data remain local; B outputs contain aggregates only. The runtime font cache under outputs/local/ is not evidence or a submission artifact.

These are conditional statistical summaries from a voluntary survey, not design-based population inference. Unknown selection probabilities, self-report, missingness and the unresolved official-site/export total discrepancy remain. WorkExp cannot separate software-development from other professional histories. Age, role, tasks and organizational environment may be related to the observed association. No causality, superior error-detection ability, retention or payment effects are established.

## Stop and remaining gates

Report-chat review is next. Role analysis, sensitivities, regression, interpretation expansion, Autonomous launch, GitHub upload and Blackboard submission remain unauthorized. No student verification has been marked complete. Do not copy any B results, report, code or this context into the independent Autonomous input package.
