"""Compare sealed original-v0.4 A/B/C aggregates with explicit tolerances.
Do not execute prior implementations or modify sealed files. D is excluded.
"""
from pathlib import Path
from collections import Counter
from decimal import Decimal,InvalidOperation
from datetime import datetime,timezone
import csv,gzip,json,math,hashlib
R=Path(__file__).resolve().parents[1];O=R/'results/comparison';A=Path('/private/tmp/so2025-autonomous-v04-20261206-run01')
WA=R/'results/workflow';WB=WA/'B';WC=WA/'C'
def read(p):return json.loads(p.read_text())
def csvread(p):return list(csv.DictReader(p.open()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):
 with p.open('x') as f:json.dump(d,f,indent=2,allow_nan=False)
def table(p,rr):
 with p.open('x',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
assert read(O/'integrity_checks.json')['status']=='PASSED'
assert not (O/'numeric_comparison.csv').exists(),'Do not overwrite comparison evidence'
S=O/'evidence/autonomous';flows=read(S/'results/row_flow.json')['flows'];primary=read(S/'results/primary.json')
BANDS=['<5 (recorded 1-4)','5 to <10','10+'];LEVELS=['Highly trust','Somewhat trust','Neither trust nor distrust','Somewhat distrust','Highly distrust']
checks=[]
def cmp(section,key,w,a,unit,wref,aref,origin='workflow_sealed'):
 if unit=='count':
  w,a=int(w),int(a);ab=rel=0.;ok=w==a;delta=a-w
 else:
  w,a=float(w),float(a);delta=a-w
  ab={'probability':1e-12,'pp':1e-10,'statistic':1e-10,'expected_count':1e-8}.get(unit,1e-12);rel=1e-12
  ok=math.isclose(w,a,abs_tol=ab,rel_tol=rel)
 kind='exact_match' if delta==0 else ('numerical_implementation_within_tolerance' if ok else 'outside_tolerance_unresolved')
 checks.append(dict(section=section,key=key,unit=unit,workflow_value=w,autonomous_value=a,autonomous_minus_workflow=delta,absolute_difference=abs(delta),absolute_tolerance=ab,relative_tolerance=rel,passes=ok,difference_type=kind,workflow_origin=origin,workflow_reference=wref,autonomous_reference=aref))
# A eligibility order and all exclusion arithmetic.
wflow=csvread(WA/'A_row_flow.csv');psteps=[r for r in wflow if r['branch']=='primary' and r['step']!='read_source']
for w,a in zip(psteps,flows[:4]):
 for wk,ak in [('before','before'),('after','after'),('excluded','excluded')]:cmp('A_row_flow',w['step']+'/'+wk,w[wk],a[ak],'count','A_row_flow.csv','row_flow.json/'+a['step'])
wbase=next(r for r in wflow if r['step']=='valid_WorkExp_keep_missing_AIAcc');abase=next(r for r in flows if r['step']=='sensitivity_4_valid_experience')
for k in ['before','after','excluded']:cmp('A_missingness_base',k,wbase[k],abase[k],'count','A_row_flow.csv','row_flow.json/sensitivity_4_valid_experience')
wa=read(WA/'A_availability_checks.json')
for w,a in zip(wa['band_denominators'],primary['band_estimates']):cmp('A_band_sizes',a['band'],w['primary_n'],a['valid_n'],'count','A_availability_checks.json','primary.json/band_estimates')
# Primary distrust rates and Wilson intervals.
wrates=csvread(WB/'experience_distrust.csv')
for w,a in zip(wrates,primary['band_estimates']):
 assert w['group']==a['band']
 for wk,ak,u in [('distrust_numerator','distrust_n','count'),('denominator','valid_n','count'),('proportion','proportion','probability'),('wilson95_lower','wilson_95_low','probability'),('wilson95_upper','wilson_95_high','probability')]:cmp('B_band_estimates',w['group']+'/'+wk,w[wk],a[ak],u,'B/experience_distrust.csv','primary.json/band_estimates')
wfive=csvread(WB/'five_level_distribution.csv')
for w in wfive:
 band='Overall' if w['group']=='Overall primary sample' else w['group'];a=next(r for r in primary['five_category_distribution'] if r['band']==band and r['category']==w['AIAcc'])
 for wk,ak,u in [('count','n','count'),('denominator','denominator','count'),('proportion','proportion','probability')]:cmp('B_five_levels',band+'/'+w['AIAcc']+'/'+wk,w[wk],a[ak],u,'B/five_level_distribution.csv','primary.json/five_category_distribution')
t=read(WB/'pearson_test.json');at=read(S/'results/primary_pearson.json');gate=read(S/'results/pearson_gate.json')
for wk,ak,u in [('statistic','statistic','statistic'),('df','degrees_of_freedom','count'),('p_value','p_value','probability'),('alpha','alpha','probability')]:cmp('B_Pearson',wk,t[wk],at[ak],u,'B/pearson_test.json','primary_pearson.json')
for i in range(3):
 for j in range(2):
  cmp('B_Pearson',f'observed[{i},{j}]',t['observed'][i][j],gate['observed'][i][j],'count','B/pearson_test.json','pearson_gate.json')
  cmp('B_Pearson',f'expected[{i},{j}]',t['expected'][i][j],at['expected'][i][j],'expected_count','B/pearson_test.json','primary_pearson.json')
wcontrast=read(WB/'extreme_group_contrast.json')
for wk,ak in [('difference_percentage_points','difference_pp'),('newcombe95_lower_percentage_points','newcombe_95_low_pp'),('newcombe95_upper_percentage_points','newcombe_95_high_pp')]:cmp('B_Newcombe',wk,wcontrast[wk],primary['extreme_contrast'][ak],'pp','B/extreme_group_contrast.json','primary.json/extreme_contrast')
# C mapped-role estimates (a zero-sized Missing placeholder is handled as representation).
wroles=csvread(WC/'role_descriptions.csv');aroles=read(S/'results/roles.json')['estimates']
for w in wroles:
 a=next(r for r in aroles if r['role']==w['group'])
 for wk,ak,u in [('distrust_numerator','distrust_n','count'),('denominator','valid_n','count'),('proportion','proportion','probability'),('wilson95_lower','wilson_95_low','probability'),('wilson95_upper','wilson_95_high','probability')]:cmp('C_roles',w['group']+'/'+wk,w[wk],a[ak],u,'C/role_descriptions.csv','roles.json')
sensmap={'daily_weekly':'sensitivity_1_daily_weekly','current_writing_code':'sensitivity_2_writing_code','WorkExp_le_60':'sensitivity_3_at_most_60'}
west=csvread(WC/'sensitivity_estimates.csv');wcons=csvread(WC/'sensitivity_contrasts.csv');cflows=csvread(WC/'row_flow.csv')
for name,aname in sensmap.items():
 data=read(S/('results/'+aname+'.json'))
 for w in [r for r in west if r['analysis']==name]:
  a=next(r for r in data['band_estimates'] if r['band']==w['group'])
  for wk,ak,u in [('distrust_numerator','distrust_n','count'),('denominator','valid_n','count'),('proportion','proportion','probability'),('wilson95_lower','wilson_95_low','probability'),('wilson95_upper','wilson_95_high','probability')]:cmp('C_'+name,w['group']+'/'+wk,w[wk],a[ak],u,'C/sensitivity_estimates.csv',aname+'.json')
 w=next(r for r in wcons if r['analysis']==name)
 for wk,ak in [('difference_percentage_points','difference_pp'),('newcombe95_lower_pp','newcombe_95_low_pp'),('newcombe95_upper_pp','newcombe_95_high_pp')]:cmp('C_'+name,wk,w[wk],data['extreme_contrast'][ak],'pp','C/sensitivity_contrasts.csv',aname+'.json')
 w=next(r for r in cflows if r['analysis']==name);a=next(r for r in flows if r['step']==aname)
 for wk,ak in [('rows_before','before'),('rows_after','after'),('excluded','excluded')]:cmp('C_'+name,'flow/'+wk,w[wk],a[ak],'count','C/row_flow.csv','row_flow.json')
bounds=read(S/'results/sensitivity_4_missing_accuracy_bounds.json')
for w in csvread(WC/'missing_AIAcc_group_bounds.csv'):
 a=next(r for r in bounds['band_bounds'] if r['band']==w['group'])
 for wk,ak,u in [('observed_distrust_D','D','count'),('valid_AIAcc_V','V','count'),('missing_AIAcc_M','M','count'),('denominator_V_plus_M','denominator','count'),('lower_bound','lower','probability'),('upper_bound','upper','probability')]:cmp('C_missing_AIAcc',w['group']+'/'+wk,w[wk],a[ak],u,'C/missing_AIAcc_group_bounds.csv','sensitivity_4_missing_accuracy_bounds.json')
wb=read(WC/'missing_AIAcc_contrast_bounds.json')
for wk,ak in [('lower_bound_pp','difference_lower_pp'),('upper_bound_pp','difference_upper_pp')]:cmp('C_missing_AIAcc',wk,wb[wk],bounds[ak],'pp','C/missing_AIAcc_contrast_bounds.json','sensitivity_4_missing_accuracy_bounds.json')
# Preserve direct common-result differences BEFORE reconstructing missing diagnostics.
table(O/'common_sealed_numeric_comparison.csv',checks)
save(O/'common_difference_evidence.json',dict(producer='src/22_compare_original_v04.py',recorded_utc=datetime.now(timezone.utc).isoformat(),rows=checks,stage='Direct sealed-vs-sealed values preserved before investigation/reconstruction'))
# Audit-reconstruct the sealed autonomous rules from pinned source; never execute it.
with gzip.open(R/'data/derived/workflow/primary_sample.csv.gz','rt',newline='') as f:wp={r['ResponseId']:r for r in csv.DictReader(f)}
with gzip.open(R/'data/derived/workflow/missingness_base.csv.gz','rt',newline='') as f:wbase={r['ResponseId']:r for r in csv.DictReader(f)}
with (R/'config/role_mapping.csv').open() as f:mp={r['DevType_exact_source_label']:r['role_group'] for r in csv.DictReader(f)}
USE={'Yes, I use AI tools daily','Yes, I use AI tools weekly','Yes, I use AI tools monthly or infrequently'};EMPTY={'','NA'}
TASK=['AIToolCurrently mostly AI','AIToolCurrently partially AI','AIToolPlan to mostly use AI','AIToolPlan to partially use AI',"AIToolDon't plan to use AI for this task"]
seen=set();eligible=set();baseids=set();mismatch=Counter();auditlabels=Counter();taskcounts=Counter();constituents=Counter();sampledist={name:Counter() for name in ['primary']+list(sensmap)}
sourceflow=Counter();duplicate_ids=0;missing_ids=0
csv.field_size_limit(16*1024*1024)
with (R/'data/raw/results.csv').open(encoding='utf-8-sig',newline='') as f:
 for r in csv.DictReader(f):
  key=r['ResponseId'];sourceflow['source']+=1;duplicate_ids+=int(key in seen);missing_ids+=int(key in EMPTY);seen.add(key)
  if r['MainBranch']!='I am a developer by profession':continue
  sourceflow['professional']+=1
  if r['AISelect'] not in USE:continue
  sourceflow['current_professional']+=1
  if r['AIAcc'] in LEVELS:sourceflow['valid_AIAcc']+=1
  try:y=Decimal(r['WorkExp'])
  except InvalidOperation:continue
  if not y.is_finite() or y!=y.to_integral_value() or not 1<=y<=100:continue
  baseids.add(key);sourceflow['valid_WorkExp_base']+=1
  if r['AIAcc'] not in LEVELS:continue
  eligible.add(key);sourceflow['primary']+=1;g=BANDS[0] if y<5 else (BANDS[1] if y<10 else BANDS[2]);d=int(r['AIAcc'] in LEVELS[3:])
  if key not in wp:mismatch['source_eligible_missing_in_Workflow']+=1;continue
  w=wp[key]
  for field,expected in [('professional_work_experience_band',g),('explicit_distrust',str(d)),('role_group',mp[r['DevType']]),('WorkExp_integer',str(int(y)))]:mismatch[field]+=int(w[field]!=expected)
  sets=[set() if r[c] in EMPTY else set(r[c].split(';')) for c in TASK];cur=any('Writing code' in s for s in sets[:2]);allblank=all(not s for s in sets)
  repeated={t for s in sets for t in s if sum(t in tset for tset in sets)>1}
  taskcounts['any_task_conflict']+=int(bool(repeated));taskcounts['writing_code_conflict']+=int('Writing code' in repeated);taskcounts['all_matrix_statuses_blank']+=int(allblank)
  mismatch['writing_code_selection']+=int(cur!=(w['writing_code_current']=='1'))
  constituents[r['DevType']]+=1
  selections={'primary':True,'daily_weekly':r['AISelect']!='Yes, I use AI tools monthly or infrequently','current_writing_code':cur,'WorkExp_le_60':y<=60}
  for name,keep in selections.items():
   if keep:sampledist[name][(g,r['AIAcc'])]+=1
mismatch['Workflow_primary_not_in_reconstructed_source']=len(set(wp)-eligible);mismatch['Workflow_base_set_difference']=len(set(wbase)^baseids)
assert not any(mismatch.values())
# Missing historical role-constituent table is not repaired; only audited now.
for w in csvread(WC/'role_constituent_counts.csv'):cmp('audit_role_constituents',w['DevType_exact_source_label'],w['primary_count'],constituents[w['DevType_exact_source_label']],'count','C/role_constituent_counts.csv','Audit raw-source reconstruction; NOT an Autonomous sealed constituent table','audit_source_reconstruction_only')
for k,v in taskcounts.items():cmp('task_diagnostics_primary',k,v,read(S/'results/task_diagnostics.json')[k],'count','Audit aligned primary denominator; A base diagnostic uses a different denominator','task_diagnostics.json','audit_source_reconstruction_only')
# Workflow lacks standalone three-category companion; derive it transparently.
reconstructed=[]
for a in primary['three_category_distribution']:
 g=a['band'];labels={'Trust':LEVELS[:2],'Neutral':LEVELS[2:3],'Distrust':LEVELS[3:]}[a['category']]
 rr=[w for w in wfive if ('Overall' if w['group']=='Overall primary sample' else w['group'])==g]
 n=sum(int(w['count']) for w in rr if w['AIAcc'] in labels);den=int(rr[0]['denominator'])
 reconstructed.append(dict(analysis='primary_three_category',band=g,category=a['category'],count=n,denominator=den,proportion=n/den,origin='Audit-derived from sealed Workflow five-level table, not a historically emitted Workflow companion'))
 for wk,av,u in [('count',a['n'],'count'),('denominator',a['denominator'],'count'),('proportion',a['proportion'],'probability')]:cmp('audit_three_category',g+'/'+a['category']+'/'+wk,reconstructed[-1][wk],av,u,'Audit-derived from B/five_level_distribution.csv','primary.json/three_category_distribution','audit_derived_from_workflow_five_levels')
# Autonomous additionally emits full five-/three-category tables for sensitivities.
for name,aname in sensmap.items():
 data=read(S/('results/'+aname+'.json'));dist=sampledist[name]
 for a in data['five_category_distribution']+data['three_category_distribution']:
  g=a['band'];labels=([a['category']] if a['category'] in LEVELS else {'Trust':LEVELS[:2],'Neutral':LEVELS[2:3],'Distrust':LEVELS[3:]}[a['category']])
  den=sum(v for (b,c),v in dist.items() if g=='Overall' or b==g);n=sum(v for (b,c),v in dist.items() if (g=='Overall' or b==g) and c in labels)
  reconstructed.append(dict(analysis=aname,band=g,category=a['category'],count=n,denominator=den,proportion=n/den,origin='Audit raw-source reconstruction of approved restriction; NOT original Workflow C distribution output'))
  for wk,av,u in [('count',a['n'],'count'),('denominator',a['denominator'],'count'),('proportion',a['proportion'],'probability')]:cmp('audit_extra_sensitivity_distributions',aname+'/'+g+'/'+a['category']+'/'+wk,reconstructed[-1][wk],av,u,'Audit raw-source reconstruction, not original Workflow C distribution table',aname+'.json','audit_source_reconstruction_only')
table(O/'audit_derived_aggregate_checks.csv',reconstructed)
save(O/'coding_and_membership_audit.json',dict(producer='src/22_compare_original_v04.py',source_row_flow=dict(sourceflow),mismatch_counts=dict(mismatch),source_duplicate_ID_count=duplicate_ids,source_missing_ID_count=missing_ids,task_diagnostics_primary=dict(taskcounts),eligibility_logic_review='Same exact profession/current-use/five-label/integer1-100 rules and order; Decimal in Autonomous, Decimal/float in Workflow; no observed difference.',evidence_limit='Autonomous saved no row-level sample/IDs. This reconstructs the sealed code semantics against original data and checks Workflow local rows, NOT a direct inspection of historical Autonomous in-memory records.',human_verification='PENDING'))
table(O/'numeric_comparison.csv',checks)
# Actual display rounding in primary tables; no correction of originals.
display=[]
for w,a in zip(wrates,primary['band_estimates']):
 wtext=f"{float(w['percent']):.2f}";atext=f"{100*a['proportion']:.6f}"
 display.append(dict(section='primary_percentage_display',group=w['group'],workflow_display_percent=wtext,autonomous_display_percent=atext,workflow_decimal_places=2,autonomous_decimal_places=6,difference_type='display_rounding',machine_values_compared=True,verified_report_fragments=wtext+'% in Workflow B table; '+atext+'% in Autonomous table'))
 assert wtext+'%' in (R/'reports/workflow_B.md').read_text() and atext+'%' in (S/'results/report.md').read_text()
table(O/'display_differences.csv',display)
summary=dict(producer='src/22_compare_original_v04.py',recorded_utc=datetime.now(timezone.utc).isoformat(),total_numeric_comparisons=len(checks),common_sealed_numeric_comparisons=sum(r['workflow_origin']=='workflow_sealed' for r in checks),audit_derived_or_reconstruction_comparisons=sum(r['workflow_origin']!='workflow_sealed' for r in checks),difference_type_counts=dict(Counter(r['difference_type'] for r in checks)),out_of_tolerance_count=sum(not r['passes'] for r in checks),max_abs_difference_by_unit={u:max(r['absolute_difference'] for r in checks if r['unit']==u) for u in sorted({r['unit'] for r in checks})},tolerance_policy='Counts exact. Float pass if abs(delta)<=max(abs_tolerance,1e-12*max(abs(values))); proportion/p absolute1e-12, pp/statistic1e-10, expected counts1e-8. Full precision compared before display. Nonzero within tolerance is explicitly classified, not hidden.',scope='Original v0.4 A/B/C only, no D or new models',human_verification='PENDING')
save(O/'numeric_summary.json',summary)
assert summary['out_of_tolerance_count']==0,'Difference evidence preserved; investigate before claiming agreement'
# Verify neither sealed side changed while inspecting/reconstructing.
before=read(O/'observed_autonomous_inventory_before.json')['files']
after={str(p.relative_to(A)):dict(sha256=sha(p),bytes=p.stat().st_size,symlink=p.is_symlink()) for p in A.rglob('*') if p.is_file()}
assert before==after,'Independent file bytes changed'
print(json.dumps(summary,indent=2))
