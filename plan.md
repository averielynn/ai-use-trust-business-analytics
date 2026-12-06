# Research plan - APPROVED v0.4 (execution separately gated)

Date: 2026-12-05, Europe/Rome

Formal user approval is recorded in notes/approvals/v0.4/approval_record.json. The exact approved pre-status-update documents are preserved there with hashes. Only administrative approval wording changed in this active copy; scope, coding, grouping, mapping and methods are frozen. Historical change-log paragraphs retain their earlier context. Human verification is PENDING; Workflow A and later steps are NOT authorized by plan approval.

## Authorized topic and stopping point

Working title: **AI Use and Trust Among Professional Developers: Differences by Professional Work Experience and Role**.

The user approved Stack Overflow Developer Survey 2025 as the source and professional work experience as the main dimension, with roles supplementary. The user formally approved this v0.4 plan and its corresponding confirmation document in the latest user turn. The specified sample rules, variable coding and methods are approved and frozen; execution of Workflow A and later stages still requires separate permission. Preparing verification instructions is authorized, but no human verification is complete. This is a prospective plan for the project's own comparisons, not a preregistration made before all prior knowledge: the agent saw the official AI page's published aggregate/experience narrative while locating documentation. No project distrust-by-experience or distrust-by-role table has been computed.

## 1. Research question and construct validity

Among professional-developer respondents who currently use AI tools in their development process and provide a valid substantive accuracy-trust response, does the proportion explicitly distrusting AI output accuracy differ by professional work experience and work role? Professional work experience is primary; role is supplementary.

Important limits of measurement:

- AISelect measures AI tools in the development process, not exclusively AI code generation or a named coding product.
- WorkExp measures all professional work experience, not specifically years employed as a software developer. YearsCodePro is absent in this 2025 export. YearsCode includes education and is not an interchangeable substitute.
- The mandatory variable/axis label is **Professional work experience (years)**. Do not label WorkExp as software-development tenure, professional coding years, developer seniority, Junior, Mid-level or Senior. Do not infer YearsCodePro from YearsCode, age, education or any combination. Any separate use of YearsCode requires its own questionnaire definition and explicit approval.

Professional work experience may be associated with reported trust, but no direction is assumed and error-recognition ability is not measured. The main question is non-directional and observational. Professional-developer identity does not imply that all prior professional work was software development. WorkExp cannot distinguish software-development work from other professional work. Observed associations may also involve age, role, task characteristics and organizational environment. Do not claim that more professional work experience entails better error detection, causes trust changes, or establishes a retention/payment effect of a product feature.

## 2. Source and population

Use only the official 2025 results.csv at the commit pinned in data/source_manifest.json. One row is one public survey response. Preserve all original bytes. Use no external joins, text classification, country comparisons or other years.

Approved primary inclusion rules, in this order:

1. MainBranch exactly equals `I am a developer by profession`.
2. AISelect is one of `Yes, I use AI tools daily`, `Yes, I use AI tools weekly`, `Yes, I use AI tools monthly or infrequently`.
3. AIAcc is one of the five explicit scale labels documented below.
4. WorkExp parses as a finite whole number from 1 through 100 inclusive, matching the archived numeric validation.

No additional employment, age, geography or role exclusion in the primary sample. Professional identity is self-reported and is not equivalent to current employment. Employment restriction is a non-default extension only, excluded from the four core sensitivity analyses. Any later addition needs a separate scope proposal and user approval.

Do not drop an observation merely because it has the same selected answers as another respondent. ResponseId is used locally only for uniqueness checks, not as a predictor or published respondent key.

The public export has 49,191 rows, whereas the official methodology page reports 49,009 responses. The discrepancy is unresolved; do not infer an exclusion rule from the difference. Use the pinned export with a transparent row flow and disclose that the public website is not an exact denominator benchmark for our restricted sample. Intake sources are results/intake/audit_summary.json and provisional_row_flow.csv, produced by src/01_audit_sources.py.

## 3. Outcome and missingness

Primary binary outcome `explicit_distrust`:

- 1: AIAcc is `Somewhat distrust` or `Highly distrust`.
- 0: AIAcc is `Highly trust`, `Somewhat trust`, or `Neither trust nor distrust`.
- Missing: blank/NA or unexpected label. Never convert a missing answer to zero.

The official AIAcc question has no separate unknown/unsure option. Do not import AISent's `Unsure` into this scale. An unexpected future label must be flagged and left out of binary coding pending review, not folded into neutral. Zero means *not explicitly distrusting*, not *trusting*. Preserve the five-category distribution and also show trust / neutral / distrust as a descriptive companion after approval. AISent is favorable stance, not an outcome substitute.

WorkExp is optional and its wording instructs zero-year respondents to leave it blank. A missing value cannot distinguish zero experience from nonresponse. Do not impute zero. The primary estimand therefore applies to respondents with recorded positive experience and valid trust answers, not every current AI user. Report missingness for both fields before complete-case restriction.

## 4. Professional work experience (years): approved groups

Approved boundaries: **<5**, **5 to <10**, **10+ years**. With recorded whole-number WorkExp constrained to 1-100, these map to **1-4**, **5-9**, **10-100**. Missing values are excluded from experience-band comparisons, not put into <5 or recoded as zero. Label the first band `<5 (recorded 1-4)` where needed to disclose the zero/nonresponse limitation. The user formally approved these boundaries after the availability review. The subsequently authorized size-only audit is now complete: results/intake/band_availability/candidate_band_counts.csv and availability_summary.json, producer src/06_check_band_availability.py. Candidate groups contain 4,146 / 4,688 / 11,451 responses with valid AIAcc, respectively. Before the AIAcc availability restriction they contain 4,230 / 4,749 / 11,533 responses with valid WorkExp. No trust-level counts or distrust results were computed. The bands cover valid recorded experience without overlap and need no merger solely for group size. Their actual approval is recorded in notes/approvals/v0.4/approval_record.json. The previously proposed four bands are superseded in the active draft, not an approved earlier design. Never use Junior, Mid-level or Senior labels.

Primary analysis retains all instrument-valid values, including 100. A pre-specified sensitivity excludes WorkExp >60 to check the influence of implausibly long careers. Never silently winsorize values or treat validated values as proven true.

## 5. Hypotheses, estimates and interpretation rules

- Main H0: explicit-distrust proportions are equal across the three approved professional work-experience groups.
- Main alternative: at least one group differs. No required direction or monotonicity.
- Report every group's numerator, denominator, percentage and 95% Wilson interval.
- Report one pre-specified extreme-group contrast: `p(10+) - p(<5)` in percentage points, with a 95% Newcombe interval using the two Wilson intervals.
- Use one non-directional Pearson chi-square independence test (three approved professional work-experience groups by binary outcome), alpha .05. Inspect expected counts before applying it. If assumptions fail, stop for a justified revision instead of silently choosing a replacement.
- Do not run all pairwise tests or search cut points for significance. Do not interpret group interval overlap as a formal test.

Evidence of a difference means the omnibus test rejects H0 under the stated calculation assumptions. A non-significant result is insufficient evidence of variation, not proof of equality. If the extreme-group interval includes zero, its direction remains uncertain. A positive or negative contrast alone does not establish a monotonic gradient. The plan does not require respondents with more professional work experience to distrust more. An uncertain or opposite result does not invalidate the study question and must not be rewritten into a supporting narrative.

Intervals/tests are conditional statistical summaries, not design-based population inference. Voluntary response, unknown selection probabilities, measurement error and missingness remain. No population weights will be invented.

## 6. Roles as supplementary descriptions

DevType in 2025 is **single-select** (current job or the job held for most of the past year). Do not split it on semicolons or allow one response to enter multiple roles.

Use the same primary complete-case sample for the main supplementary role comparison. Approved named roles, fixed before examining role-specific distrust outcomes:

1. Developer, full-stack
2. Developer, back-end
3. Developer, front-end
4. Architect, software or solutions
5. AI/ML engineer
6. Data engineer
7. Engineering manager

Put every other observed role into `Other reported roles`. Preserve an exact-label mapping and constituent counts. This residual group is heterogeneous and will not be interpreted as a coherent profession. Missing roles, if any in another verified file version, are separate; they never become `Other` by default.

Show n, distrust counts/rates and intervals. These are exploratory supplementary descriptions, with no role ranking claims or multiple role significance tests. Role is not a validated measure of task responsibility.

## 7. Necessary sensitivity analyses, in fixed order

The approved core scope is limited to four checks. Recompute the same descriptive experience proportions and the 10+ minus <5 percentage-point contrast under each applicable restriction; do not generate a new family of significance tests or choose checks by observed direction.

1. Restrict AISelect to daily or weekly current users. This tests the influence of infrequent-use respondents and changes the population to more frequent users.
2. Use a stricter current code-writing sample: retain current AISelect users and require the exact `Writing code` token in either AIToolCurrently mostly AI or AIToolCurrently partially AI. Match complete semicolon-delimited tokens, not substrings. Flag multiple conflicting task-status assignments rather than silently resolving them. Blank task answers do not prove non-use. This is a narrower estimand with additional selection/missingness, not a harmless recode.
3. Exclude WorkExp >60 to assess high-end value influence, without modifying original values. The availability audit found four provisionally eligible responses affected, recorded in availability_summary.json from src/06_check_band_availability.py. Retain the full 1-100 range in the primary analysis.
4. Among current professionals with valid recorded WorkExp, report AIAcc nonresponse by band and bound each group's distrust proportion by treating missing trust first all non-distrust and then all distrust. Compare the extreme-group contrast bounds as well. Respondents with missing WorkExp remain unallocated; these bounds do not solve experience nonresponse. No imputation of experience or unknown trust.

For this fourth sensitivity, let D_g be observed explicit-distrust answers, V_g valid AIAcc answers, and M_g missing AIAcc answers in group g among otherwise eligible current professional users with valid recorded WorkExp. The group bounds are L_g = D_g / (V_g + M_g) and U_g = (D_g + M_g) / (V_g + M_g). They range over all possible binary assignments to missing AIAcc. If the denominator is zero, report the bound as unavailable rather than divide by zero.

For the 10+ minus <5 contrast, if the low group has [L_low, U_low] and the 10+ group has [L_high, U_high], the difference bounds are **[L_high - U_low, U_high - L_low]**. Multiply the endpoints by 100 to report percentage points. Cross the endpoints: do not subtract lower from lower or upper from upper and call that the extreme contrast bound. These are worst-case missing-outcome identification bounds, **not confidence intervals**, and do not quantify sampling uncertainty or solve missing WorkExp, measurement error or voluntary-response selection. Keep the primary 95% Wilson/Newcombe intervals distinct from these sensitivity bounds.


The earlier optional employment restriction and highly-distrust-only outcome are not part of this default core scope. They require a new explicit scope decision if later needed. The five-label trust distribution remains a descriptive companion, preserving neutrality. No country, age-comparison, text-labeling or additional-year extension is included.

## 8. Optional adjustment, not yet authorized for execution

After reviewing the descriptive results, consider one simple logistic model with the approved professional work-experience groups, the fixed role groups and the three AISelect frequencies. This would describe adjusted associations, not causal effects. If run, report standardized predicted probabilities and their contrasts rather than treating odds ratios as percentage-point effects. It requires a separate Workflow approval and must not replace the primary descriptive comparison. No stepwise variable selection or model search.

## 9. Human and automated verification

After one-time plan confirmation, prepare three intake claims for the user to verify directly from the source CSV using Excel/Power Query:

1. Number of public source rows and uniqueness of the source response key.
2. Number satisfying professional identity plus any of the three current-use labels.
3. Missing AIAcc count in that eligible pool, retaining NA/blank semantics.

The user records their formulas/filter steps, result, date and agreement/disagreement in a human verification record. All checks remain PENDING until evidence arrives. An AI-generated table is a target to check, not independent evidence.

For the headline result, the user will independently recreate eligibility, experience bands and the explicit distrust indicator from the original CSV, calculate numerator/denominator for <5 and 10+ if those candidate bands are approved, and subtract the two percentages. Save the workbook/formulas or screenshots. The agent can explain the procedure and compare outcomes but must not claim to have performed human verification.

Automated checks will verify source hashes, boundary coding, category preservation, count reconciliation, sample filters, distinct identifiers and no duplicate role membership. Their status is separate from human verification.

## 10. Workflow, Autonomous and handoff

The Workflow session pauses for approval before each major step: (A) finalize derived sample/coding; (B) descriptive estimates and main test; (C) supplementary roles/sensitivities; (D) optional adjustment; (E) interpretation.

Keep code, logs, outputs and hashes under src/workflow, results/workflow and notes/workflow. Freeze the approved plan, selected data hashes and definitions for a new Autonomous session. Give that session the same source, plan and rules without Workflow output, direction cues or the actual Workflow findings. Autonomous artifacts use separate folders. Do not call a same-context rerun independent. Whether Autonomous can make a choice is constrained by the approved plan; disagreements trigger review, not a new unapproved research question.

### 10.1 Isolated Autonomous input contract

The exact incoming allowlist and required-read replacement are in notes/autonomous_input_allowlist.md; the sanitized rule template is notes/templates/autonomous_AGENTS.md. These documents specify a future package, not an already created or executed independent session.

Share the same pinned local raw data and approved normative definitions, role mapping and methods; the new session implements the analysis independently. Before Workflow produces outcomes, freeze a sanitized approved spec with no expected sample counts, observed results, commentary, software implementation or debugging history. Do not copy the full mutable plan.md or data/README.md into the package because they include project evidence and may later include findings. Instead map the approved normative sections into spec/analysis_spec.md and a results-free spec/data_dictionary.md, and verify equivalence before sealing.

Only explicitly allowlisted inputs may be present. Exclude main-project handoff, mistakes, history, reports, all results/outputs, prompts/transcripts with findings, human-check answers, derived respondent data, notebooks, analysis/test code, shared numerical utilities, expected values, caches, symlinks, .git/history and parent-project material. The only shared executable is a source-only fixed-version downloader, with no analytical or expected-result logic. The official raw file named data/raw/results.csv is allowed local source data; it is not a Workflow output.

The isolated AGENTS.md must replace the main project's mandatory reads: read only its own AGENTS.md, TASK.md, spec/analysis_spec.md, spec/data_dictionary.md, spec/role_mapping.csv, spec/approval_record.json and input/source manifests. It must not require or permit opening the original project's handoff/mistakes/history/report/code. Write new run-local logs and independently authored code instead. A missing input triggers a stop/request for the allowlisted item, not parent-folder exploration, chat-history retrieval, result-site browsing or reuse of Workflow code.

Run an actual new conversation in a local directory outside the mixed B workspace, with only allowlisted attachments and no inherited conversation or full-project context. The directory separation and instructions reduce information leakage but are not claimed to be an operating-system security sandbox. Seal input hashes before launch; seal Autonomous code/log/output hashes before cross-run comparison. Do not read Workflow results until the independent run is complete. Any accidental contamination is recorded and that run is not presented as clean independent evidence. Local Autonomous input packages contain source response data and never go into the submission repository/ZIP.

Compare eligibility, coding, numerators/denominators, estimates, intervals/tests, sensitivity coverage, unexplained choices and causal/representativeness language. Record genuine errors and successful checks. The report chat uses persisted files and evidence; it does not automatically see this full conversation.

## 11. Deliverables and publication gate

Prepare README, dependencies, source/license/hash records, numbered producers, separated run artifacts, analysis, standalone error analysis, one-page reflection and verification evidence. Reflection statements about the student's own decisions require their confirmation.

The original response data and **all respondent-level data remain local**. This includes selected-column subsets, de-identified/rekeyed respondent tables, derived records, private Excel working files and local Autonomous input packages, whether compressed or uncompressed. None go into GitHub, Git LFS, release attachments, the submission ZIP or external model uploads. There is no minimized-respondent-subset publication option in this plan.

Submit the fixed-version official downloader, SHA-256/version records, analysis code, data documentation, approved specifications, non-respondent questionnaire/schema/license material and reviewed aggregate results/figures/verification evidence. Reviewers reproduce from their own local official download. Aggregate publication must still be checked for accidental row-level text/IDs or sensitive detail. Preserve source originals locally; source license permission does not override this publication policy. notes/repository_plan.md, .gitignore and notes/gitignore.proposed implement the same local-only rule. No GitHub synchronization or public submission is authorized by this clarification.

Prepare a standalone repository and same-version ZIP for user review. Do not push, make public, change access or submit. Deadline: 2026-12-06 23:59, timezone per Blackboard.

## Formal approval and remaining execution gates

The user formally approved plan.md v0.4 and notes/plan_confirmation.md. Actual approval text, recording time, original document hashes and authorization limits are in notes/approvals/v0.4/approval_record.json. No report-chat review, silence, AI check or later reconstruction is being substituted for that approval.

Authorized now: record/freeze v0.4; freeze results-free Autonomous specifications and exact role mapping; prepare three Excel intake-check instructions and an empty evidence template; propose Workflow A. Not authorized now: execute Workflow A or any later analysis step, mark student verification complete, launch Autonomous, synchronize GitHub or submit to Blackboard. Each next execution requires its own actual authorization. No scope expansion.

## Revision record

On 4 December 2026 the user authorized the corrected title and mandatory WorkExp terminology. Only documentation and proposed group boundaries changed. No primary analysis, approved sample or model existed to recalculate. Source evidence and the impact audit are in results/intake/scope_revision_audit.json; prior draft documents are preserved as superseded in notes/history/20261204_scope_v0.1. The source and interpretation are fixed; candidate sample/coding/method details remain awaiting approval. Future Workflow and Autonomous runs must use the same approved revised version and source hashes.

## Candidate availability and execution-preparation update

The user subsequently authorized candidate band size/availability checks and a concise final confirmation proposal, not primary outcomes. src/06_check_band_availability.py verified the source hashes and counted only group sizes and validity/missingness of answers. No trust-level categories, distrust indicators/rates, tests or estimates were computed. Candidate final joint eligibility remains 20,285, consistent with prior intake despite a different diagnostic filter order. The optional-method scope was narrowed to the four necessary checks above for workload control; it remains a proposal until confirmed.

Next gate: user approves notes/plan_confirmation.md and this draft (or requests revisions). Then the agent prepares Excel instructions and an empty human-evidence record. Student checks stay pending. Workflow A (derive/freeze sample) needs its own subsequent approval; B (main estimates/test), C (roles/sensitivities) and interpretation also pause for approval. Adjustment stays outside the default plan and requires a separate proposal. Publication and GitHub synchronization require later review and explicit authorization.

## 2026-12-05 clarification-only review update

The user asked to document an exact independent-input allowlist and corresponding mandatory reads, the missing-AIAcc extreme-group difference-bound formula, and a consistent local-only policy for all respondent-level data. Employment sensitivity is explicitly non-default. These clarifications do not change the proposed sample, outcome coding, experience bands, role mapping, statistical methods or four sensitivity checks. The report-chat review is not user approval. Draft v0.4 remains awaiting formal user confirmation and separate Workflow step approvals. No main analysis was run, no outcome was recalculated and no independent input package has yet been assembled.

## Formal user approval event - 5 December 2026

The user explicitly approved this v0.4 plan and the corresponding confirmation table. The prior pending/draft statements in dated change-log paragraphs describe their earlier state and are superseded by this actual approval event. No analytical rule changed. The Autonomous results-free specification and role mapping are frozen before any Workflow outcome generation. Excel instructions/template are prepared for student action, not completed human verification. Workflow A is a proposal awaiting separate approval.
