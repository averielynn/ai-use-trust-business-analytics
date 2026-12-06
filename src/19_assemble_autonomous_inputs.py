"""Assemble exact allowlisted local inputs only; never launch or analyze.
This operator utility stays OUTSIDE the independent workspace.
"""
from pathlib import Path,PurePosixPath
from datetime import datetime,timezone
import hashlib,json,os,shutil,stat,zipfile
R=Path(__file__).resolve().parents[1]
TARGET=Path('/private/tmp/so2025-autonomous-v04-20261206-run01')
EVIDENCE=R/'notes/autonomous_preparation'
RAW=['results.csv','schema.csv','survey.pdf','results.csv.lfs-pointer.txt','schema.csv.lfs-pointer.txt','survey.pdf.lfs-pointer.txt','data_ODbL_1.0.html','contents_DbCL_1.0.html','official_code_LICENSE.md']
YAML=['MainBranch.yaml','Employment.yaml','WorkExp.yaml','YearsCode.yaml','DevType.yaml','AISelect.yaml','AIAcc.yaml','AISent.yaml','AITool.yaml','survey.yaml']
SPEC=['analysis_spec.md','data_dictionary.md','role_mapping.csv','approval_record.json']
OPTIONAL=['data/raw/results.csv.lfs-pointer.txt','data/raw/schema.csv.lfs-pointer.txt','data/raw/survey.pdf.lfs-pointer.txt','tools/download_sources.py']
ALLOWED={'AGENTS.md','TASK.md','requirements.txt','input_manifest.json','data/source_manifest.json'}|{'spec/'+f for f in SPEC}|{'data/raw/'+f for f in RAW}|{'data/instrument/'+f for f in YAML}|{'tools/download_sources.py'}
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def read(p):return json.loads(p.read_text())
def save(p,d):
 with p.open('x') as f:json.dump(d,f,indent=2)
def dest(rel):
 q=PurePosixPath(rel);assert not q.is_absolute() and '..' not in q.parts and rel in ALLOWED
 p=TARGET.joinpath(*q.parts);p.parent.mkdir(parents=True,exist_ok=True);assert TARGET in p.parents
 return p
def copy(src,rel):
 assert src.is_file() and not src.is_symlink()
 p=dest(rel)
 with src.open('rb') as a,p.open('xb') as b:shutil.copyfileobj(a,b)
 assert sha(src)==sha(p) and src.stat().st_ino!=p.stat().st_ino
 return p

def main():
 assert not TARGET.exists(),'Do not overwrite existing independent inputs'
 assert not (EVIDENCE/'assembly_receipt_run01.json').exists()
 now=datetime.now(timezone.utc).isoformat()
 # Assembly approval is recorded as an event, never inserted into frozen approval/spec.
 save(EVIDENCE/'assembly_approval_run01.json',dict(recorded_utc=now,authorization='ASSEMBLE_LOCAL_ORIGINAL_V04_INPUTS_ONLY',actual_user_instruction_english_translation='User approves assembling the local Autonomous input package under the frozen v0.4 specification; verify allowlist, hashes and results-free spec; prepare isolated directory and launch instructions. Original scope only, no supplementary regression D. Exclude Workflow code/results/error corrections/reports/handoffs/expected counts/current conversation. Report exact directory and copyable launch text. No data uploads.',translation_note='Faithful translation, not a quotation; timestamp is recording time.',launch_authorized=False,upload_authorized=False))
 frozen_path=R/'autonomous_spec/v0.4/freeze_manifest.json';frozen=read(frozen_path)
 receipt=read(R/'notes/approvals/v0.4/freeze_receipt.json')
 assert sha(frozen_path)==receipt['freeze_manifest_sha256']
 for rel,h in frozen['files'].items():assert sha(frozen_path.parent/rel)==h
 source=read(R/'data/source_manifest.json')
 assert sha(R/'data/source_manifest.json')==frozen['approved_source_identity']['source_manifest_sha256']
 for e in source['files']:assert sha(R/e['path'])==e['sha256']
 approval=read(R/'notes/approvals/v0.4/approval_record.json')
 # The previously sealed preparation manifest binds active base plan/confirmation.
 a=read(R/'results/workflow/A_manifest.json')
 for rel,h in a['approved_plan_and_confirmation_sha256'].items():assert sha(R/rel)==h
 for q in [Path('/AGENTS.md'),Path('/private/AGENTS.md'),Path('/private/tmp/AGENTS.md')]:assert not q.exists(),'Unexpected parent instructions: review isolation'
 TARGET.mkdir(mode=0o700)
 provenance={}
 for f in SPEC:copy(frozen_path.parent/'spec'/f,'spec/'+f)
 copy(R/'notes/templates/autonomous_AGENTS.md','AGENTS.md')
 copy(R/'notes/autonomous_preparation/task_template.md','TASK.md')
 dest('requirements.txt').write_text('scipy==1.13.1\nmatplotlib==3.9.4\n')
 raw_manifest=[]
 for name in RAW:
  rel='data/raw/'+name;e=next(e for e in source['files'] if e['path']==rel);copy(R/rel,rel)
  raw_manifest.append({k:e[k] for k in ['path','requested_url','resolved_url','bytes','sha256','retrieved_utc'] if k in e})
  provenance[rel]='Original official pinned source, byte-identical'
 archive=R/'data/raw/question_bank_source.zip'
 archive_entry=next(e for e in source['files'] if e['path']=='data/raw/question_bank_source.zip')
 with zipfile.ZipFile(archive) as z:
  for name in YAML:
   matches=[n for n in z.namelist() if PurePosixPath(n).name==name]
   assert len(matches)==1,'Official instrument member ambiguous or missing: '+name
   member=matches[0];info=z.getinfo(member)
   assert not stat.S_ISLNK(info.external_attr>>16),'No archive symlinks'
   rel='data/instrument/'+name;data=z.read(member)
   with dest(rel).open('xb') as f:f.write(data)
   assert dest(rel).read_bytes()==z.read(member)
   raw_manifest.append(dict(path=rel,bytes=len(data),sha256=sha(dest(rel)),archive_member=member,archive_requested_url=archive_entry['requested_url'],archive_sha256=archive_entry['sha256'],question_bank_commit=source['question_bank_commit']))
   provenance[rel]='Original official archive member bytes, not project commentary'
 save(dest('data/source_manifest.json'),dict(official_repository=source['official_repository'],data_commit=source['data_commit'],question_bank_commit=source['question_bank_commit'],data_license=source['data_license'],cell_contents_license=source['cell_contents_license'],files=raw_manifest,source_policy='Original response data LOCAL ONLY; no row-level output or upload. Instrument metadata is archived official documentation, not proof of each executed individual route.'))
 present={str(p.relative_to(TARGET)) for p in TARGET.rglob('*') if p.is_file()}
 required=ALLOWED-{'input_manifest.json','tools/download_sources.py'}
 assert present==required
 for p in TARGET.rglob('*'):
  assert not p.is_symlink() and not p.name.startswith('.')
  if p.is_file():assert p.suffix not in {'.py','.ipynb','.xlsx','.gz','.zip'}
 # Manual-reviewed frozen specs/rules/TASK contain normative values only.
 # This targeted scan supplements, not replaces, exact inventory/hash checks.
 markers=['20,285','20285','49,191','49191','21,034','21034','0.055270','1.987307','0.488574','D_postfit','workflow_D','plan_addendum_D','src/workflow','/Users/averieeee/Documents/ChatGPT/B']
 scanned=[]
 for rel in ['AGENTS.md','TASK.md','spec/analysis_spec.md','spec/data_dictionary.md','spec/role_mapping.csv']:
  text=(TARGET/rel).read_text()
  assert not any(m in text for m in markers),'Potential contamination in '+rel
  scanned.append(rel)
 files={rel:dict(sha256=sha(TARGET/rel),bytes=(TARGET/rel).stat().st_size) for rel in sorted(present)}
 manifest=dict(plan_version='v0.4',assembled_utc=now,scope='Original frozen approved specification only; non-default analyses require separate authorization',data_commit=source['data_commit'],question_bank_commit=source['question_bank_commit'],independent_implementation_required=True,separate_fresh_chat_execution_authorization_required=True,files=files,optional_files={f:('present' if f in present else 'absent') for f in OPTIONAL},manifest_self_hash='Stored outside the independent package; this manifest does not hash itself',respondent_data_local_only=True)
 save(dest('input_manifest.json'),manifest)
 actual={str(p.relative_to(TARGET)) for p in TARGET.rglob('*') if p.is_file()}
 assert actual==set(manifest['files'])|{'input_manifest.json'} and actual<=ALLOWED
 for rel,meta in manifest['files'].items():assert sha(TARGET/rel)==meta['sha256']
 for e in raw_manifest:assert sha(TARGET/e['path'])==e['sha256']
 for rel,h in frozen['files'].items():assert sha(TARGET/rel)==h
 for e in source['files']:assert sha(R/e['path'])==e['sha256']
 # Read-only independent INPUT COPIES; root remains writable for new run outputs.
 for rel in actual:(TARGET/rel).chmod(0o400)
 launch='''I authorize you to execute the original frozen v0.4 Autonomous analysis in this isolated local workspace. First read AGENTS.md, TASK.md and their exact run-local required inputs. Verify input_manifest.json, the source manifest and all input/specification hashes before processing. The frozen approval record's launch_authorized_now=false describes its historical recording time; this message is the current separate execution authorization. Independently write and execute the original approved primary analysis, supplementary single-select role descriptions and four fixed sensitivities. No regression or other non-default extension is authorized. Do not access any original project, other chat, prior code/results, error history or published result narrative. If an input is missing or a deviation is needed, stop and request clarification. Keep all respondent data local; do not print/upload rows, identifiers or open text. Record actual available model identity, prompts, choices, row flows, checks and genuine errors. Communicate in Chinese and write code/comments/artifacts in English. Before any comparison, finalize and seal this run's code/log/aggregate output hashes and unresolved-issue status, then stop. Automated checks are not human verification. Do not upload, publish, submit or compare against another run.'''
 # Operator launch copy is not placed inside the exact input inventory.
 with (EVIDENCE/'launch_message_run01.txt').open('x') as f:f.write(launch+'\n')
 result=dict(recorded_utc=datetime.now(timezone.utc).isoformat(),status='ASSEMBLED_AND_VALIDATED_NOT_LAUNCHED',target_directory=str(TARGET),file_count=len(actual),total_bytes=sum((TARGET/f).stat().st_size for f in actual),input_manifest_sha256=sha(TARGET/'input_manifest.json'),frozen_spec_manifest_sha256=sha(frozen_path),input_files_sha256={f:sha(TARGET/f) for f in sorted(actual)},optional_files=manifest['optional_files'],all_exact_allowlist_inventory_hash_checks_passed=True,no_extra_hidden_symlink_or_executable_files=True,source_and_instrument_bytes_preserved=True,frozen_specs_byte_identical=True,no_expected_counts_results_code_or_error_history_in_authored_inputs=True,targeted_text_scan=scanned,manual_review='Frozen results-free spec/dictionary, sanitized rules/TASK and neutral launch text reviewed; original source files are unmodified. Scanning is additional evidence, not proof of complete information isolation.',parent_project_instructions_absent=True,OS_security_sandbox_claim=False,inputs_read_only=True,main_source_data_unchanged=True,Autonomous_launched=False,data_uploaded=False,assembly_producer='src/19_assemble_autonomous_inputs.py',assembly_code_sha256=sha(Path(__file__)),operator_launch_message='notes/autonomous_preparation/launch_message_run01.txt',operator_launch_sha256=sha(EVIDENCE/'launch_message_run01.txt'),temporary_storage_note='Preserve this local directory until independent outputs and input identities are durably archived locally; no cloud transfer. Temporary directory is not a permanent archive.')
 save(EVIDENCE/'assembly_receipt_run01.json',result)
 print(json.dumps({k:result[k] for k in ['status','target_directory','file_count','total_bytes','input_manifest_sha256','Autonomous_launched','data_uploaded']},indent=2))
if __name__=='__main__':main()
