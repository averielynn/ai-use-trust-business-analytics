"""Workflow C: approved single-select roles and four fixed sensitivity analyses.
All respondent data stay local. No hypothesis tests, regression or data-driven groups.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
from statistics import NormalDist
import csv, gzip, hashlib, json, math, sys, traceback
ROOT=Path(__file__).resolve().parents[2]
PRODUCER='src/workflow/14_roles_sensitivities.py'
BANDS=['<5 (recorded 1-4)','5 to <10','10+']
ROLES=['Full-stack developer','Back-end developer','Front-end developer','Architect','AI/ML engineer','Data engineer','Engineering manager','Other reported roles']
TASKS=['AIToolCurrently mostly AI','AIToolCurrently partially AI','AIToolPlan to mostly use AI','AIToolPlan to partially use AI',"AIToolDon't plan to use AI for this task"]
SCALE=['Highly trust','Somewhat trust','Neither trust nor distrust','Somewhat distrust','Highly distrust']
EMPTY={'','NA'}
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def read(p):return json.loads(p.read_text())
def save(p,d):
 with p.open('x') as f:json.dump(d,f,indent=2,allow_nan=False)
def table(p,rows):
 with p.open('x',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def wilson(k,n):
 if not n:return None,None
 p=k/n;z=NormalDist().inv_cdf(.975);v=z*z/n
 c=(p+v/2)/(1+v);h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+v)
 return max(0,c-h),min(1,c+h)
def estimate(label,k,n):
 l,u=wilson(k,n)
 return dict(group=label,distrust_numerator=k,denominator=n,proportion=k/n if n else None,percent=100*k/n if n else None,wilson95_lower=l,wilson95_upper=u)
def contrast(name,rows):
 lo,hi=rows[0],rows[2];pl,ph=lo['proportion'],hi['proportion']
 if pl is None or ph is None:return dict(analysis=name,difference_percentage_points=None,newcombe95_lower_pp=None,newcombe95_upper_pp=None)
 d=ph-pl
 l=d-math.hypot(ph-hi['wilson95_lower'],lo['wilson95_upper']-pl)
 u=d+math.hypot(hi['wilson95_upper']-ph,pl-lo['wilson95_lower'])
 return dict(analysis=name,difference_percentage_points=100*d,newcombe95_lower_pp=100*l,newcombe95_upper_pp=100*u)
def validate_inputs():
 checked={}
 def check(p,h):
  a=sha(p);assert a==h,'Hash mismatch: '+str(p);checked[str(p.relative_to(ROOT))]=a
 b=read(ROOT/'notes/workflow/B_execution.json')
 for f,h in b['input_hashes'].items():check(ROOT/f,h)
 receipt=read(ROOT/'results/workflow/B/review_receipt.json')
 for f,h in receipt['file_sha256'].items():check(ROOT/f,h)
 assert read(ROOT/'notes/workflow/C_approval.json')['authorization'].startswith('EXECUTE_C_ONLY')
 return checked

def main():
 out=ROOT/'results/workflow/C';assert not out.exists(),'Refusing to overwrite C evidence'
 start=datetime.now(timezone.utc).isoformat();inputs=validate_inputs()
 with (ROOT/'config/role_mapping.csv').open(newline='') as f: mapping={r['DevType_exact_source_label']:r['role_group'] for r in csv.DictReader(f)}
 with gzip.open(ROOT/'data/derived/workflow/primary_sample.csv.gz','rt',newline='') as f:primary=list(csv.DictReader(f))
 with gzip.open(ROOT/'data/derived/workflow/missingness_base.csv.gz','rt',newline='') as f:base=list(csv.DictReader(f))
 assert len({r['ResponseId'] for r in primary})==len(primary)
 assert {r['ResponseId'] for r in primary}<={r['ResponseId'] for r in base}
 for r in primary:
  assert r['AIAcc'] in SCALE and r['explicit_distrust']==str(int(r['AIAcc'] in SCALE[3:]))
  assert r['DevType'] not in EMPTY and mapping[r['DevType']]==r['role_group']
 # Check task warning gate and reconstruct exact per-task statuses before restriction.
 diag=Counter()
 for r in base:
  lists=[[] if r[c] in EMPTY else r[c].split(';') for c in TASKS]
  occurrences=[i for i,tokens in enumerate(lists) if 'Writing code' in tokens]
  all_tokens=set(t for tokens in lists for t in tokens)
  conflict=any(sum(t in tokens for tokens in lists)>1 for t in all_tokens)
  diag['any_task_status_conflict']+=int(conflict)
  diag['writing_code_conflict']+=int(len(occurrences)>1)
  assert r['task_status_conflict']==str(int(conflict))
  expected='1' if len(occurrences)==1 and occurrences[0]<2 else ('0' if len(occurrences)==1 else '')
  assert r['writing_code_current']==expected
  diag['writing_code_current']+=int(expected=='1')
  diag['writing_code_noncurrent_recorded']+=int(expected=='0')
  diag['writing_code_unknown']+=int(expected=='')
 assert diag['any_task_status_conflict']==0 and diag['writing_code_conflict']==0,'Task conflict: stop for review before sensitivity'
 roles=[];constituents=[]
 for g in ROLES:
  rr=[r for r in primary if r['role_group']==g]
  roles.append(estimate(g,sum(int(r['explicit_distrust']) for r in rr),len(rr)))
 for label,g in mapping.items():
  n=sum(r['DevType']==label for r in primary)
  constituents.append(dict(DevType_exact_source_label=label,role_group=g,primary_count=n))
 assert sum(r['denominator'] for r in roles)==len(primary)==sum(r['primary_count'] for r in constituents)
 variants=[('daily_weekly',lambda r:r['AISelect'] in {'Yes, I use AI tools daily','Yes, I use AI tools weekly'},'Keep daily/weekly actual users; exclude monthly/infrequent'),('current_writing_code',lambda r:r['writing_code_current']=='1','Keep exact Writing code token in a current task column; exclude recorded noncurrent and unknown separately'),('WorkExp_le_60',lambda r:int(r['WorkExp_integer'])<=60,'Exclude WorkExp >60 in sensitivity only')]
 flow=[dict(analysis='roles',rows_before=len(primary),rows_after=len(primary),excluded=0,reason='Map each single-select role exactly once; no exclusions')]
 estimates=[];contrasts=[];selection_diagnostics={}
 for name,keep,reason in variants:
  selected=[r for r in primary if keep(r)]
  flow.append(dict(analysis=name,rows_before=len(primary),rows_after=len(selected),excluded=len(primary)-len(selected),reason=reason))
  group_rows=[]
  for band in BANDS:
   before=[r for r in primary if r['professional_work_experience_band']==band]
   rr=[r for r in selected if r['professional_work_experience_band']==band]
   flow.append(dict(analysis=name+' / '+band,rows_before=len(before),rows_after=len(rr),excluded=len(before)-len(rr),reason=reason))
   e=estimate(band,sum(int(r['explicit_distrust']) for r in rr),len(rr));group_rows.append(e);estimates.append(dict(analysis=name,**e))
  contrasts.append(contrast(name,group_rows))
  if name=='current_writing_code':
   selection_diagnostics[name]={k:sum(r['writing_code_current']==v for r in primary) for k,v in [('included_current','1'),('excluded_recorded_noncurrent','0'),('excluded_unknown','')]}
 # The fourth sensitivity uses A's valid-WorkExp base, not primary-only data.
 flow.append(dict(analysis='missing_AIAcc_bounds_base',rows_before=len(base),rows_after=len(base),excluded=0,reason='Read frozen current-professional valid-WorkExp base; retain missing AIAcc'))
 bounds=[]
 for band in BANDS:
  rr=[r for r in base if r['professional_work_experience_band']==band];v=sum(r['AIAcc'] in SCALE for r in rr);m=sum(r['AIAcc'] in EMPTY for r in rr);d=sum(r['AIAcc'] in SCALE[3:] for r in rr)
  assert v+m==len(rr) and 0<=d<=v
  reference=next(r for r in read(ROOT/'results/workflow/A_availability_checks.json')['band_denominators'] if r['Professional work experience (years)']==band)
  assert v==reference['primary_n'] and m==reference['AIAcc_missing_n']
  lower=d/(v+m) if v+m else None;upper=(d+m)/(v+m) if v+m else None
  bounds.append(dict(group=band,observed_distrust_D=d,valid_AIAcc_V=v,missing_AIAcc_M=m,denominator_V_plus_M=v+m,AIAcc_missing_proportion=m/(v+m) if v+m else None,lower_bound=lower,upper_bound=upper,lower_bound_percent=100*lower if lower is not None else None,upper_bound_percent=100*upper if upper is not None else None))
 low,high=bounds[0],bounds[2]
 cb=dict(contrast='10+ minus <5',lower_bound_pp=100*(high['lower_bound']-low['upper_bound']),upper_bound_pp=100*(high['upper_bound']-low['lower_bound']),formula='[L_high-U_low, U_high-L_low] * 100',interpretation='Worst-case missing-AIAcc identification bounds, not a confidence interval; does not resolve missing WorkExp')
 # Check all four extreme assignments; crossed endpoints must be extremal.
 corners=[100*((high['observed_distrust_D']+a*high['missing_AIAcc_M'])/high['denominator_V_plus_M']-(low['observed_distrust_D']+b*low['missing_AIAcc_M'])/low['denominator_V_plus_M']) for a in [0,1] for b in [0,1]]
 assert math.isclose(cb['lower_bound_pp'],min(corners),abs_tol=1e-12) and math.isclose(cb['upper_bound_pp'],max(corners),abs_tol=1e-12)
 out.mkdir()
 table(out/'role_descriptions.csv',roles);table(out/'role_constituent_counts.csv',constituents);table(out/'sensitivity_estimates.csv',estimates);table(out/'sensitivity_contrasts.csv',contrasts);table(out/'row_flow.csv',flow);table(out/'missing_AIAcc_group_bounds.csv',bounds);save(out/'missing_AIAcc_contrast_bounds.json',cb)
 checks=dict(producer=PRODUCER,status='PASSED',primary_rows=len(primary),missingness_base_rows=len(base),role_single_membership=True,role_mapping_reconciles=True,task_diagnostics_base=dict(diag),selection_diagnostics_primary=selection_diagnostics,missing_bounds_four_corner_check=True,input_hashes_verified_before_after=True,new_hypothesis_tests=0,regressions=0,human_verification='PENDING',verification_type='Same-context automated checks, not independent human or Autonomous verification')
 assert inputs==validate_inputs();save(out/'integrity_checks.json',checks)
 # Report every planned analysis, with fixed role order (not outcome sorting).
 report='''# Workflow C: supplementary roles and four fixed sensitivities

Status: completed, stopped for report-chat review. User approval: notes/workflow/C_approval.json. Frozen v0.4/data/mapping unchanged. Numerical producer: src/workflow/14_roles_sensitivities.py; all numbers below come from results/workflow/C/ CSV/JSON. Full precision is retained there. No role tests, new significance tests, regression, country comparisons or outcome-driven groups.

## Single-select role descriptions

Same primary complete-case sample as B. Each response contributes to exactly one mapped role. Original-label constituent counts are in role_constituent_counts.csv. Other reported roles is a heterogeneous residual, not a coherent profession. Missing roles must not become Other (none found here). This fixed presentation order is not a ranking. Role describes the current job or most of the past year, not validated task responsibility.

| Role | Distrust numerator | Denominator | Distrust % | 95% Wilson CI % |
| --- | ---: | ---: | ---: | --- |
'''
 for e in roles:report+=f"| {e['group']} | {e['distrust_numerator']:,} | {e['denominator']:,} | {e['percent']:.2f} | {100*e['wilson95_lower']:.2f} to {100*e['wilson95_upper']:.2f} |\n"
 report+='\n## Sensitivities 1-3: experience estimates\n\nEach restriction is applied independently to the SAME frozen primary sample, not cumulatively. Wilson/Newcombe intervals are conditional summaries; no new tests are conducted.\n\n| Restriction | Professional work experience (years) | Distrust n / denominator | Distrust % | Wilson 95% CI % |\n| --- | --- | ---: | ---: | --- |\n'
 for e in estimates:report+=f"| {e['analysis']} | {e['group']} | {e['distrust_numerator']} / {e['denominator']} | {e['percent']:.2f} | {100*e['wilson95_lower']:.2f} to {100*e['wilson95_upper']:.2f} |\n"
 report+='\n| Restriction | 10+ minus <5 (pp) | 95% Newcombe interval (pp) |\n| --- | ---: | --- |\n'
 for e in contrasts:report+=f"| {e['analysis']} | {e['difference_percentage_points']:.6f} | {e['newcombe95_lower_pp']:.6f} to {e['newcombe95_upper_pp']:.6f} |\n"
 report+='\nRow counts before/after/excluded for every restriction and band are in row_flow.csv. Daily/weekly excludes infrequent use and changes the target population. Current Writing code matches complete semicolon-delimited tokens in current task columns; planning does not qualify. Unknown task answers are not proof of non-use. No task-status conflicts were found; if they had been found the analysis would have stopped for review. The >60 sensitivity changes only the sensitivity denominator; original records and primary estimates remain unchanged.\n\nCurrent Writing code selection diagnostics (primary sample): '+json.dumps(selection_diagnostics['current_writing_code'])+'.\n'
 report+='\n## Sensitivity 4: missing AIAcc worst-case bounds\n\nBase: current professional users with valid recorded WorkExp, retaining missing AIAcc. D = observed distrust; V = five valid scale answers; M = missing answers. L=D/(V+M), U=(D+M)/(V+M). These bounds assign missing outcomes, not experience, and do not assume missing-at-random.\n\n| Professional work experience (years) | D | V | M | V+M | AIAcc missing % | Distrust bounds % |\n| --- | ---: | ---: | ---: | ---: | ---: | --- |\n'
 for e in bounds:report+=f"| {e['group']} | {e['observed_distrust_D']} | {e['valid_AIAcc_V']} | {e['missing_AIAcc_M']} | {e['denominator_V_plus_M']} | {100*e['AIAcc_missing_proportion']:.2f} | {e['lower_bound_percent']:.6f} to {e['upper_bound_percent']:.6f} |\n"
 report+=f"\nExtreme-group difference bounds: **[{cb['lower_bound_pp']:.6f}, {cb['upper_bound_pp']:.6f}] percentage points**, using [L_high-U_low, U_high-L_low]. Checked against all four corner assignments. These are **not confidence intervals**, do not quantify sampling uncertainty, and do not solve missing WorkExp, measurement error or voluntary-response selection.\n"
 report+='''
## Interpretation limits and stop

All planned results are retained regardless of direction or intervals. No significance-threshold-based selection is used. WorkExp means **Professional work experience (years)**, not software-development tenure; <5 is recorded 1-4. Professional identity does not make all past jobs software development. Neutral is not distrust; the complement is not equivalent to trust. Optional unanswered tasks can change the strict coding-use sample. Role compositions, age, tasks and organizational environment may relate to the associations. No causal, population-representativeness, superior error-detection, retention or payment claims follow.

All raw/derived respondent files remain local; only aggregates were exported. Automated checks are not independent student verification. Human Excel evidence remains pending. Autonomous checklist and neutral launch drafts are preparation only, not an assembled package or a launched independent session. No Workflow code/results/report/handoff may be supplied as independent inputs. Regression, extra analysis, Autonomous launch, GitHub upload and Blackboard submission remain unauthorized. Stop for report-chat review.
'''
 with (ROOT/'reports/workflow_C.md').open('x') as f:f.write(report)
 outputs={str(p.relative_to(ROOT)):sha(p) for p in out.iterdir() if p.is_file()};outputs['reports/workflow_C.md']=sha(ROOT/'reports/workflow_C.md')
 execution=dict(stage='C',status='COMPLETED_STOPPED_FOR_REPORT_REVIEW',producer=PRODUCER,code_sha256=sha(Path(__file__)),started_utc=start,completed_utc=datetime.now(timezone.utc).isoformat(),actual_command='python3 src/workflow/14_roles_sensitivities.py',input_hashes=inputs,output_hashes=outputs,approval_sha256=sha(ROOT/'notes/workflow/C_approval.json'),python=sys.version,model_identifier='Codex',exact_backend_model_version='Unavailable; not invented',seed='Not applicable; no stochastic operations',human_verification='PENDING',Autonomous_launch_GitHub_Blackboard='NOT AUTHORIZED')
 save(ROOT/'notes/workflow/C_execution.json',execution)
 print(json.dumps(dict(role_results=roles,sensitivity_contrasts=contrasts,missing_contrast_bounds=cb,row_flow=[r for r in flow if ' / ' not in r['analysis']],checks=checks),indent=2))
if __name__=='__main__':
 try:main()
 except Exception:
  d=ROOT/'notes/workflow/errors';d.mkdir(exist_ok=True)
  (d/('C_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f')+'.txt')).write_text(traceback.format_exc());raise
