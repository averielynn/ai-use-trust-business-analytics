# Workflow versus Autonomous: original frozen v0.4 audit

Status: completed; stopped for user/report-chat review. User authorized read-only integrity and cross-run audit. Regression D is excluded from all comparison metrics and evidence snapshots. No new model, research question, independent rerun or hypothesis test was introduced. Independent files and sealed Workflow results were not edited.

## What was checked and preserved

Producers: src/21_audit_run_integrity.py (integrity and original evidence), 22_compare_original_v04.py (full-precision comparison and labeled source reconstruction), 23_write_comparison_review.py (code/process/coverage audit and this report). Machine-readable evidence is under results/comparison/. Before investigating discrepancies, exact original sealed code/logs/reports/aggregate outputs, manifest and separate pre-run baseline receipts were copied to evidence/; no raw or respondent-level derived data were copied there.

The integrity audit passed 189 checks, covering all 23 independently sealed authored files, their byte counts, complete inventory coverage, input hashes, frozen specification/mapping/source identity and A/B/C main-project receipts. notes/seal.sha256 matches notes/seal.json. Its location in the same directory means this is a self-consistency check, not an independently witnessed external output seal.

## External input baseline: resolved now, with a precise limit

Actual input_manifest.json SHA-256:

`14a0d2d84852fcf181b0c392cf4d22d2ce9e6f591cc3ceacc1c33ff7c080e1bb`

It matches BOTH external main-project assembly and validation receipts retained before the independent run's seal. Every assembled input also matches its pre-run externally retained hash, and the normative specification/mapping is byte-identical to the original frozen v0.4. The independent package did not contain the external digest, so its original report correctly limited itself to internal consistency. This audit now adds a separate pre-run input-identity comparison. It is not trusted-third-party certification, proof of no contamination, or external authentication of the result seal's historical timing/authorship. Independent results must not be changed merely to remove the original report's historically accurate limitation.

## Numerical comparison and tolerances

There are **235 direct sealed-versus-sealed scalar comparisons** of original common A/B/C outputs. In addition, **359 checks** use explicitly labeled audit-derived companions or source reconstruction for artifacts absent from one side. These are different evidence classes and must not be described as equally direct historical cross-run comparisons.

Across all 594 recorded scalar checks: 586 are exactly equal, 8 differ only within numerical tolerance, and 0 exceed tolerance. All count differences are zero. The largest floating difference is 5.5511151231257827e-17 in probability units, confined to Wilson endpoints; formulas agree and operation ordering differs. Primary Pearson and pre-specified contrast values agree exactly at saved precision.

Counts require exact equality. Floats pass if abs(delta) <= max(absolute tolerance, 1e-12*max(abs(values))). Absolute tolerances: probabilities/p-values 1e-12; percentage-point contrasts and statistics 1e-10; expected counts 1e-8. Full precision is compared before display. Every row saves values, signed/absolute difference, tolerances, difference type, source references and whether Workflow values were originally sealed or derived during audit. See common_sealed_numeric_comparison.csv, numeric_comparison.csv, numeric_summary.json, display_differences.csv and audit_derived_aggregate_checks.csv.

The comparison covers:

- Identical original source/spec/mapping hashes and exact primary filtering order; primary count 20,285, valid-experience missingness base 20,512, all exclusions and group denominators.
- Five-level counts/proportions overall/by band, binary distrust numerators/denominators/proportions/Wilson intervals, observed/expected Pearson cells/statistic/df/p and pre-specified Newcombe endpoints.
- All eight observed mapped-role summaries and intervals; the independent zero-sized Missing placeholder remains null, not 0%.
- All three restrictions applied independently, retained/excluded counts, band estimates and Newcombe contrasts; missing-AIAcc D/V/M/group and crossed extreme-group identification bounds.
- Audit reconstruction of sample/code semantics against original raw data and Workflow local selected rows: zero membership/coding discrepancies. Autonomous did not retain respondent-level sample records; this is not direct inspection of its historical in-memory rows. No respondent identifiers or row profiles were exported.

## Real differences and output gaps

The full machine-readable classification is qualitative_differences.csv. These are not hidden by the numerical agreement:

1. **Specification-transfer/output coverage gap (F001):** frozen main plan v0.4 requires original-label role constituent counts. That explicit deliverable was omitted from the sanitized independent specification. Workflow C emitted the constituent table; Autonomous emitted mapped-role counts only. The audit reconstruction agrees with the Workflow constituents, but does not retroactively create an Autonomous output. No mapped-role estimate impact was detected. This is a genuine handoff requirement-coverage omission, not evidence that Autonomous disregarded an explicit constituent-table instruction in its supplied frozen spec. Keep the frozen spec unchanged; any future revision needs a new approved version.
2. **Workflow output omission (F002):** the separate trust/neutral/distrust companion required by the plan/spec was not emitted by Workflow B, although its five-level table retains all required information. Autonomous did emit it. Audit-derived three-category counts match, and are separately labeled; they are not original Workflow output.
3. **Defensive-method difference (F004):** Workflow checks task conflicts in the valid-experience missingness base and stops on a conflict; Autonomous flags conflicts only in primary cases, then applies the current-token union without an explicit stop. Actual conflict counts are zero, so no observed selection effect. A base unanswered-matrix count and a primary unanswered-matrix count have different denominators; task-specific Writing-code unknown is yet another definition. Aligned primary diagnostics match.
4. **Representation/precision (F003/F005/F006/F007):** independent outputs add a null Missing role placeholder and extra five-/three-category sensitivity distributions; these are compatible extra descriptions, not extra tests. Primary report percentages use two versus six decimals. Eight machine-level Wilson differences are floating-point operation-order differences within tolerance. No sample/coding or implemented numerical-formula discrepancy was found.
5. **Presentation (F010):** the independent report's second/third sensitivity sections have pipe rows after intervening prose but no repeated Markdown header/separator. Machine-readable tables are complete; normal CommonMark may not render those sections as tables. Rebuild final presentation separately if reused; do not edit the seal.

## Process, errors and provenance limits

The independent mistakes log records an initial CSV field-size failure, a finalizer encoding failure and a subsequent missing-seal check. The sealed event log includes the parser failure, but omits discrete entries for the finalizer/missing-seal failures. Only corrected final scripts and retrospective error prose are sealed; no original failed-source snapshot, complete stderr or exhaustive tool transcript is available. The audit can confirm those records exist and current code/seal is valid, not independently authenticate every historical failure. The default parser-limit failure also occurred in Workflow source intake; that common environment issue is not itself proof of copied code or clean independence.

Autonomous did not perform/retain the source-ID uniqueness and row membership evidence that Workflow A did. Current audit reconstruction confirms the pinned source has 0 duplicate and 0 missing IDs, but must not credit the independent run with checks it did not perform. Its primary projection avoids retaining IDs and all respondent-level intermediates remain local/absent from public evidence.

Reviewed code imports ordinary standard/scientific libraries and uses run-local inputs/output paths; no Workflow code import, external-result retrieval, regression or extra hypothesis-test family was found. Available self-authored logs assert no original-project/other-chat/internet access. They are NOT a complete filesystem/tool/chat access trail. An initial empty workspace inspection is described in choices; its full host trace is unavailable. Thus the audit cannot certify that no external material was ever read or that context was absolutely uncontaminated. Code differences and matching hashes support the intended separately implemented comparison, not a cryptographic proof of intellectual independence.

Workflow recorded model identity Codex, Autonomous recorded GPT-6 from its developer identity; exact backend snapshots are unavailable. Do not claim verified different-model replication. Both use common source data, normative definitions and scientific libraries; agreement cannot exclude common-mode mistakes. Survey self-selection, missing experience/accuracy, measurement ambiguity and the previously known website/export denominator discrepancy remain unresolved. No causal/population/retention/payment claim follows.

## Accurate wording for the final submission

> A separately executed implementation, supplied as the Autonomous run, reproduced the common frozen-v0.4 A-C sample counts and numerical summaries within explicit audit tolerances. The input manifest and all inputs matched separately retained pre-run hashes, and the submitted output seal passed internal integrity checks. The audit also identified a role-constituent output requirement omitted during specification sanitization, a missing standalone Workflow three-category companion, and limits in historical execution/error evidence. This comparison supports consistency for this dataset and specification; it is not manual verification, proof of no contamination, or a general reliability guarantee for agents.

The numerical agreement is not a reason to manufacture errors; the documented output/specification/provenance gaps are the real findings. No original results/specs were overwritten or repaired. Any proposed future correction is separately versioned and requires authorization where it changes an agreed specification. Human independent verification remains PENDING. Stop here for report-chat/user review. No D comparison, new model, GitHub upload or Blackboard submission.
