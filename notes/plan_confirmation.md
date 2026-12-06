# Approved plan confirmation - v0.4

**Status: formally approved by the user; scope frozen. Workflow A and later executions remain separately gated. Human verification is PENDING.**

Title: **AI Use and Trust Among Professional Developers: Differences by Professional Work Experience and Role**.

The full specification is plan.md. This table is the concise decision record. The user has now approved it, freezing the plan; this does not replace separate approvals for each major Workflow step. The exact approved pre-status-update copy and hashes are preserved in notes/approvals/v0.4/.

| Decision | Approved rule | Reason | Effect / limitation |
| --- | --- | --- | --- |
| Primary sample | MainBranch exactly professional developer; current AISelect; valid five-level AIAcc; WorkExp integer 1-100 | Directly matches self-reported profession, actual use, substantive trust response and recorded experience | Provisional joint n=20,285. Complete-case association among survey respondents, not all developers. No additional employment/age/country/role exclusion; no outcome-based selection |
| Current AI use | Daily, weekly, or monthly/infrequently; exclude both non-use options and missing | Planning to use is not use | Measures development-process AI, not exclusively code generation; stricter coding sample is sensitivity only |
| Explicit distrust and denominator | Numerator: Somewhat distrust + Highly distrust. Denominator: all five valid AIAcc responses within the primary sample | Retains neutral responses without calling them trust or distrust | Neutral counts as not explicitly distrusting. No separate unknown answer exists in AIAcc. NA/blank excluded, never zero; unexpected labels stop for review. AISent is not substituted |
| Professional work experience (years) | <5 (recorded 1-4), 5 to <10 (5-9), 10+ (10-100) | Nonoverlapping user-suggested boundaries, each with ample available responses; no outcome inspection used | Missing WorkExp stays unallocated, never zero. These are professional-work years, not developer tenure or seniority. Four provisionally eligible values >60 remain primary and are checked in sensitivity |
| Supplementary roles | Single-select exact mapping: full-stack, back-end, front-end, architect, AI/ML engineer, data engineer, engineering manager; all remaining documented labels to Other reported roles | Bounded, interpretable coverage of application, systems, AI/data and management roles without role-by-outcome search | Same primary sample. Other is heterogeneous. Keep missing separate, do not split roles or silently accept unknown labels. Descriptive only, no role ranking/significance claims |
| Primary summaries and test | Three group numerators/denominators/rates, 95% Wilson intervals; one non-directional 3x2 Pearson chi-square at .05; one 10+ minus <5 percentage-point contrast with 95% Newcombe interval | Combines understandable effect magnitude/uncertainty with one omnibus test | Check expected counts after approval; if any expected cell <5, stop and propose a revision. No all-pairs testing, causal inference or population-representativeness claim. Non-significance is not equality |
| Necessary sensitivity checks | (1) daily/weekly only; (2) current Writing code matrix use; (3) exclude WorkExp >60; (4) AIAcc missing-answer bounds by band and for the extreme contrast | Covers frequency, actual code-writing construct, implausible high-end values and missing-outcome uncertainty | Same definitions/contrasts, no new significance-test search. Coding-use restriction changes the estimand; missing WorkExp is not repaired by bounds. Employment and highly-distrust-only extensions are outside default scope |
| Adjustment and additional scope | No adjusted model in the default execution; consider only through a later separate proposal if needed | Keeps one principal question manageable | No geography, age-group comparison, NLP, additional year or YearsCodePro proxy |
| Autonomous input isolation | Exact incoming file allowlist in notes/autonomous_input_allowlist.md; frozen results-free approved spec/data dictionary, approved mapping, local pinned data/instrument/license files and source-only downloader | Share source and normative definitions, independently implement analysis | Replace mandatory reads using notes/templates/autonomous_AGENTS.md; exclude main handoff/mistakes/history/reports/results/code/tests and all answer keys. Fresh local context; no package assembled yet |
| Missing-AIAcc extreme contrast bounds | Group bounds [L_low,U_low] and [L_high,U_high] imply 10+ minus <5 bounds [L_high-U_low, U_high-L_low], multiplied by 100 for percentage points | Crossed endpoints cover all missing-answer assignments | These are worst-case identification bounds, not confidence intervals; they do not solve missing WorkExp or voluntary-response selection |
| Respondent-data publication | All original/derived respondent-level data stay local, including subsets/compressed/private Excel/Autonomous inputs; submit pinned downloader, hashes, code, documentation and reviewed aggregates | Uniform local-only policy across plan, README, repository plan and active ignore rules | No subset publication option, Git LFS/release upload or full raw-data submission ZIP. GitHub synchronization still requires later authorization |


## Availability evidence, not outcome results

Producer: src/06_check_band_availability.py. Files: results/intake/band_availability/candidate_band_counts.csv, availability_summary.json and row_flow.csv.

| Professional work experience (years) | Current professional AI users with valid WorkExp | Also have valid AIAcc | AIAcc unavailable |
| --- | ---: | ---: | ---: |
| <5 (recorded 1-4) | 4,230 | 4,146 | 84 |
| 5 to <10 | 4,749 | 4,688 | 61 |
| 10+ | 11,533 | 11,451 | 82 |
| Total | 20,512 | 20,285 | 227 |

Another 522 current professional users have missing WorkExp and are not assigned to a band. The group audit does not count trust-level answers, construct explicit distrust, calculate trust/distrust proportions or run tests. Sufficient overall band n does not prove that the eventual test's outcome expected cells meet its assumptions.

## Approval sequence and evidence

1. User confirms or revises this entire proposal once. Record the actual reply/date and hash the resulting approved plan and mapping. No approval is implied by silence.
2. Agent prepares instructions for three Excel intake checks plus an empty evidence template. User performs them from the original CSV and supplies their own formulas/filter history/results. Preparation is not completion of human verification.
3. Agent proposes Workflow A (derive/freeze sample and coding), waits for approval and only then executes it. Workflow B (main summaries/test), C (roles/sensitivities) and interpretation each have a separate pause. Log actual approvals, choices and outputs as they happen.
4. After approval, freeze a sanitized normative specification before Workflow outcome production; later assemble only the exact allowlisted local inputs for a genuinely fresh Autonomous session. Do not copy the full working plan/data dictionary or main-project AGENTS/handoff/mistakes/history/reports/results/code. Share source and approved definitions but independently author the analysis. Seal the independent run before comparison. Never label a same-context rerun independent.
5. Publication and GitHub synchronization are separate later review gates. No repository has been created or uploaded.

Potential future intake-check targets: source response count/uniqueness; professional identity plus current-use count; AIAcc missing count within that pool. These remain unperformed human checks. Do not copy AI output into a record as if independently recalculated.

## Clarification-only change record, 5 December 2026

The sample, current-use definition, binary outcome/denominator, experience groups, exact role mapping, primary methods and four sensitivity checks are unchanged from v0.3. Only independent-input isolation, the explicit missing-outcome contrast-bound formula and a consistent local-only data policy were clarified. Employment sensitivity is a non-default extension in both plan and dictionary. The report-chat review and this clarification request are not formal user approval. Draft v0.4 remains awaiting confirmation; no primary analysis or independent run was executed.

## Actual approval event - 5 December 2026

The user formally approved v0.4 and this confirmation document in the latest user turn. See notes/approvals/v0.4/approval_record.json for the actual quote, authorization limits and hashes. Earlier dated pending/review statements remain historical. Student verification, Workflow A execution, all later steps, Autonomous launch, GitHub synchronization and Blackboard submission are not completed or authorized by this approval. Only freeze/preparation and a Workflow A proposal are authorized now.
