"""Workflow B only: frozen complete-case trust distributions and approved tests.
No row-level outputs, additional filters, role analyses or sensitivities.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
from statistics import NormalDist
import csv, gzip, hashlib, json, math, os, platform, sys, traceback
ROOT = Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR', str(ROOT/'outputs/local/matplotlib-cache'))
import scipy
from scipy.stats import chi2_contingency
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
PRODUCER='src/workflow/12_main_estimates.py'
BANDS=['<5 (recorded 1-4)','5 to <10','10+']
LEVELS=['Highly trust','Somewhat trust','Neither trust nor distrust','Somewhat distrust','Highly distrust']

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
 z=NormalDist().inv_cdf(.975);p=k/n;v=z*z/n
 c=(p+v/2)/(1+v);h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+v)
 return max(0,c-h),min(1,c+h)
def validate_inputs():
 checked={}
 def check(p,h):
  actual=sha(p);assert actual==h, 'Hash mismatch: '+str(p);checked[str(p.relative_to(ROOT))]=actual
 receipt=read(ROOT/'results/workflow/A_freeze_receipt.json')
 for f,h in receipt['frozen_file_sha256'].items():check(ROOT/f,h)
 manifest=read(ROOT/'results/workflow/A_manifest.json')
 for f,h in manifest['approved_plan_and_confirmation_sha256'].items():check(ROOT/f,h)
 frozen=ROOT/'autonomous_spec/v0.4/freeze_manifest.json'
 check(frozen,read(ROOT/'notes/approvals/v0.4/freeze_receipt.json')['freeze_manifest_sha256'])
 spec=read(frozen)
 for f,h in spec['files'].items():check(frozen.parent/f,h)
 check(ROOT/'data/source_manifest.json',spec['approved_source_identity']['source_manifest_sha256'])
 for e in read(ROOT/'data/source_manifest.json')['files']:check(ROOT/e['path'],e['sha256'])
 check(ROOT/'config/role_mapping.csv',spec['files']['spec/role_mapping.csv'])
 assert read(ROOT/'notes/workflow/B_approval.json')['authorization']=='EXECUTE_B_ONLY'
 return checked

def main():
 out=ROOT/'results/workflow/B';assert not out.exists(),'Refusing to overwrite B evidence'
 started=datetime.now(timezone.utc).isoformat();inputs=validate_inputs()
 # Synthetic numerical boundaries, not fitted study results.
 assert abs(wilson(5,10)[0]-.236593090512564)<1e-12
 assert wilson(0,10)[0]==0 and wilson(10,10)[1]==1
 counts={g:Counter() for g in BANDS};n=0
 with gzip.open(ROOT/'data/derived/workflow/primary_sample.csv.gz','rt',newline='') as f:
  for r in csv.DictReader(f):
   g=r['professional_work_experience_band'];a=r['AIAcc']
   assert g in counts and a in LEVELS
   assert r['explicit_distrust']==str(int(a in LEVELS[3:]))
   counts[g][a]+=1;n+=1
 assert n==read(ROOT/'results/workflow/A_availability_checks.json')['sample_counts']['primary']
 total=sum(counts.values(),Counter());distribution=[];est=[]
 for g,c in [('Overall primary sample',total)]+list(counts.items()):
  den=sum(c.values());assert den>0
  for a in LEVELS:distribution.append(dict(group=g,AIAcc=a,count=c[a],denominator=den,proportion=c[a]/den,percent=100*c[a]/den))
  if g in BANDS:
   k=sum(c[a] for a in LEVELS[3:]);lo,hi=wilson(k,den)
   est.append(dict(group=g,distrust_numerator=k,denominator=den,proportion=k/den,percent=100*k/den,wilson95_lower=lo,wilson95_upper=hi,wilson95_lower_percent=100*lo,wilson95_upper_percent=100*hi))
 observed=[[e['distrust_numerator'],e['denominator']-e['distrust_numerator']] for e in est]
 # Inspect all six expected counts BEFORE invoking the single Pearson test.
 cols=[sum(r[j] for r in observed) for j in range(2)]
 expected=[[sum(r)*c/n for c in cols] for r in observed]
 assumptions=all(v>=5 for row in expected for v in row)
 assert assumptions,'Expected counts below 5: stop for approved revision'
 statistic,pvalue,df,library_expected=chi2_contingency(observed,correction=False)
 manual=sum((o-e)**2/e for row,erow in zip(observed,expected) for o,e in zip(row,erow))
 assert math.isclose(statistic,manual,rel_tol=1e-12)
 assert df==2 and math.isclose(pvalue,math.exp(-manual/2),rel_tol=1e-12)
 assert all(math.isclose(a,b,rel_tol=1e-12) for row,erow in zip(expected,library_expected) for a,b in zip(row,erow))
 high,low=est[2],est[0];ph,pl=high['proportion'],low['proportion'];delta=ph-pl
 lower=delta-math.sqrt((ph-high['wilson95_lower'])**2+(low['wilson95_upper']-pl)**2)
 upper=delta+math.sqrt((high['wilson95_upper']-ph)**2+(pl-low['wilson95_lower'])**2)
 contrast=dict(contrast='10+ minus <5 (recorded 1-4)',difference=delta,difference_percentage_points=100*delta,newcombe95_lower=lower,newcombe95_upper=upper,newcombe95_lower_percentage_points=100*lower,newcombe95_upper_percentage_points=100*upper,method='Newcombe unpaired hybrid-score method 10, without continuity correction; combines two Wilson intervals using root-sum-of-squares, not direct endpoint subtraction')
 test=dict(method='Pearson chi-square independence, 3 x 2, no continuity correction',columns=['explicit distrust','not explicit distrust'],groups=BANDS,observed=observed,expected=expected,all_expected_ge_5=assumptions,min_expected=min(map(min,expected)),statistic=float(statistic),df=int(df),p_value=float(pvalue),alpha=.05,reject_equal_proportions=bool(pvalue<.05),test_count=1)
 out.mkdir();figdir=out/'figures';figdir.mkdir()
 table(out/'five_level_distribution.csv',distribution);table(out/'experience_distrust.csv',est)
 table(out/'row_flow.csv',[dict(operation='Read frozen primary sample; no filters, merges or drops',rows_before=n,rows_after=n,excluded=0,reason='All approved A primary rows used')])
 save(out/'pearson_test.json',test);save(out/'extreme_group_contrast.json',contrast)
 save(out/'integrity_checks.json',dict(producer=PRODUCER,status='PASSED',hashes_verified=inputs,rows=n,no_new_exclusions=True,category_totals_reconcile=True,binary_matches_five_level=True,expected_counts_checked_before_test=True,pearson_manual_formula_matches=True,df2_p_value_closed_form_matches=True,synthetic_Wilson_checks=True,human_verification='PENDING',verification_note='Automated same-context checks; not human or Autonomous verification'))
 fig,ax=plt.subplots(figsize=(8,4.8));xs=list(range(3));ys=[e['percent'] for e in est]
 ax.errorbar(xs,ys,yerr=[[e['percent']-e['wilson95_lower_percent'] for e in est],[e['wilson95_upper_percent']-e['percent'] for e in est]],fmt='o',capsize=5,color='#185b83')
 ax.set_xticks(xs,BANDS);ax.set_xlabel('Professional work experience (years)');ax.set_ylabel('Explicit distrust (%)');ax.set_ylim(0,100);ax.set_title('AI accuracy distrust among current AI-using professionals')
 ax.grid(axis='y',alpha=.2)
 for x,e in zip(xs,est):ax.annotate(f"n={e['denominator']:,}",(x,e['wilson95_upper_percent']),xytext=(0,8),textcoords='offset points',ha='center')
 fig.text(.5,.015,'95% Wilson intervals; voluntary complete-case survey sample. Source: Stack Overflow 2025.',ha='center',fontsize=8);fig.tight_layout(rect=(0,.04,1,1));fig.savefig(figdir/'experience_distrust.png',dpi=180);plt.close(fig)
 fig,ax=plt.subplots(figsize=(9,5));groups=['Overall primary sample']+BANDS;bottom=[0.]*4
 for a,color in zip(LEVELS,['#2166ac','#67a9cf','#d9d9d9','#ef8a62','#b2182b']):
  vals=[next(r['percent'] for r in distribution if r['group']==g and r['AIAcc']==a) for g in groups]
  ax.barh(groups,vals,left=bottom,label=a,color=color);bottom=[b+v for b,v in zip(bottom,vals)]
 ax.invert_yaxis();ax.set_xlim(0,100);ax.set_xlabel('Within-group responses (%)');ax.set_title('AI output accuracy: all five trust categories');ax.legend(loc='upper center',bbox_to_anchor=(.5,-.17),ncol=2,fontsize=8)
 fig.tight_layout();fig.savefig(figdir/'five_level_distribution.png',dpi=180,bbox_inches='tight');plt.close(fig)
 # Recheck immutable inputs after output generation.
 assert inputs==validate_inputs()
 outputs={str(p.relative_to(ROOT)):sha(p) for p in out.rglob('*') if p.is_file()}
 execution=dict(stage='B',status='COMPLETED_STOPPED_FOR_REPORT_REVIEW',producer=PRODUCER,started_utc=started,completed_utc=datetime.now(timezone.utc).isoformat(),actual_command='python3 src/workflow/12_main_estimates.py',code_sha256=sha(Path(__file__)),approval_sha256=sha(ROOT/'notes/workflow/B_approval.json'),input_hashes=inputs,output_hashes=outputs,environment=dict(python=sys.version,platform=platform.platform(),scipy=scipy.__version__,matplotlib=matplotlib.__version__),seed='Not applicable; no stochastic operations',human_verification='PENDING',roles_sensitivities_regression_Autonomous_upload_submission='NOT AUTHORIZED')
 save(ROOT/'notes/workflow/B_execution.json',execution)
 print(json.dumps(dict(estimates=est,test=test,contrast=contrast),indent=2))
if __name__=='__main__':
 try:main()
 except Exception:
  d=ROOT/'notes/workflow/errors';d.mkdir(exist_ok=True)
  (d/('B_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f')+'.txt')).write_text(traceback.format_exc());raise
