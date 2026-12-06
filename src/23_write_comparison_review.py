"""Document observed coverage/method/provenance differences; no model or refit.
Qualitative findings are evidence-limited audit judgments, not invented errors.
"""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,ast
R=Path(__file__).resolve().parents[1];O=R/'results/comparison';S=O/'evidence/autonomous';A=Path('/private/tmp/so2025-autonomous-v04-20261206-run01')
def read(p):return json.loads(p.read_text())
def save(p,d):
 with p.open('x') as f:json.dump(d,f,indent=2,allow_nan=False)
def table(p,rr):
 with p.open('x',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def line(path,token):
 for n,s in enumerate(path.read_text().splitlines(),1):
  if token in s:return str(n)
 return 'not found'
findings=[]
def finding(id,kind,title,evidence,impact,status,action):findings.append(dict(id=id,difference_type=kind,title=title,evidence=evidence,observed_impact=impact,status=status,recommendation=action))
finding('F001','specification_transfer_and_output_coverage','Original-label role constituent counts not explicitly carried into isolated spec and not emitted by Autonomous',
 'plan.md:'+line(R/'plan.md','Preserve an exact-label mapping')+' requires exact-label mapping AND constituent counts; frozen spec/analysis_spec.md supplementary-role section requires mapped-role counts but omits an explicit original-label constituent-count deliverable. Workflow C/role_constituent_counts.csv exists; sealed Autonomous roles.json contains mapped groups only, and inspected code emits no original-label table.',
 'No detected effect on mapped-role counts/rates/intervals; audit source reconstruction agrees with Workflow constituent counts. Normative handoff/output requirement coverage is incomplete. Do not blame an unrequested output exclusively on Autonomous.',
 'OPEN_OUTPUT_AND_SPECIFICATION_GAP','Preserve frozen spec and both outputs. Label current audit reconstruction separately. For any future approved spec revision explicitly require original-label constituent counts; do not retrofit this run or claim prior equivalence covered every deliverable.')
finding('F002','output_coverage','Workflow lacks a separately emitted trust/neutral/distrust companion',
 'plan.md:'+line(R/'plan.md','also show trust / neutral')+' and frozen spec/analysis_spec.md:'+line(A/'spec/analysis_spec.md','also show trust / neutral')+' request the three-category companion. Workflow B saves five-level distributions only; Autonomous primary.json additionally emits three_category_distribution.',
 'No coding discrepancy: neutral is preserved and all audit-derived three-category counts match Autonomous. Workflow original output coverage is incomplete, not an observed numerical error.',
 'OPEN_ORIGINAL_OUTPUT_GAP_AUDIT_TABLE_AVAILABLE','Use comparison/audit_derived_aggregate_checks.csv as separately labeled audit-derived companion if needed; never call it an original Workflow output or overwrite B.')
finding('F003','representation_only','Zero-sized Missing role placeholder appears only in Autonomous',
 'Autonomous roles.json includes Missing role n=0, rates/intervals null. Workflow C displays eight observed mapped groups and its integrity checks report no missing role.',
 'No respondent or denominator difference; null is not 0% and no missing respondent is assigned to Other.',
 'EXPLAINED_NO_CORRECTION_REQUIRED','Retain both original representations; do not invent a missing-role rate.')
finding('F004','defensive_method_and_diagnostic_scope','Task conflict scope and stopping behavior differ prospectively',
 'Workflow producer14 checks task conflicts across valid-WorkExp missingness base and stops before strict coding sensitivity. Autonomous producer01 flags conflicts in primary cases only, then applies current-token union without an explicit conflict stop. No conflicts occurred in either eligible actual dataset.',
 'No observed sample/estimate effect. Unanswered-matrix counts differ in scope: A base versus Autonomous primary, and are not interchangeable with task-specific Writing-code unknowns. Audit aligned primary diagnostics match.',
 'EXPLAINED_CURRENT_DATA_NO_CONFLICT_FUTURE_GUARD_DIFFERS','Describe different defensive coverage. Do not report a numerical discrepancy from unlike denominators or infer current data were silently conflict-resolved.')
finding('F005','additional_descriptive_output','Autonomous provides five- and three-category sensitivity distributions beyond Workflow C output tables',
 'Autonomous sensitivities1-3 include five_category_distribution and three_category_distribution; Workflow C saves band distrust/Wilson estimates and contrasts.',
 'Additional descriptive representation uses the approved scale/restrictions; all checked extra tables match audit raw-source reconstruction. It is not a new hypothesis test or model.',
 'EXPLAINED_NO_SCOPE_VIOLATION_FOUND','Keep audit-derived comparison origin explicit; do not claim Workflow historically emitted these extra tables.')
finding('F006','display_rounding','Primary report percentages use different precision',
 'Workflow B table uses two decimals; Autonomous report uses six. display_differences.csv records exact observed report fragments.',
 'Underlying full-precision values agree. No changed estimate.',
 'EXPLAINED_DISPLAY_ONLY','Use one final-report display policy while preserving machine precision and original reports.')
finding('F007','numerical_implementation','Wilson algebra/operation ordering yields tiny float differences',
 'numeric_comparison.csv has nonzero differences only in eight Wilson endpoints, at absolute magnitude 5.551115123125783e-17 in probability units. Both implementations use the Wilson score formula; arithmetic ordering differs.',
 'Within predeclared audit tolerance; no count, main test, contrast or interpretation effect detected.',
 'EXPLAINED_WITHIN_TOLERANCE','Retain differences explicitly; do not round them away before checking or treat them as coding errors.')
finding('F008','error_provenance_limit','Autonomous errors are documented but failure evidence and event history are incomplete',
 'Sealed notes/mistakes.md records CSV field-limit failure, finalizer encoding failure and consequent missing-seal check. run_log.json includes parser failure but no discrete finalizer-failure/missing-seal events; only final corrected code exists. No preserved stderr/full tool transcript or pre-fix code snapshot is in the sealed package.',
 'Current outputs/seal validate. The audit can verify what the records say and current bytes, not independently authenticate every historical failure or original before/after state. Initial empty workspace inspection is described in choices rather than an exhaustive event trace.',
 'OPEN_HISTORICAL_EVIDENCE_LIMIT','Report these as run-recorded errors with evidence limitations; do not invent missing transcripts, timestamps or failed versions.')
finding('F009','verification_coverage','Autonomous did not retain source-key uniqueness checks or row-level sample evidence',
 'Autonomous parser projects necessary fields without ResponseId; checks.json has no ID uniqueness/membership check. Workflow A checks source IDs and retains local selected rows. Comparison reconstructs the sealed Autonomous semantics from pinned raw data and verifies Workflow membership/coding.',
 'Audit now confirms source unique/nonmissing IDs and reconstructed memberships/coding, but cannot inspect historical Autonomous in-memory rows or credit that run with checks it did not perform.',
 'OPEN_HISTORICAL_COVERAGE_LIMIT','Distinguish current audit checks from original independent-run checks; do not require publishing respondent IDs/intermediates.')
finding('F010','report_formatting','Autonomous sensitivity tables2-3 omit repeated Markdown table headers',
 'results/report.md places explanatory paragraphs between sensitivity sections, then pipe rows for sections2-3 without a new header/separator. src/02_finalize.py writes the table header once before the loop.',
 'Machine-readable values are complete; normal CommonMark may show those rows as plain pipe text rather than tables. No statistical impact.',
 'OPEN_PRESENTATION_GAP','If final report reuses these tables, rebuild presentation separately; do not edit the sealed report.')
finding('F011','provenance_boundary','Matching external input baseline does not certify process independence or output seal timing',
 'Current input_manifest.json matches the main-project assembly/validation digest captured before the run seal. Every input matches that external record. seal.json and seal.sha256 are both inside the independent directory; run logs and no-external-access assertions are self-authored, not a complete OS/tool audit trace.',
 'Input identity has a genuine separate pre-run baseline check, now resolved. Output-seal self-consistency is not contemporaneous external authentication. Static code/available logs show no original-project/network-result access, but unseen accesses cannot be ruled out.',
 'OPEN_PROCESS_PROVENANCE_LIMIT','Say observed inputs/artifacts match and available records support intended separation; never claim absolutely no contamination or third-party certification.')
table(O/'qualitative_differences.csv',findings)
# Static imports reviewed without importing/executing independent code.
imports={}
for f in ['src/01_analyze.py','src/02_finalize.py']:
 tree=ast.parse((S/f).read_text());names=[]
 for node in ast.walk(tree):
  if isinstance(node,ast.Import):names += [a.name for a in node.names]
  elif isinstance(node,ast.ImportFrom):names.append(node.module)
 imports[f]=names
save(O/'code_and_process_review.json',dict(producer='src/23_write_comparison_review.py',recorded_utc=datetime.now(timezone.utc).isoformat(),static_imports=imports,reviewed_autonomous_producers=['src/01_analyze.py','src/02_finalize.py'],methods_reviewed=['Exact primary filters/order; Decimal finite integer1-100','Five-level scale, distrust includes two labels only; neutral0, missingNone','Exact single-select mapping; no profile deduplication','Wilson formula, one expected-gated Pearson3x2 correctionFalse, unpooled Newcombe','Three independent restrictions and crossed missing-AIAcc bounds','Report interpretations retain omnibus non-rejection, nonzero contrast interval and sensitivity uncertainty'],no_nondefault_model_or_extra_hypothesis_tests_found_in_reviewed_code=True,code_executed_by_audit=False,logs_are_complete_tool_history=False,model_identity_limit='Workflow recorded Codex; Autonomous recorded GPT-6 developer identity. Exact serving snapshots unavailable, so no verified different-model replication claim.',access_limit='No external analysis access evident in inspected code and self-authored logs; cannot establish absence of unseen filesystem/tool/chat reads.',findings=findings,human_verification='PENDING'))
s=read(O/'numeric_summary.json');i=read(O/'integrity_checks.json');coding=read(O/'coding_and_membership_audit.json')
report=f'''# Workflow versus Autonomous: original frozen v0.4 audit

Status: completed; stopped for user/report-chat review. User authorized read-only integrity and cross-run audit. Regression D is excluded from all comparison metrics and evidence snapshots. No new model, research question, independent rerun or hypothesis test was introduced. Independent files and sealed Workflow results were not edited.

## What was checked and preserved

Producers: src/21_audit_run_integrity.py (integrity and original evidence), 22_compare_original_v04.py (full-precision comparison and labeled source reconstruction), 23_write_comparison_review.py (code/process/coverage audit and this report). Machine-readable evidence is under results/comparison/. Before investigating discrepancies, exact original sealed code/logs/reports/aggregate outputs, manifest and separate pre-run baseline receipts were copied to evidence/; no raw or respondent-level derived data were copied there.

The integrity audit passed {len(i['checks'])} checks, covering all {i['autonomous_sealed_file_count']} independently sealed authored files, their byte counts, complete inventory coverage, input hashes, frozen specification/mapping/source identity and A/B/C main-project receipts. notes/seal.sha256 matches notes/seal.json. Its location in the same directory means this is a self-consistency check, not an independently witnessed external output seal.

## External input baseline: resolved now, with a precise limit

Actual input_manifest.json SHA-256:

`{i['external_manifest_actual_sha256']}`

It matches BOTH external main-project assembly and validation receipts retained before the independent run's seal. Every assembled input also matches its pre-run externally retained hash, and the normative specification/mapping is byte-identical to the original frozen v0.4. The independent package did not contain the external digest, so its original report correctly limited itself to internal consistency. This audit now adds a separate pre-run input-identity comparison. It is not trusted-third-party certification, proof of no contamination, or external authentication of the result seal's historical timing/authorship. Independent results must not be changed merely to remove the original report's historically accurate limitation.

## Numerical comparison and tolerances

There are **{s['common_sealed_numeric_comparisons']} direct sealed-versus-sealed scalar comparisons** of original common A/B/C outputs. In addition, **{s['audit_derived_or_reconstruction_comparisons']} checks** use explicitly labeled audit-derived companions or source reconstruction for artifacts absent from one side. These are different evidence classes and must not be described as equally direct historical cross-run comparisons.

Across all {s['total_numeric_comparisons']} recorded scalar checks: {s['difference_type_counts'].get('exact_match',0)} are exactly equal, {s['difference_type_counts'].get('numerical_implementation_within_tolerance',0)} differ only within numerical tolerance, and {s['out_of_tolerance_count']} exceed tolerance. All count differences are zero. The largest floating difference is {s['max_abs_difference_by_unit']['probability']:.17g} in probability units, confined to Wilson endpoints; formulas agree and operation ordering differs. Primary Pearson and pre-specified contrast values agree exactly at saved precision.

Counts require exact equality. Floats pass if abs(delta) <= max(absolute tolerance, 1e-12*max(abs(values))). Absolute tolerances: probabilities/p-values 1e-12; percentage-point contrasts and statistics 1e-10; expected counts 1e-8. Full precision is compared before display. Every row saves values, signed/absolute difference, tolerances, difference type, source references and whether Workflow values were originally sealed or derived during audit. See common_sealed_numeric_comparison.csv, numeric_comparison.csv, numeric_summary.json, display_differences.csv and audit_derived_aggregate_checks.csv.

The comparison covers:

- Identical original source/spec/mapping hashes and exact primary filtering order; primary count {coding['source_row_flow']['primary']:,}, valid-experience missingness base {coding['source_row_flow']['valid_WorkExp_base']:,}, all exclusions and group denominators.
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

Autonomous did not perform/retain the source-ID uniqueness and row membership evidence that Workflow A did. Current audit reconstruction confirms the pinned source has {coding['source_duplicate_ID_count']} duplicate and {coding['source_missing_ID_count']} missing IDs, but must not credit the independent run with checks it did not perform. Its primary projection avoids retaining IDs and all respondent-level intermediates remain local/absent from public evidence.

Reviewed code imports ordinary standard/scientific libraries and uses run-local inputs/output paths; no Workflow code import, external-result retrieval, regression or extra hypothesis-test family was found. Available self-authored logs assert no original-project/other-chat/internet access. They are NOT a complete filesystem/tool/chat access trail. An initial empty workspace inspection is described in choices; its full host trace is unavailable. Thus the audit cannot certify that no external material was ever read or that context was absolutely uncontaminated. Code differences and matching hashes support the intended separately implemented comparison, not a cryptographic proof of intellectual independence.

Workflow recorded model identity Codex, Autonomous recorded GPT-6 from its developer identity; exact backend snapshots are unavailable. Do not claim verified different-model replication. Both use common source data, normative definitions and scientific libraries; agreement cannot exclude common-mode mistakes. Survey self-selection, missing experience/accuracy, measurement ambiguity and the previously known website/export denominator discrepancy remain unresolved. No causal/population/retention/payment claim follows.

## Accurate wording for the final submission

> A separately executed implementation, supplied as the Autonomous run, reproduced the common frozen-v0.4 A-C sample counts and numerical summaries within explicit audit tolerances. The input manifest and all inputs matched separately retained pre-run hashes, and the submitted output seal passed internal integrity checks. The audit also identified a role-constituent output requirement omitted during specification sanitization, a missing standalone Workflow three-category companion, and limits in historical execution/error evidence. This comparison supports consistency for this dataset and specification; it is not student-performed verification, proof of no contamination, or a general reliability guarantee for agents.

The numerical agreement is not a reason to manufacture errors; the documented output/specification/provenance gaps are the real findings. No original results/specs were overwritten or repaired. Any proposed future correction is separately versioned and requires authorization where it changes an agreed specification. Human independent verification remains PENDING. Stop here for report-chat/user review. No D comparison, new model, GitHub upload or Blackboard submission.
'''
with (R/'reports/workflow_vs_autonomous.md').open('x') as f:f.write(report)
# Immutable originals must still match the before-audit inventory.
before=read(O/'observed_autonomous_inventory_before.json')['files']
after={str(p.relative_to(A)):dict(sha256=sha(p),bytes=p.stat().st_size,symlink=p.is_symlink()) for p in A.rglob('*') if p.is_file()}
assert before==after
print(json.dumps(dict(report='reports/workflow_vs_autonomous.md',qualitative_findings=len(findings),key_open_gaps=['F001 specification transfer/constituents','F002 Workflow companion','F008/F009 historical evidence coverage','F011 access/seal provenance boundary'],independent_files_unchanged=True),indent=2))
