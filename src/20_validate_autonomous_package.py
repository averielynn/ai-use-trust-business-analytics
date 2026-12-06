"""Read-only package inventory/hash verification; no analysis, no launch."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,stat
R=Path(__file__).resolve().parents[1]
E=R/'notes/autonomous_preparation'
a=json.loads((E/'assembly_receipt_run01.json').read_text());T=Path(a['target_directory'])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
contract=(R/'notes/autonomous_input_allowlist.md').read_text()
allowed=set()
for line in contract.splitlines():
 if line.startswith('| ') and line.endswith(' |'):
  candidate=line.split('|')[1].strip()
  if candidate not in ['Exact relative path','---']:allowed.add(candidate)
actual={str(q.relative_to(T)) for q in T.rglob('*') if q.is_file()}
assert actual<=allowed,'Unexpected path outside contractual whitelist'
manifest=json.loads((T/'input_manifest.json').read_text())
assert actual==set(manifest['files'])|{'input_manifest.json'}
assert sha(T/'input_manifest.json')==a['input_manifest_sha256']
for rel,meta in manifest['files'].items():
 assert sha(T/rel)==meta['sha256'] and (T/rel).stat().st_size==meta['bytes']
for rel,h in a['input_files_sha256'].items():assert sha(T/rel)==h
for p in T.rglob('*'):
 assert not p.is_symlink() and not p.name.startswith('.')
 if p.is_file():assert not (stat.S_IMODE(p.stat().st_mode)&0o222)
assert {q.name for q in T.iterdir() if q.is_dir()}=={'data','spec'}
assert not any((T/name).exists() for name in ['src','results','reports','notes','outputs','.git','plan.md','mistakes.md'])
frozen=json.loads((R/'autonomous_spec/v0.4/freeze_manifest.json').read_text())
for rel,h in frozen['files'].items():assert sha(T/rel)==h
source=json.loads((T/'data/source_manifest.json').read_text())
for entry in source['files']:assert sha(T/entry['path'])==entry['sha256']
assert all('/Users/' not in q and '..' not in Path(q).parts for q in actual)
report=dict(recorded_utc=datetime.now(timezone.utc).isoformat(),status='PASSED',producer='src/20_validate_autonomous_package.py',code_sha256=sha(Path(__file__)),target_directory=str(T),input_manifest_sha256=sha(T/'input_manifest.json'),contractual_whitelist_verified=True,exact_inventory_and_all_hashes_verified=True,frozen_spec_and_original_source_verified=True,read_only_inputs_no_symlinks_hidden_caches_or_extra_directories=True,no_analysis_execution_or_data_upload=True,Autonomous_started=False,scope='Original v0.4 only; no supplementary regression',model_identifier='Codex',backend_model_version='Unavailable; not invented',human_verification='PENDING',note='Operator-side inspection only, not an independent analysis run or proof of OS isolation.')
with (E/'validation_receipt_run01.json').open('x') as f:json.dump(report,f,indent=2)
print(json.dumps(report,indent=2))
