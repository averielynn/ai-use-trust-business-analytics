# Source and field audit - 2025 Developer Survey

Project: *AI Use and Trust Among Professional Developers: Differences by Professional Work Experience and Role*.

Date: 4 December 2026. **Status: intake only; plan unapproved.**

## Scope and evidence

Official data, schema, PDF questionnaire, question-bank source archive, methodology page and license notices were downloaded and hashed. The raw originals were not edited. No row-level respondent data or open text were printed to the model. The raw CSV was parsed locally and only aggregate diagnostics were exposed.

All data counts in this report come from `results/intake/audit_summary.json`, `provisional_row_flow.csv`, `field_missingness_current_professionals.csv` or `usage_accuracy_presence.csv`, produced by `src/01_audit_sources.py`. Source sizes/hashes/versions come from `data/source_manifest.json`, produced by `src/00_acquire.py`. Questionnaire text and previews come from `src/02_inspect_questionnaire.py`, alongside exact archived YAML in `instrument_evidence.json`.

## Completeness and quality checks

| Check | Observed result |
| --- | ---: |
| Public response rows | 49,191 |
| Public columns | 172 |
| Distinct response IDs | 49,191 |
| Missing / duplicated source response IDs | 0 / 0 |
| Rows with too many / too few parsed CSV cells | 0 / 0 |
| Unexpected nonmissing AISelect / AIAcc labels | 0 / 0 |
| DevType values containing a semicolon | 0 |
| YearsCodePro present | No |

These are successful automated checks, not independent human verification and not proof of response truthfulness. The official methodology's total of 49,009 differs by 182 from this source export. Under-18 labels were not observed, so the count difference has not been explained by that simple check. No undocumented deletion was applied to force agreement.

## Provisional eligibility, not an approved sample

| Diagnostic step | Before | After | Excluded at step |
| --- | ---: | ---: | ---: |
| Read public file | 49,191 | 49,191 | 0 |
| Self-described professional developer | 49,191 | 37,467 | 11,724 |
| Daily, weekly or monthly/infrequent current AI use | 37,467 | 21,034 | 16,433 |
| Five-level AI accuracy response available | 21,034 | 20,775 | 259 |
| Integer WorkExp in instrument range 1-100 | 20,775 | 20,285 | 490 |
| Role observed after those provisional restrictions | 20,285 | 20,285 | 0 |

These filters are diagnostic applications of proposed rules. They have not created a derived analytical dataset, finalized the sample or run the primary comparison. The full raw export remains unchanged.

Among the 21,034 professional current users before complete-case restriction, WorkExp is missing for 522 and AIAcc for 259. After requiring AIAcc, an additional 490 lack valid recorded experience. The counts differ because some missing fields overlap; do not subtract marginal missingness counts as if disjoint.

## Coding and routing findings

1. AISelect has three current-use categories and two non-use categories. Planning soon is not actual use.
2. AIAcc contains five ordered trust responses. Neutral is not distrust. AISent measures a different construct.
3. AIAcc is not gated by use status in the archived survey flow. The raw export also contains AIAcc answers for respondents in both non-user categories, confirming that answering trust alone does not establish use.
4. WorkExp is general professional experience, not developer-only professional experience. The prompt instructs zero-year respondents to leave blank, creating an irreducible zero/nonresponse ambiguity.
5. DevType is single-select in the 2025 questionnaire/source, matching the absence of semicolon lists in the CSV. Some professional-identity respondents select Student or Retired roles; do not silently override one self-report using the other.
6. AISelect refers broadly to development AI. A stricter `Writing code` use definition can be constructed from the two current AITool matrix columns, but missing task answers are not evidence of non-use. Among the provisional professional/current-use pool, both current-task columns are missing for 4,361 respondents. This makes the strict sample a sensitivity analysis with a changed denominator, not a harmless recode.
7. Imported official source says WorkExp is numeric 1-100 and optional; it does not license treating all nonmissing numeric values as substantively plausible. Retain instrument-valid values in the proposed primary coding and assess high-end values explicitly in sensitivity work after approval.

## Methodological limits

The official methodology describes voluntary participation recruited mainly through Stack Overflow's own channels. No probability-sample inference or claim to represent every developer is justified. Experience differences could reflect roles, tasks, selection and other unobserved factors. Stated distrust does not establish actual verification behavior or measured error rates. AI adoption, accuracy trust and favorable sentiment must stay separate.

The current documents are not a preregistration before any published finding was seen: the agent saw the official AI page's experience-related narrative while locating documentation. No project-specific distrust-by-experience or distrust-by-role outcome has been computed. This exposure is documented to avoid a false claim of complete outcome blindness.

## Remaining approval and verification gates

Approve plan.md before creating the final derived sample or computing primary rates/tests. Then prepare the user's three intake checks from the original CSV. Human checks, independent headline recomputation, Workflow approvals, Autonomous execution and final reports are all pending.

The complete raw export is retained locally; no publication is authorized. A separate data-minimization/packaging decision is needed because of open-text fields and file size. No HoloTree results, code or reflection material belong in this submission.

## Pre-analysis construct clarification

The active label for WorkExp is **Professional work experience (years)**. This variable cannot distinguish software-development work from other professional work. Age, role, task and organizational environment may be associated with any eventual pattern. YearsCodePro is absent and will not be inferred. No primary estimate or model existed at this revision, so no numerical recalculation or estimate-bias claim is warranted. Candidate <5 / 5 to <10 / 10+ groups are pending availability review and approval.
