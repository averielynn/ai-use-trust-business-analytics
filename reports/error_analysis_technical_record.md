# Error analysis - draft for factual review

Status: DRAFT, prepared after the original-v0.4 cross-run audit on 6 December 2026. This is a separate error-analysis document, not a personal reflection. Human independent verification remains PENDING. No student result, experience or judgment is invented. All original Workflow seals and the first Autonomous run are preserved; no rerun or model change was performed for this draft.

## Finding and evidence standard

The accurate combined conclusion is: **numerical agreement; omissions in original specification/output coverage; limited process evidence**. Agreement is restricted to the checks and dataset described in reports/workflow_vs_autonomous.md and results/comparison/. It is not human verification, proof of no contamination or evidence that agents are generally reliable. No errors were manufactured to make the reflection more interesting.

Sources for factual findings are mistakes.md, results/comparison/qualitative_differences.csv, numeric_summary.json, integrity_checks.json, preserved original-byte evidence and the numbered producers21/22/23. Post-audit aggregate additions are separately dated under results/post_audit_supplement/20261206_v1/, produced by src/24_post_audit_tables.py. They do not change what the original runs produced.

## 1. Specification-transfer omission: original-label role constituent counts

**Location and detection.** Frozen main plan v0.4 section6 requires preserving the exact role mapping and original-label constituent counts. The sanitized frozen Autonomous specification retained the mapping and mapped-role summaries, but omitted an explicit constituent-count output requirement. Workflow C emitted results/workflow/C/role_constituent_counts.csv; the sealed Autonomous run emitted only mapped-role summaries. The audit identified the mismatch by reading the original plan, frozen spec, actual output inventory and independent code, rather than comparing conclusions alone. Evidence: comparison finding F001/D006 in mistakes.md, with original line/file references.

**What failed and why.** A required output was lost during specification sanitization. The documentary difference is directly observable; the author's internal reason is not known. The earlier broad claim of complete normative equivalence was too strong. This should not be misrepresented as Autonomous ignoring an explicit constituent-table instruction in the supplied spec.

**Actual impact.** No mapped-role count, distrust numerator, proportion or interval discrepancy was detected. Current source reconstruction agrees with Workflow's constituent counts. The failure concerns transfer and coverage, not demonstrated estimation bias.

**Post-audit response.** Original input/spec/output seals remain unchanged. The dated role_original_option_counts.csv supplement republishes the already-existing Workflow constituent table with source, producer, generation time and explicit post-audit status. It is not called an Autonomous output. Any future amendment to the independent spec requires a new approved version; this run is not retroactively made more complete.

**Prevention.** Before future launches, check each required deliverable against the sanitized specification and expected artifact structure, without numerical answer keys. Preserve an explicit requirement-to-spec-to-output checklist, including residual-group constituents, not only formulas and main estimands.

## 2. Workflow output omission: separate trust/neutral/distrust companion

**Location and detection.** Plan/spec require the three-category descriptive companion as well as five levels. Workflow B retained all five-level aggregate counts but did not separately emit the companion. Autonomous did emit it. Evidence: F002/D007 and the two sealed inventories/tables.

**Actual impact.** Neutral was preserved and never coded as distrust; no binary outcome error was found. All counts needed for the companion already existed. The omission reduced explicit output coverage rather than changing the analytical sample or result.

**Post-audit response.** src/24_post_audit_tables.py regroups only the saved Workflow five-level aggregate table into Trust, Neutral and Distrust, retaining every denominator. It reads no respondent data and performs no new statistical analysis. The result is checked against the prior audit-derived companion and saved with generation metadata as trust_neutral_distrust.csv. It is explicitly NOT original Workflow B output. The original missing-output finding remains valid even though the supplementary table is now available.

**Prevention.** Review artifact coverage against the approved plan, not merely whether existing tables can theoretically reconstruct a missing deliverable. Check sample/denominator and neutral semantics separately from document completeness.

## 3. Task-conflict defensive coverage differs; no observed conflict error

**Observed difference.** Workflow checks task-status conflicts across the valid-experience missingness base and stops before applying the strict coding-use sensitivity if conflicts occur. Autonomous flags conflicts within primary complete cases, then uses the union of current Writing code tokens without an explicit conflict stop. Evidence: F004, producer14 and sealed independent producer01.

**Actual impact.** No eligible actual task conflict was found, so no current sample or estimate discrepancy is attributed to this difference. A hypothetical bad case is not presented as an error that happened. Entire-matrix blanks, task-specific unanswered Writing code and different base/primary denominators are distinct diagnostics; their unequal counts must not be falsely labeled a coding discrepancy.

**Response and prevention.** Preserve both implementations and record the coverage difference. Future approved specifications should make conflict scope and stop/flag handling explicit and test those contracts using synthetic edge cases. No sealed code was strengthened or rerun after seeing this audit result.

## 4. Error and process evidence is incomplete

**What the records contain.** The independent mistakes log records an initial CSV field-size failure, a finalizer encoding failure and a subsequent missing-seal verification failure. Its event log records the parser failure, but lacks discrete finalizer-failure/missing-seal events. Only corrected final scripts and retrospective error prose are sealed; original failed-source versions, complete stderr and an exhaustive tool-access trace are unavailable. Evidence: F008 and sealed notes/mistakes.md/run_log.json/code snapshots. These are run-recorded errors, not historical episodes independently authenticated by this audit.

**Verification-coverage limit.** Autonomous did not retain respondent-level sample records or source-ID uniqueness checks. Current audit reconstruction checks pinned-source uniqueness and the sealed logic against Workflow local rows, but must not retrospectively credit the independent run with those checks. This is not a request to publish respondent identifiers or row-level data. Evidence: F009 and coding_and_membership_audit.json.

**Input identity versus process independence.** The audit matched input_manifest.json and every input to the main project's separately retained pre-run hashes. This resolves the input-baseline limitation that the independent report correctly stated at run time. The output seal and digest are stored together, however, so they establish current self-consistency rather than contemporaneous external output certification. Static code and self-authored logs show no external-result read, but cannot prove no external material was ever accessed. Exact serving model snapshots are unavailable; different model replication is not established. Evidence: F011/integrity_checks.json/code_and_process_review.json.

**Actual impact and response.** Current saved outputs and common numerical summaries validate within stated tolerances. What cannot be recovered is a complete historical execution/access trail. No transcript, approval, failed code version or timestamp was invented. The run is retained rather than rerun to conceal its limitations.

**Prevention.** For future runs, record actual tool outcomes and timestamps as they occur, preserve failed artifacts safely before corrections, capture stderr, and seal an external digest at the intended handover time. Distinguish such evidence from retrospective summaries. Complete access provenance still has practical limits and does not become proof of general reliability.

## 5. Genuine earlier errors and other differences, kept in context

- The Workflow source-intake CSV parser hit the default field-size limit before producing the intended audit. Raising parser capacity corrected the technical failure without changing original bytes or dropping respondents. Evidence: E001 and notes/evidence/E001_parser_failure.txt. Autonomous independently records the same class of failure; shared environment behavior is not proof of copied code or clean independence.
- The user required precise WorkExp terminology before primary analysis. The initial audit already distinguished general professional work from software-development tenure; wording and proposed grouping clarification must not be retold as proven numerical bias. WorkExp remains Professional work experience (years), and zero/missing cannot be conflated. See D004 and the preserved history.
- The official-site/export total discrepancy remains an unresolved source discrepancy, not an invented agent error. No undocumented exclusions were imposed to force agreement.
- Tiny Wilson floating-operation differences, different display precision and a null zero-sized Missing-role placeholder are explained representations, not sample or formula failures. Some independent sensitivity Markdown rows lack repeated table headers; machine-readable outputs are complete (F010). These issues remain in the original evidence; final presentation can be rebuilt separately.
- The optional Workflow-only regression D is outside the original Autonomous comparison. Its genuine pre-fit authoring failure and post-fit numerical warnings, plus scalar verification without refitting, remain documented in E002/E003 and reports/workflow_D.md. Do not mix them into an A-C cross-run discrepancy or claim the independent run validated D.

## 6. What the checks support, and what remains pending

The audit records direct common-output comparisons separately from audit-derived reconstructions. Counts match exactly; remaining tiny float differences fall within explicit per-unit tolerances. All planned directions/uncertain results were retained. No numerical correction or replacement of sealed results was justified.

The post-audit tables make missing presentations available with honest provenance. They do not erase the original coverage gaps or expand the original run. Shared data/specification/libraries can create common-mode mistakes despite agreement. Voluntary response, missingness, measurement and model limitations remain; no causal, representative-population, superior-error-detection, retention or payment claims follow.

Manual Excel checks and independent headline recomputation remain unperformed in the available evidence. Their results must be supplied by the student. A one-page personal reflection remains unwritten here; the student must provide and confirm their own judgments. This draft requires report-chat factual review and final editing before submission. No GitHub publication or Blackboard submission is authorized by its existence.
