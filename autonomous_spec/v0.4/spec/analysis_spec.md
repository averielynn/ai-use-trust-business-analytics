# Approved analysis specification v0.4

## Status and purpose

Title: **AI Use and Trust Among Professional Developers: Differences by Professional Work Experience and Role**.

This is the results-free normative specification derived from the user's approved plan v0.4. The accompanying approval_record.json records the actual plan approval and hashes. Approval of this specification is not an instruction to launch a run: a separate explicit execution instruction is required. Implement the analysis independently from the approved specification. No prior implementation, numerical answer key, expected sample count, observed result or interpretive direction is supplied.

## Research question and limits

Among professional-developer respondents currently using AI tools in their development process, does the share explicitly distrusting AI output accuracy differ by **Professional work experience (years)**? Work role is supplementary.

WorkExp is all professional work experience, not software-development tenure, professional coding years, developer seniority or error-recognition ability. Professional-developer identity does not imply every past job was software development. Do not construct the absent YearsCodePro from YearsCode, age, education or other proxies. The association is non-directional and observational. No age/geography comparison, text classification, additional year, retention/payment or feature-effect analysis is authorized. Voluntary response, missingness, measurement and unobserved task/role/organizational differences prevent population-representativeness or causal claims.

## Source and unit

Use only the original official 2025 response data and official schema/questionnaire/instrument definitions listed in the package-specific source manifest. Verify the pinned source SHA-256 before processing. A response is the observation unit. Keep source bytes unchanged. No external joins, invented population weights or removal of repeated answer profiles. Source IDs may be used locally for integrity checks, never predictors or public respondent-level outputs.

## Approved primary sample

Apply and log these restrictions in order, with before/after/excluded row counts and reasons:

1. MainBranch exactly `I am a developer by profession`.
2. AISelect exactly one of `Yes, I use AI tools daily`, `Yes, I use AI tools weekly`, `Yes, I use AI tools monthly or infrequently`.
3. AIAcc is one of the five valid substantive answers listed below.
4. WorkExp parses as a finite whole number in the inclusive range 1-100.

Missing source values are empty or literal `NA`. Do not impute WorkExp as zero; the question instructs zero-year respondents to leave blank, so zero experience and nonresponse cannot be separated. No extra employment, age, country or role restriction is part of the primary sample. The current-use question concerns development-process AI, not exclusively code generation or a named product. Planning-only use is excluded. No finalized source-count benchmark is supplied: calculate and document the run's own eligibility flow.

## Accuracy outcome and descriptive companion

The five valid AIAcc answers are:

- Highly trust
- Somewhat trust
- Neither trust nor distrust
- Somewhat distrust
- Highly distrust

`explicit_distrust` is 1 for Somewhat distrust or Highly distrust; it is 0 for the other three valid answers. Its denominator is all five valid answers within the specified sample/band. Zero means not explicitly distrusting, not trusting. Preserve the full five-category distribution and also show trust / neutral / distrust descriptively. AISent is favorability and must not replace accuracy trust. AIAcc has no separate unknown/unsure option. Missing remains missing; an unexpected label must be flagged for review, not silently mapped into neutral or zero.

## Professional work experience (years)

Use nonoverlapping bands: `<5 (recorded 1-4)` for 1-4; `5 to <10` for 5-9; `10+` for 10-100. Missing experience stays unallocated and never enters the lowest band. Do not use Junior, Mid-level or Senior. Primary coding retains all instrument-valid values; the high-end exclusion is sensitivity only.

## Primary estimands and test

- Report each band's distrust numerator, valid-answer denominator, proportion and 95% Wilson score interval.
- Report the extreme-group contrast `p(10+) - p(<5)` in percentage points with a 95% Newcombe interval using the two Wilson intervals.
- Conduct one non-directional Pearson chi-square independence test for the three bands by binary distrust, alpha .05. Inspect expected counts first; if any expected cell is below 5, stop and propose a justified revision instead of silently substituting another test.
- Do not run all pairwise tests or search cut points. Do not use overlap of group confidence intervals as a hypothesis test. A non-significant result is not proof of equality; an extreme-group contrast alone does not establish a monotonic gradient. Uncertain or opposite results must be reported without revising the question to fit them.
- These intervals/tests are conditional statistical summaries, not probability-sample population inference.

## Supplementary single-select roles

Use the same primary complete-case sample. DevType is a single-select description of the current role or role held for most of the past year. Use the exact source-label mapping in role_mapping.csv. The named groups are full-stack developer, back-end developer, front-end developer, architect, AI/ML engineer, data engineer and engineering manager. Other documented labels map to Other reported roles, a heterogeneous residual category. Missing roles stay separate, not Other. Unknown labels must be flagged rather than silently remapped. Do not override professional identity using a role response or count a respondent in multiple roles.

Report role counts, distrust counts/proportions and intervals descriptively, without significance-test families, role rankings or claims that role measures task responsibility.

## Four core sensitivities, in order

Use the same outcome, experience bands, descriptive estimates and extreme-group contrast as applicable; do not generate a new family of significance tests or choose checks by direction.

1. Restrict AISelect to daily or weekly current users, excluding monthly/infrequent users.
2. Require current AISelect plus the exact `Writing code` task token in either AIToolCurrently mostly AI or AIToolCurrently partially AI. Match complete semicolon-delimited tokens, not substrings; flag conflicting task statuses. Blank matrix responses do not prove non-use. This is a narrower estimand with additional selection/missingness.
3. Exclude WorkExp >60 in sensitivity only. Do not alter or winsorize original values.
4. For current professional users with valid WorkExp, retain missing AIAcc for worst-case bounds. For each band let D be observed explicit-distrust answers, V valid AIAcc answers and M missing AIAcc answers. Bounds are L=D/(V+M), U=(D+M)/(V+M). If the denominator is zero, report unavailable. For low-band bounds [L_low,U_low] and 10+ bounds [L_high,U_high], the difference bounds are **[L_high-U_low, U_high-L_low]**, multiplied by 100 for percentage points. They are missing-outcome identification bounds, not confidence intervals and not a solution to missing WorkExp, sampling uncertainty, measurement error or selection.

No experience imputation. Employment restriction, highly-distrust-only redefinition and adjusted models are non-default extensions requiring separate scope authorization. Do not add them in the default run.

## Evidence, outputs and stopping rules

Independently author numbered source scripts and generate all reported numbers into machine-readable aggregate files with script provenance. Preserve precision. Save source/input hashes, row-flow reasons, coding/role mapping choices, diagnostics, approved summaries, sensitivity results, aggregate figures and interpretation limits. Log actual prompts, model identifiers available to the run, tool calls and discretionary choices; never invent hidden model versions or approvals. Fix and record random seeds if any stochastic operation is introduced within the approved method.

Successful automated checks are evidence, not student verification. Do not claim student Excel checks or headline recomputation were completed. Record real errors before fixing them and do not manufacture errors.

The incoming package contains only the approved allowlisted inputs. Do not read original project handoff/mistakes/history/report/output, previous analysis code/tests, another chat or published result narratives. Missing/contradictory inputs and unapproved method changes trigger a stop and clarification. Write new run-local logs and independently implemented code. Seal this run's code/log/aggregate output hashes before any cross-run comparison. Any accidental contamination must be disclosed; do not present a contaminated run as clean independent evidence.

All original and derived respondent-level data stay LOCAL, including selected/de-identified/compressed rows, private Excel files and the local input package. Only reviewed aggregates, code, documentation and sanitized evidence can be prepared for later submission. No GitHub synchronization, access change or Blackboard submission is authorized by this specification.
