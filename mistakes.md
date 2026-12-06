# Error, discrepancy and verification log

Only genuine observed events are recorded. Methodological risks are not called discovered analytical errors. No main analysis has been run.

## E001 - CSV parser field-size limit, observed 2026-12-04

- Stage: source intake, first execution of src/01_audit_sources.py.
- Original result: `_csv.Error: field larger than field limit (131072)` while iterating the full official CSV.
- Detection: actual nonzero process exit and traceback, not a numerical audit finding.
- Cause: the standard-library CSV parser's default field limit was too small for a field in the full export. No claim is made about that field's text or respondent.
- Correction: explicitly set `csv.field_size_limit(16 * 1024 * 1024)` before reading. Do not alter source bytes, remove rows or print the long field.
- Impact: first attempt stopped before summary completion. No study estimate was generated or accepted from it. Subsequent complete audit succeeded.
- Evidence: notes/evidence/E001_parser_failure.txt transcribes the actual tool error; src/01_audit_sources.py contains the correction; results/intake/audit_summary.json contains completed source/row checks.
- Prevention: establish parser limits and verify row structure/counts when acquiring a new full survey export. A script producing partial files is not a successful completed run.

## D001 - Official website and downloadable file denominator differ

- Official methodology states 49,009 responses; pinned results.csv contains 49,191 rows and unique IDs. Difference: 182.
- Source: raw/methodology.html and results/intake/audit_summary.json, producer src/01_audit_sources.py.
- Status: unresolved source discrepancy, not an agent-created numerical error.
- Response: disclose both, retain the pinned source, report explicit sample flow. Do not invent the publisher's exclusions or claim exact reproduction of official website denominators.

## D002 - Old-year assumptions would be inappropriate, but were not applied

The 2025 instrument uses single-select DevType and has no YearsCodePro in this export. WorkExp's zero-year instruction means missing cannot be filled with zero. These were identified before main analysis. They are documented preventive findings, not deliberately introduced mistakes.

## D003 - Prior published narrative was visible

While locating official documentation the agent opened the official 2025 AI page, which includes published aggregate and experience-related findings. The plan was written after this exposure. Do not claim a fully outcome-blind preregistration. The project's own experience/role outcome rates and tests have not been computed.

## Successful checks (automated, not human)

- Downloaded-source SHA-256 matches against the manifest.
- CSV shape consistency and source ID uniqueness.
- AISelect and AIAcc nonmissing labels belong to the documented options.
- Single-select role representation agrees with the instrument.
- All provisional row-flow steps reconcile before/after/excluded counts.

Evidence: results/intake/ files, producer src/01_audit_sources.py. Human verification remains pending even where automated checks pass.

## Technical authoring note

A later patch adding extra CSV diagnostics failed its context match and made no change. The corrected patch was then applied and the intake script rerun successfully. This was an editing/tool issue with no analytical result impact. The earlier parent-project errors and all HoloTree errors are outside this project's evidence.

## D004 - Pre-analysis variable-interpretation clarification, user-authorized 2026-12-04

- Issue: the original working title used the broad phrase *Developer Experience*, which could suggest software-development tenure or job seniority. The user required a precise construct and title before analysis.
- Source check: official schema `QID14`, `qname=WorkExp`; questionnaire PDF page 6; pinned official question-bank member `questions/education-career/WorkExp.yaml`. The item explicitly asks for professional work experience, with zero instructed to be left blank. The 2025 export has no YearsCodePro.
- Accurate account of discovery: the initial source audit and draft dictionary had already documented this distinction. The user then explicitly required consistent terminology across title, labels and explanations. This is a pre-analysis construct/wording correction, not proof that the existing parser had treated WorkExp as software-development tenure.
- Correction: title now *AI Use and Trust Among Professional Developers: Differences by Professional Work Experience and Role*. Mandatory WorkExp label: **Professional work experience (years)**. Professional-developer identity does not imply all prior jobs were software development. No YearsCodePro proxy may be built from YearsCode, age or education.
- Actual impact: titles/wording, interpretation guardrails and the unapproved grouping proposal changed. The previous four candidate bands are superseded by the user's three suggested candidate boundaries, still pending availability review and approval. No primary analysis, approved sample, chart, model, Workflow run or Autonomous run existed. Numerical intake code and outputs were not recalculated or changed. No estimation bias is claimed.
- Preservation: seven original active documents were snapshotted with hashes in `notes/history/20261204_scope_v0.1/MANIFEST.json` and marked superseded. Current correction audit: `results/intake/scope_revision_audit.json`, producer `src/04_apply_scope_revision.py`.
- Prevention: every future table/axis uses the exact construct label. Both Workflow and Autonomous must use the same approved revised plan. Never name groups Junior/Mid-level/Senior, assume a direction, equate experience with error-recognition ability or make causal/product-retention/payment claims from this survey.

## Successful candidate-availability check, 2026-12-04

src/06_check_band_availability.py verified the original hashes, disjoint/complete valid integer bands, count reconciliation and final joint eligibility matching prior intake. Its row-flow applies WorkExp before AIAcc, unlike the earlier intake order; the same final count confirms equivalence of the joint restrictions. The different intermediate missing counts are not an error and should not be mislabeled as conflicting results. No trust-level frequencies, distrust rates or tests were computed. This successful automated check is not independent human verification.

## D005 - Pre-analysis documentation consistency issue, clarified 2026-12-05

The report-chat review and user request identified inconsistent documentation: the old plan/dictionary still suggested considering a minimized respondent subset while the latest repository policy excluded all respondent-level data; an employment sensitivity sentence also contradicted the four-check default scope. These are document/policy inconsistencies found before primary analysis or publication, not evidence of estimation bias or a data leak. The v0.3 originals are preserved under notes/history/20261205_v0.3_before_clarifications.

Corrected draft v0.4, README, dictionary, repository plan, active ignore rules and handoff now require all original/derived respondent data to remain local. Employment restriction is explicitly a non-default extension. The isolated Autonomous exact-input allowlist and replacement mandatory-read rules close a pre-run contamination risk; no actual independent run was contaminated because none has occurred. Missing-AIAcc contrast bounds are explicitly crossed [L_high-U_low, U_high-L_low], not confidence intervals and not a solution to missing WorkExp. No main analysis or numerical recalculation occurred. The review is not formal user approval.

## Workflow A - successful source-aligned checks, 2026-12-05

After the actual separate user approval, src/workflow/10_prepare_sample.py froze local samples/coding, and separately written src/workflow/11_verify_sample.py checked eligible source-ID sets, exact selected source cells, experience boundaries, scale/neutral/missing coding and task flags. All checks passed with zero row-level mismatches; no source/label/mapping/task-conflict error was found and no runtime failure occurred. These are successful automated checks in the same context, not independent student or Autonomous verification. No error was manufactured to fill the reflection.

Source-quality flags remain: instrument-valid very long work experience was retained/flagged, and unanswered task matrices remain unknown rather than non-use. Counts and scope are in results/workflow/A_availability_checks.json and reports/workflow_A.md (producers 10/11). The published-site/export denominator discrepancy is still unresolved, not corrected by arbitrary row deletion. No outcome rate/difference/interval/test/model was calculated. Historical pre-A states are archived in notes/history/20261205_before_Workflow_A_handoff/.

## Workflow B successful checks and inferential distinction

Earlier no-main-analysis statements are historical. B completed after separate actual user authorization (notes/workflow/B_approval.json). Source/data/spec/code hashes, distribution/binary reconciliation, Wilson synthetic checks, manual Pearson statistic and df=2 closed-form p checks passed; no new numerical/runtime failure occurred. Evidence: results/workflow/B/integrity_checks.json and review_receipt.json, producers 12/13. Initial Matplotlib font-cache construction caused a delay, not failed analysis. An absent requirements.txt inspection was resolved by adding a stage-specific requirements-workflow.txt; no estimate changed.

The omnibus p>.05 and pre-specified extreme-group Newcombe interval excluding zero are both retained. They answer different hypotheses using different constructions, not evidence of a coding error. No extra tests, method changes or invented errors were introduced. Automated checks are not independent student verification. Existing source discrepancies remain unresolved.

## Workflow C - successful checks, no manufactured error

After actual separate C approval, producer14 completed exact single-select role summaries and four fixed sensitivities. Frozen hashes, role totals/constituents, task statuses, row flows and four-corner missing-AIAcc bounds passed. Separately written producer15 reconstructed all reported role/sensitivity/missingness aggregates directly from original CSV and checked Wilson/Newcombe arithmetic; all passed. Evidence: results/workflow/C/integrity_checks.json and source_reconstruction_checks.json. This is same-context automated verification, not student verification or a fresh Autonomous run. No runtime/numerical error discovered. Different entire-matrix-missing vs Writing-code-unknown counts reflect different definitions, not a discrepancy to correct. Existing source limitations remain. All sensitivity directions/intervals retained; no additional hypothesis tests.

## E002 - pre-fit D documentation-authoring encoding failure

The initial Python stdin authoring command returned a Non-UTF-8 SyntaxError before D approval/addendum files or any fit existed. Retried with explicit UTF-8 and English authorization translation. Evidence: notes/workflow/errors/D_pre_fit_authoring.txt. Exact underlying environment cause not established; no analytical impact or respondent data exposure. This is a genuine tooling failure, not estimation bias.

## E003 - D post-fit matmul runtime warnings, investigated

The first and ONLY D model script execution emitted divide-by-zero/overflow/invalid matmul warnings AFTER the captured Logit.fit call. Locations/messages and scope are in notes/workflow/errors/D_postfit_runtime_warnings.txt. The model converged and output finite diagnostics/estimates. fit_warning_count=0 refers only to the fitted-call capture, not script-wide absence of warnings. No claim is made that warnings prove separation or numerical corruption, or that their backend cause is known.

Preserved original code/results, did not refit or change model. Separately written producer17 reconstructed source eligibility and used scalar pattern sums without NumPy matmul for score/information/margins/gradients, independently inverted information, checked coefficient/covariance/interval arithmetic and finite-difference gradients. All matched within recorded tolerances; no numerical impact detected. Evidence: results/workflow/D/scalar_source_checks.json. This successful same-context investigation is not independent human/Autonomous verification. Prevention: capture postprocessing warnings as well as fit warnings and validate numerical outputs with a distinct arithmetic path; do not silence warnings without investigation. No hidden model search or manufactured error.

## Successful Autonomous local-package assembly checks

Actual assembly approval recorded; operator19 built explicit allowlisted inputs and operator20 independently checked contractual path inventory, every input/source/spec hash and read-only no-extra-state conditions. No error found or invented; source/member bytes unchanged. No analysis, new chat or data upload. Original normative spec contains no project numerical answers or debugging history, and no prior implementation/derived sample/report/handoff/D material was transferred. Targeted textual checks supplement exact inventory/manual review; no claim of perfect OS-enforced isolation. Evidence notes/autonomous_preparation/assembly_receipt_run01.json and validation_receipt_run01.json. Human checks remain pending.

## D006 - specification-transfer coverage omission found during cross-run audit

Frozen main plan v0.4 section6 explicitly requires original-label role constituent counts. The results-free independent specification preserved exact mapping and mapped-role summaries but did not explicitly preserve the constituent-count output requirement. Autonomous therefore emitted mapped-role counts but no original-label constituent table; Workflow C did emit it. Evidence: results/comparison/qualitative_differences.csv F001, snapshots and original plan/spec line references. This corrects the earlier broad claim of complete normative equivalence: output-requirement transfer was incomplete. No mapped-role numerical impact detected; audit source reconstruction agrees with Workflow constituents. Do not frame this as Autonomous disobeying an explicit received constituent instruction. Frozen inputs/results remain unchanged; any future specification correction must be separately approved/versioned.

## D007 - Workflow three-category companion output omitted

Plan/spec require trust/neutral/distrust companion alongside five levels. Workflow B retained all five-level counts but did not separately emit the companion; Autonomous did. F002 records the genuine coverage gap. Audit-derived companion matches Autonomous, saved separately in comparison/audit_derived_aggregate_checks.csv. It is not a historical Workflow output and no original B file was repaired or overwritten. No binary/neutral coding impact detected.

## Cross-run successful checks and evidence limits

Producers21/22/23 verified original A/B/C and independent sealed/input identities, including the actual input_manifest hash against main-project PRE-RUN external baseline. All common direct numerical comparisons and explicitly labeled audit-derived/reconstructed comparisons pass. Tiny Wilson floating-operation differences, display precision, missing-role placeholder and diagnostic-denominator distinctions are explained, not manufactured numerical errors. Original bytes/differences preserved before investigation. D excluded; no original files changed or new models run.

Autonomous sealed mistakes log records CSV capacity, finalizer encoding and consequent missing-seal failures. Event log is incomplete for finalization failures; original failed-code/stderr/full tool trace absent. These are run-recorded errors with historical evidence limitations, not independently authenticated failure episodes. Current valid seal does not erase the limitation. Some sensitivity Markdown tables lack repeated headers; machine-readable outputs complete. Workflow conflict guard is stronger/different in scope than Autonomous flags, but actual conflicts zero. Independent historical source-ID checks absent; current audit reconstruction now verifies source uniqueness/membership without claiming the run originally checked it.

Matching external INPUT baseline is stronger than self-consistency, but no external contemporaneous output seal or complete access trace exists. Available code/self-authored logs do not establish absolutely no contamination. Model snapshots unavailable; shared source/spec/libraries allow common-mode mistakes. This is AI checking/implementation comparison, NOT human verification or general Agent reliability proof. Human evidence remains pending.

## Authorized post-audit supplementation - original gaps remain historical facts

User explicitly requested no rerun and preservation of both original seals. Producer24 republishes all original-role-option counts already saved by Workflow C and regroups the existing Workflow B five-level table into a new trust/neutral/distrust companion. Every new row has actual generation time/source/original producer/supplement producer and post-audit status. Evidence: results/post_audit_supplement/20261206_v1/ and reports/post_audit_supplement.md. No raw/respondent data read, sample/model/estimate change, or original-output replacement.

D006 specification-transfer omission and D007 original Workflow output omission are NOT retroactively removed by these tables. Task-conflict guard difference remains prospective, with no actual conflict/numerical effect. Historical error/access evidence cannot be invented or repaired through a rerun. Separate reports/error_analysis.md is a factual DRAFT for review, not student reflection. Correct conclusion remains numerical agreement, original coverage omissions, limited process evidence. Human verification pending; no personal judgment/results filled on behalf of the student.
