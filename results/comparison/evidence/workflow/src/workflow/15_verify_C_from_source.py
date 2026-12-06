"""Same-context read-only reconstruction of C aggregates directly from original CSV.
Not an independent Autonomous run or human verification. No extra inference tests.
"""
from pathlib import Path
from collections import Counter,defaultdict
from decimal import Decimal,InvalidOperation
from statistics import NormalDist
from datetime import datetime,timezone
import csv,json,hashlib,math
R=Path(__file__).resolve().parents[2];O=R/'results/workflow/C'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def rows(name):return list(csv.DictReader((O/name).open()))
run=read(R/'notes/workflow/C_execution.json')
for f,h in {**run['input_hashes'],**run['output_hashes']}.items():assert sha(R/f)==h,f
assert sha(R/run['producer'])==run['code_sha256']
with (R/'config/role_mapping.csv').open() as f:mp={r['DevType_exact_source_label']:r['role_group'] for r in csv.DictReader(f)}
use={'Yes, I use AI tools daily','Yes, I use AI tools weekly','Yes, I use AI tools monthly or infrequently'}
valid={'Highly trust','Somewhat trust','Neither trust nor distrust','Somewhat distrust','Highly distrust'}
bad={'Somewhat distrust','Highly distrust'};empty={'','NA'}
tasks=['AIToolCurrently mostly AI','AIToolCurrently partially AI','AIToolPlan to mostly use AI','AIToolPlan to partially use AI',"AIToolDon't plan to use AI for this task"]
counts=defaultdict(Counter);missing=defaultdict(Counter);const=Counter();flow=Counter();selection=Counter()
csv.field_size_limit(16*1024*1024)
with (R/'data/raw/results.csv').open(encoding='utf-8-sig',newline='') as f:
 for r in csv.DictReader(f):
  flow['source']+=1
  if r['MainBranch']!='I am a developer by profession':continue
  flow['professional']+=1
  if r['AISelect'] not in use:continue
  flow['current_professional']+=1
  try:y=Decimal(r['WorkExp'])
  except InvalidOperation:continue
  if not y.is_finite() or y!=y.to_integral_value() or not 1<=y<=100:continue
  flow['valid_WorkExp_base']+=1
  band='<5 (recorded 1-4)' if y<5 else ('5 to <10' if y<10 else '10+')
  assert r['AIAcc'] in valid|empty
  missing[band]['V' if r['AIAcc'] in valid else 'M']+=1
  missing[band]['D']+=int(r['AIAcc'] in bad)
  if r['AIAcc'] not in valid:continue
  flow['primary']+=1;d=int(r['AIAcc'] in bad)
  g=mp[r['DevType']];counts[('roles',g)]['n']+=1;counts[('roles',g)]['d']+=d;const[r['DevType']]+=1
  statuses=[set() if r[c] in empty else set(r[c].split(';')) for c in tasks]
  where=[i for i,t in enumerate(statuses) if 'Writing code' in t];assert len(where)<=1
  current=bool(where) and where[0]<2
  selection['current' if current else ('noncurrent' if where else 'unknown')]+=1
  choices={'daily_weekly':r['AISelect']!='Yes, I use AI tools monthly or infrequently','current_writing_code':current,'WorkExp_le_60':y<=60}
  for name,keep in choices.items():
   if keep:counts[(name,band)]['n']+=1;counts[(name,band)]['d']+=d
z=NormalDist().inv_cdf(.975)
def limits(d,n):
 # Algebraically expressed Wilson score roots, separate from producer.
 denom=2*(n+z*z);root=z*math.sqrt(z*z+4*d*(1-d/n))
 return (2*d+z*z-root)/denom,(2*d+z*z+root)/denom
for name in ['role_descriptions.csv','sensitivity_estimates.csv']:
 for r in rows(name):
  key=(r.get('analysis','roles'),r['group']);a=counts[key];assert (int(r['denominator']),int(r['distrust_numerator']))==(a['n'],a['d'])
  l,u=limits(a['d'],a['n']);assert math.isclose(float(r['proportion']),a['d']/a['n'],abs_tol=1e-14)
  assert math.isclose(l,float(r['wilson95_lower']),abs_tol=1e-14) and math.isclose(u,float(r['wilson95_upper']),abs_tol=1e-14)
for r in rows('role_constituent_counts.csv'):assert int(r['primary_count'])==const[r['DevType_exact_source_label']] and r['role_group']==mp[r['DevType_exact_source_label']]
for r in rows('sensitivity_contrasts.csv'):
 a,b=counts[(r['analysis'],'<5 (recorded 1-4)')],counts[(r['analysis'],'10+')]
 pl,ph=a['d']/a['n'],b['d']/b['n'];ll,ul=limits(a['d'],a['n']);lh,uh=limits(b['d'],b['n']);delta=ph-pl
 expected=[100*delta,100*(delta-math.sqrt((ph-lh)**2+(ul-pl)**2)),100*(delta+math.sqrt((uh-ph)**2+(pl-ll)**2))]
 assert all(math.isclose(float(r[k]),v,abs_tol=1e-11) for k,v in zip(['difference_percentage_points','newcombe95_lower_pp','newcombe95_upper_pp'],expected))
for r in rows('missing_AIAcc_group_bounds.csv'):
 a=missing[r['group']];n=a['V']+a['M']
 assert (int(r['observed_distrust_D']),int(r['valid_AIAcc_V']),int(r['missing_AIAcc_M']))==(a['D'],a['V'],a['M'])
 assert math.isclose(float(r['lower_bound']),a['D']/n,abs_tol=1e-14) and math.isclose(float(r['upper_bound']),(a['D']+a['M'])/n,abs_tol=1e-14)
a,b=missing['<5 (recorded 1-4)'],missing['10+'];c=read(O/'missing_AIAcc_contrast_bounds.json')
assert math.isclose(c['lower_bound_pp'],100*(b['D']/(b['V']+b['M'])-(a['D']+a['M'])/(a['V']+a['M'])),abs_tol=1e-12)
assert math.isclose(c['upper_bound_pp'],100*((b['D']+b['M'])/(b['V']+b['M'])-a['D']/(a['V']+a['M'])),abs_tol=1e-12)
for r in rows('row_flow.csv'):
 name=r['analysis']
 if name=='roles':after=before=flow['primary']
 elif name=='missing_AIAcc_bounds_base':after=before=flow['valid_WorkExp_base']
 elif ' / ' in name:
  analysis,band=name.split(' / ');after=counts[(analysis,band)]['n'];before=missing[band]['V']
 else:before=flow['primary'];after=sum(v['n'] for (a,g),v in counts.items() if a==name)
 assert (int(r['rows_before']),int(r['rows_after']),int(r['excluded']))==(before,after,before-after)
report=dict(producer='src/workflow/15_verify_C_from_source.py',recorded_utc=datetime.now(timezone.utc).isoformat(),status='PASSED',type='Separately written source reconstruction in SAME context; not human or Autonomous verification',source_row_flow=dict(flow),row_flow_reason='Professional identity -> three current-use labels -> integer WorkExp 1-100 -> five valid AIAcc; alternate diagnostic order has same final eligibility',primary_writing_selection=dict(selection),all_role_counts_numerators_and_constituents_match=True,all_three_sensitivity_counts_estimates_intervals_contrasts_match=True,missing_AIAcc_bounds_match=True,all_C_row_flows_match=True,zero_extra_hypothesis_tests=True,code_sha256=sha(Path(__file__)),human_verification='PENDING')
with (O/'source_reconstruction_checks.json').open('x') as f:json.dump(report,f,indent=2)
print(json.dumps(report,indent=2))
