"""Post-audit aggregate supplementation only; no rerun, model or raw-row access.
Never modify any original sealed artifact. Re-publish role constituents and
regroup the saved five-level table into a clearly dated three-level companion.
"""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import csv,json,hashlib
R=Path(__file__).resolve().parents[1];O=R/'results/post_audit_supplement/20261206_v1'
P='src/24_post_audit_tables.py'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def csvread(p):return list(csv.DictReader(p.open()))
def save(p,d):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(d,f,indent=2,allow_nan=False)
def table(p,rr):
 with p.open('x',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
assert not O.exists(),'Refuse to overwrite post-audit supplement'
created=datetime.now(timezone.utc).isoformat()
save(R/'notes/post_audit_supplement_approval.json',dict(recorded_utc=created,actual_user_instruction_english_translation='Preserve first Autonomous and both sealed sides; do not rerun. In the main project add dated/source/script-labeled original-role-option counts and trust/neutral/distrust companion, not claiming original run outputs. Draft separate error analysis of spec-transfer/output gaps, task-conflict defense differences and process-evidence limits. Retain numerical agreement/coverage omissions/limited process evidence conclusion. Prepare final repository inventory and missing-material list; no new analysis/model/upload/submission. Human verification stays pending; do not fill student outcomes or personal reflection.',note='Faithful translation, not quotation; timestamp is recording time.',rerun_authorized=False,human_verification='PENDING'))
# Verify sources against the existing sealed receipts before reading aggregates.
for name in ['results/workflow/B/review_receipt.json','results/workflow/C/review_receipt.json','results/comparison/comparison_receipt.json']:
 d=read(R/name)
 for f,h in d['file_sha256'].items():assert sha(R/f)==h,f
rolefile='results/workflow/C/role_constituent_counts.csv';fivefile='results/workflow/B/five_level_distribution.csv'
role=csvread(R/rolefile);five=csvread(R/fivefile)
roles=[]
for r in role:
 roles.append(dict(DevType_exact_source_label=r['DevType_exact_source_label'],role_group=r['role_group'],primary_count=int(r['primary_count']),supplement_created_utc=created,source_file=rolefile,source_producer='src/workflow/14_roles_sensitivities.py',supplement_producer=P,status='POST_AUDIT_SUPPLEMENT_NOT_ORIGINAL_AUTONOMOUS_OUTPUT'))
assert sum(r['primary_count'] for r in roles)==sum(int(r['denominator']) for r in csvread(R/'results/workflow/C/role_descriptions.csv'))
assert {r['DevType_exact_source_label'] for r in roles}=={r['DevType_exact_source_label'] for r in csvread(R/'config/role_mapping.csv')}
labels={'Trust':{'Highly trust','Somewhat trust'},'Neutral':{'Neither trust nor distrust'},'Distrust':{'Somewhat distrust','Highly distrust'}}
groups=['Overall primary sample','<5 (recorded 1-4)','5 to <10','10+'];three=[]
for group in groups:
 rr=[r for r in five if r['group']==group];denoms={int(r['denominator']) for r in rr};assert len(rr)==5 and len(denoms)==1
 den=denoms.pop()
 for category,levels in labels.items():
  n=sum(int(r['count']) for r in rr if r['AIAcc'] in levels)
  three.append(dict(group=group,category=category,numerator=n,denominator=den,proportion=n/den,percent=100*n/den,supplement_created_utc=created,source_file=fivefile,source_producer='src/workflow/12_main_estimates.py',supplement_producer=P,status='POST_AUDIT_SUPPLEMENT_NOT_ORIGINAL_WORKFLOW_B_OUTPUT'))
 assert sum(r['numerator'] for r in three if r['group']==group)==den
# Compare with ALREADY saved audit-derived checks, not a new independent run.
previous=csvread(R/'results/comparison/audit_derived_aggregate_checks.csv')
for r in three:
 g='Overall' if r['group']=='Overall primary sample' else r['group']
 a=next(x for x in previous if x['analysis']=='primary_three_category' and x['band']==g and x['category']==r['category'])
 assert (r['numerator'],r['denominator'])==(int(a['count']),int(a['denominator']))
O.mkdir(parents=True)
table(O/'role_original_option_counts.csv',roles);table(O/'trust_neutral_distrust.csv',three)
table(O/'operations.csv',[dict(operation='Republish original-role option counts with post-audit metadata',unit='aggregate table rows',before=len(role),after=len(roles),respondent_sample_changed=False,reason='All original mapped options retained; original Workflow table already existed; no Autonomous output reconstructed as historical'),dict(operation='Regroup five valid accuracy labels into three categories',unit='aggregate table rows',before=len(five),after=len(three),respondent_sample_changed=False,reason='All category counts preserved; no respondent exclusion, no trust/neutral conflation')])
provenance=dict(created_utc=created,producer=P,producer_sha256=sha(Path(__file__)),scope='Post-audit aggregate supplementation, no rerun or new statistical analysis',original_run_output_claim=False,sources={f:sha(R/f) for f in [rolefile,fivefile,'config/role_mapping.csv','results/comparison/audit_derived_aggregate_checks.csv']},original_Autonomous_preserved=True,original_Workflow_preserved=True,sample_changed=False,raw_respondent_data_read=False,role_supplement_note='Role constituent counts were present in Workflow C; this dated post-audit re-publication addresses the missing standalone independent deliverable without retrofitting its run.',three_category_note='Derived only from saved Workflow five-level aggregate counts; checked against prior audit-derived companion. Not original Workflow B output.',human_verification='PENDING',personal_reflection_authored=False)
save(O/'provenance.json',provenance)
report=f'''# Post-audit aggregate supplement v1

Created UTC: {created}. Producer: {P}. Status: POST-AUDIT SUPPLEMENT, not an original run output. Original Workflow and the first Autonomous run remain sealed/unchanged; no rerun, new sample, model or statistical test. All respondent-level data remain local; this script reads saved aggregates only.

## Original single-select role option counts

Source: {rolefile}, originally generated by src/workflow/14_roles_sensitivities.py. Counts already existed in Workflow C. This newly dated, metadata-labeled table is not presented as an Autonomous output. Every exact original option in the approved mapping is retained, including zero-count options. No free-text response is included; the Other option is the publisher's bounded label.

| Exact original DevType option | Approved mapped group | Primary count |
| --- | --- | ---: |
'''
for r in roles:report+=f"| {r['DevType_exact_source_label']} | {r['role_group']} | {r['primary_count']} |\n"
report+='\n## Trust / neutral / distrust companion\n\nSource: '+fivefile+', originally generated by src/workflow/12_main_estimates.py. Trust combines Highly trust and Somewhat trust; Neutral retains Neither trust nor distrust; Distrust combines Somewhat distrust and Highly distrust. Every denominator includes all five valid substantive answers in the fixed primary sample. Overall and group rows are different summaries of the same sample and must not be added together. This three-category table was generated AFTER audit, not by the original Workflow B.\n\n| Group | Category | Numerator | Denominator | Percent |\n| --- | --- | ---: | ---: | ---: |\n'
for r in three:report+=f"| {r['group']} | {r['category']} | {r['numerator']} | {r['denominator']} | {r['percent']:.6f}% |\n"
report+='\nExact values/row metadata: results/post_audit_supplement/20261206_v1/role_original_option_counts.csv and trust_neutral_distrust.csv. Hash/source/time metadata: provenance.json; aggregate regrouping log: operations.csv. These additions close availability gaps for final documentation without erasing the original specification-transfer/output omissions. Numerical results agree; coverage omissions occurred; process evidence is limited. Human verification remains PENDING; no personal reflection supplied by the agent.\n'
with (R/'reports/post_audit_supplement.md').open('x') as f:f.write(report)
save(O/'receipt.json',dict(recorded_utc=datetime.now(timezone.utc).isoformat(),producer=P,file_sha256={str(q.relative_to(R)):sha(q) for q in list(O.iterdir())+[R/'reports/post_audit_supplement.md',Path(__file__),R/'notes/post_audit_supplement_approval.json'] if q.is_file()},human_verification='PENDING',original_outputs_modified=False))
print(json.dumps(dict(output=str(O.relative_to(R)),role_option_rows=len(roles),three_category_rows=len(three),no_rerun=True,raw_data_read=False),indent=2))
