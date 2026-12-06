"""Prepare exact candidate release inventory and missing-material status only.
No staging, ZIP, git operation, upload, respondent read or analysis execution.
"""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib
R=Path(__file__).resolve().parents[1];N=R/'notes';created=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
chosen={}
def add(rel,category,review='CANDIDATE_REQUIRES_FINAL_CONTENT_REVIEW'):
 p=R/rel
 assert p.is_file() and not p.is_symlink(),rel
 assert not rel.startswith(('data/derived/','data/local/','private/')) and rel!='data/raw/results.csv'
 assert not any(part in {'__pycache__','.git','node_modules'} for part in p.relative_to(R).parts)
 chosen[rel]=(category,review)
root=['README.md','AGENTS.md','plan.md','mistakes.md','.gitignore','requirements-intake.txt','requirements-workflow.txt','requirements-adjustment.txt','config/role_mapping.csv','data/README.md','data/source_manifest.json']
for f in root:add(f,'project_control_and_data_provenance','NEEDS_STATUS_CONSOLIDATION' if f in {'README.md','AGENTS.md','data/README.md'} else 'CANDIDATE_REQUIRES_FINAL_CONTENT_REVIEW')
for name in ['schema.csv','survey.pdf','question_bank_source.zip','results.csv.lfs-pointer.txt','schema.csv.lfs-pointer.txt','survey.pdf.lfs-pointer.txt','official_repository_README.md','official_code_LICENSE.md','data_ODbL_1.0.html','contents_DbCL_1.0.html','methodology.html']:add('data/raw/'+name,'official_nonrespondent_document_or_integrity_pointer')
for p in (R/'src').rglob('*'):
 if p.is_file() and p.suffix in {'.py','.mjs'}:add(str(p.relative_to(R)),'numbered_project_or_operator_code','AUXILIARY_OPERATOR_CODE_DO_NOT_RERUN_HISTORICAL_STEPS' if p.name.startswith(('04_','09_','19_','20_')) else 'CANDIDATE_REQUIRES_REPRODUCTION_REVIEW')
for folder in ['autonomous_spec/v0.4','notes/approvals/v0.4','notes/workflow']:
 for p in (R/folder).rglob('*'):
  if p.is_file() and p.suffix in {'.json','.jsonl','.md','.txt','.csv'}:add(str(p.relative_to(R)),'frozen_spec_approval_execution_evidence','CANDIDATE_REQUIRES_NOTE_PRIVACY_REVIEW')
# Results are explicitly enumerated now into the emitted CSV; no raw/local data roots.
for folder in ['results/intake','results/workflow','results/comparison','results/post_audit_supplement']:
 for p in (R/folder).rglob('*'):
  if p.is_file() and p.suffix in {'.json','.csv','.md','.txt','.png','.py'}:
   assert '/local/' not in str(p.relative_to(R))
   add(str(p.relative_to(R)),'aggregate_results_or_sealed_evidence_snapshot','CANDIDATE_REQUIRES_AGGREGATE_NOTE_PRIVACY_REVIEW')
for p in (R/'reports').iterdir():
 if p.is_file() and p.suffix=='.md':add(str(p.relative_to(R)),'report','DRAFT_REQUIRES_FACTUAL_REVIEW' if p.name=='error_analysis.md' else 'CANDIDATE_REQUIRES_FINAL_REPORT_REVIEW')
notes=['notes/decisions.md','notes/prompts.md','notes/run_log.json','notes/handoff.md','notes/environment.json','notes/plan_confirmation.md','notes/plan_addendum_D.md','notes/comparison_approval.json','notes/post_audit_supplement_approval.json','notes/terminology.md','notes/human_verification/excel_intake_checks.md','notes/human_verification/expected_intake_claims.md','notes/templates/autonomous_AGENTS.md','notes/autonomous_input_allowlist.md']
for f in notes:
 if (R/f).exists():add(f,'selected_process_or_verification_instruction','AI_REFERENCE_NOT_HUMAN_EVIDENCE' if f.endswith('expected_intake_claims.md') else 'CANDIDATE_REQUIRES_NOTE_PRIVACY_REVIEW')
for name in ['task_template.md','new_chat_start_instructions.md','input_package_checklist.md','assembly_approval_run01.json','assembly_receipt_run01.json','validation_receipt_run01.json','assembly_checklist_run01.md','launch_message_run01.txt']:
 add('notes/autonomous_preparation/'+name,'original_independent_input_preparation_evidence','CANDIDATE_REQUIRES_NOTE_PRIVACY_REVIEW')
add('outputs/verification-preparation/intake_verification_blank.xlsx','blank_student_evidence_template','BLANK_NOT_COMPLETED_HUMAN_VERIFICATION')
rows=[dict(local_path=f,proposed_repository_path=f,category=chosen[f][0],status=chosen[f][1],bytes=(R/f).stat().st_size,sha256=sha(R/f),inventory_created_utc=created) for f in sorted(chosen)]
with (N/'final_repository_file_inventory.csv').open('x',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
missing=[
 dict(item='Student Excel intake checks',target='results/verification/human/',status='PENDING_NO_EVIDENCE_PRESENT',owner='Student',required_action='Perform the three source-based checks; preserve actual steps/formulas/date and aggregate evidence; never submit respondent workbook'),
 dict(item='Student independent headline recomputation',target='results/verification/human/',status='PENDING_NO_EVIDENCE_PRESENT',owner='Student',required_action='Independently recompute from original source, preserve actual calculation evidence; AI comparison is not a substitute'),
 dict(item='One-page personal reflection',target='reports/reflection.md or reports/reflection.pdf',status='MISSING',owner='Student with report-chat editorial support',required_action='Student supplies and confirms own experience/judgments; agent must not invent them; verify one-page final rendering'),
 dict(item='Consolidated final analysis',target='reports/analysis.md',status='MISSING_CONSOLIDATION',owner='Report chat and student',required_action='Use preserved B/C as main evidence, D clearly supplementary/outside original comparison, and disclose audit gaps/post-audit additions'),
 dict(item='Final error-analysis review',target='reports/error_analysis.md',status='DRAFT_PRESENT_NOT_FINAL',owner='Report chat and student',required_action='Review factual draft and sources; preserve genuine errors, successful checks and evidence limits'),
 dict(item='Final README and navigation',target='README.md',status='PRESENT_NEEDS_CONSOLIDATION',owner='Execution/report chats after review',required_action='Replace top-level stale historical status with final navigation, exact reproduction instructions and pending/complete evidence distinctions'),
 dict(item='Current versus historical rule/dictionary wording',target='AGENTS.md and data/README.md',status='PRESENT_NEEDS_STATUS_REVIEW',owner='Execution chat after review',required_action='Consolidate mutable status wording while preserving actual event history and all frozen plans/specifications'),
 dict(item='Portable clean reproduction instructions/check',target='README.md or notes/reproduction.md',status='NOT_YET_VALIDATED',owner='Execution chat with user authorization for any new execution',required_action='Do not rerun now; later review fresh-download/manifests, refusal-to-overwrite gates, paths and auxiliary scripts; do not promise one-command reproduction before validation'),
 dict(item='Central data attribution/license note',target='DATA_LICENSE.md',status='MISSING_STANDALONE_NOTE',owner='Execution/report chats',required_action='Consolidate existing source notices and distinctions, retaining official license records; no new licensing claim'),
 dict(item='Original project-code license decision',target='LICENSE if a license is selected',status='USER_DECISION_PENDING',owner='Student',required_action='Do not assume the publisher Apache license automatically licenses original student code'),
 dict(item='Final content/privacy/size/number-provenance review',target='Explicit release tree and manifest',status='PENDING_NOT_A_RELEASE_APPROVAL',owner='Execution/report chats and student',required_action='Review exact candidates, notes/prompts, aggregate evidence, secrets, large files and every reported number; exclude all respondent data'),
 dict(item='Standalone release tree and same-version ZIP',target='deliverables/ or separate clean staging directory',status='NOT_CREATED_NOT_AUTHORIZED_BY_THIS_LIST',owner='Execution chat after user review',required_action='Use exact approved file set/hashes; never zip parent B, local input package, response data or previous archives'),
 dict(item='GitHub repository/link and Blackboard hand-in',target='GitHub and Blackboard',status='NOT_CREATED_OR_SUBMITTED_AUTHORIZATION_REQUIRED',owner='Student; execution only after explicit authorization',required_action='Review visibility and final deliverables first; submit repository link plus same-version ZIP manually or under later specific authorization'),
 dict(item='Durable local preservation of original independent workspace',target='LOCAL_ONLY archive, not repository/ZIP',status='ORIGINAL_TEMP_DIRECTORY_PRESERVED_ARCHIVAL_NOT_YET_DONE',owner='Student/execution after approval',required_action='Keep original run intact; preserve local input identities/results through archival without uploading respondent data')]
with (N/'missing_materials.csv').open('x',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(missing[0]));w.writeheader();w.writerows(missing)
summary=dict(producer='src/25_prepare_release_inventory.py',created_utc=created,candidate_existing_file_count=len(rows),candidate_existing_bytes=sum(r['bytes'] for r in rows),missing_or_pending_items=len(missing),inventory_is_release_authorization=False,files_staged_or_uploaded=False,ZIP_created=False,human_verification='PENDING',personal_reflection_authored=False,scope='Inventory/documentation only, no analysis/model/rerun',exclusions=['data/raw/results.csv and every respondent-derived/local/compressed file','Entire /private/tmp independent input workspace','Private human workbooks/row-level screenshots/IDs/open text','Secrets, credentials, environments, caches, .git, previous archives','Parent B and all HoloTree/Bike Sharing/other projects','Unselected historical drafts/previews/duplicate authoring intermediates'])
with (N/'release_inventory_summary.json').open('x') as f:json.dump(summary,f,indent=2)
text='''# Final repository file plan and missing-material list

Prepared after the audit on 6 December 2026. **This is an exact candidate inventory and readiness review, not a built/staged/published repository or ZIP.** No new analysis, model, rerun or human verification is performed. First Autonomous and all original seals remain unchanged.

## Exact existing-file inventory

notes/final_repository_file_inventory.csv enumerates each currently proposed local file and repository-relative destination, category, review status, bytes, SHA-256 and inventory time. It is an explicit current file list, not permission to recursively copy directories. Paths are limited to individual-ai-project/. The snapshot entries preserve sealed Autonomous code/log/aggregate evidence at results/comparison/evidence/autonomous/; the local input workspace is NOT a submission artifact. No original response or respondent-level derived data is on the candidate list. Metadata inventories contain hashes of files, never embedded respondent rows.

The index/draft documents themselves can be included as reviewed administrative evidence if selected, but no manifest self-hash is implied. Their later edits require refreshed release hashes. The candidate inventory is a planning snapshot; final release hashes must be rebuilt from the exact reviewed release tree, not reused after file edits.

## Proposed logical contents

| Repository area | Contents and readiness |
| --- | --- |
| README.md / AGENTS.md / plan.md | Final navigation/rules and frozen approved plan. Mutable status wording still needs consolidation; do not edit the frozen normative plan. |
| config/ and data/ documentation | Exact role mapping, dictionary, source hashes and named official nonrespondent questionnaire/schema/license material. Raw response CSV excluded. |
| src/ | Numbered Workflow, audit and supplement producers; source-only downloader. Historical migration/operator/template scripts must be clearly marked optional, not part of a blind rerun. |
| results/workflow/ | Original A/B/C and clearly supplementary D aggregates, hashes and figures; D remains outside original independent comparison. No respondent derivatives. |
| results/comparison/ | Integrity/difference evidence, separate pre-run external baseline receipts, original Autonomous sealed code/log/aggregate snapshots and audit-derived checks. Exact original snapshots must retain their bytes. |
| results/post_audit_supplement/ | Newly dated original-role-option counts and three-category companion, explicitly not original run outputs. |
| reports/ | Preserved stage reports, cross-run audit, supplement and draft separate error analysis. Consolidated analysis and student-confirmed reflection still missing. |
| selected notes/ | Actual approvals, prompts/choices/run records, verification instructions, frozen approval history and operator receipts; content/privacy review required. |
| results/verification/ | Student-produced aggregate/formula evidence only after actual checks; currently pending. Blank template and AI expected answers are NOT completed evidence. |
| DATA_LICENSE.md / optional LICENSE | Central data note pending; original-code license is a user decision, not inferred from publisher software license. |

## Missing and pending materials

See notes/missing_materials.csv for owner/action/status. Do not fill student findings or personal reflection on the student's behalf. Original historical error snapshots that were never retained cannot be recreated as contemporaneous evidence; this is a disclosed limit, not a task to fabricate or a reason to rerun.

No numerical discrepancy requires a rerun or replacement of sealed analytical outputs. Remaining work concerns truthful documentation, student evidence, factual review, reproducibility/release preparation and explicit publication authorization.

## Release boundaries and large files

All original and derived respondent-level data stay LOCAL, including compressed/de-identified subsets, raw/derived Excel workbooks and the complete local Autonomous input workspace. Never upload via Git LFS, release attachments or submission ZIP. A smaller/compressed file does not override this rule. Only the individually listed official nonrespondent documents/pointers are candidates under data/raw/. Downloaders enable local acquisition from pinned official sources; source notices and hashes remain.

Do not initialize, stage, upload or zip parent B. Do not package HoloTree/Bike Sharing, secrets, caches, .git/history, temporary independent input packages or previous ZIPs. Gitignore is only a safeguard; it is not content approval. Do not move/sanitize original sealed evidence in place. If a submission-safe derivative is needed, save a separately labeled version and preserve its original seal/provenance.

## Next authorized handover

Return this inventory, missing list, post-audit tables and error-analysis draft for review. Do not run any analysis/reproduction, assemble a release ZIP, synchronize GitHub or submit Blackboard under this task. Human verification stays pending and no personal reflection is supplied here. The student must eventually submit a repository link and same-version ZIP according to the course instructions and Blackboard deadline.
'''
with (N/'final_repository_plan.md').open('x') as f:f.write(text)
print(json.dumps(summary,indent=2))
