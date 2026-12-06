"""Verify the ONE D fit using raw-source scalar pattern arithmetic, no refitting.
Avoid NumPy matmul entirely when reconstructing score, information and margins.
"""
from pathlib import Path
from collections import Counter
from decimal import Decimal,InvalidOperation
from statistics import NormalDist
from datetime import datetime,timezone
import csv,json,hashlib,math,warnings
import numpy as np
from scipy.linalg import inv
R=Path(__file__).resolve().parents[2];O=R/'results/workflow/D'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def csvrows(p):return list(csv.DictReader(p.open()))
run=read(R/'notes/workflow/D_execution.json')
for f,h in {**run['input_hashes'],**run['output_hashes']}.items():assert sha(R/f)==h,f
assert sha(R/run['producer'])==run['code_sha256']
terms=read(O/'design_checks.json')['terms'];coef=csvrows(O/'coefficients.csv');beta=[float(r['coefficient']) for r in coef];assert [r['term'] for r in coef]==terms
covrows=csvrows(O/'coefficient_covariance.csv');V=[[float(r[t]) for t in terms] for r in covrows]
with (R/'config/role_mapping.csv').open() as f:mp={r['DevType_exact_source_label']:r['role_group'] for r in csv.DictReader(f)}
roles=['Full-stack developer','Back-end developer','Front-end developer','Architect','AI/ML engineer','Data engineer','Engineering manager','Other reported roles']
bands=['<5 (recorded 1-4)','5 to <10','10+'];freq=['Yes, I use AI tools daily','Yes, I use AI tools weekly','Yes, I use AI tools monthly or infrequently']
scale={'Highly trust':0,'Somewhat trust':0,'Neither trust nor distrust':0,'Somewhat distrust':1,'Highly distrust':1}
patterns=Counter();outcomes=Counter();standard=Counter();flow=Counter()
csv.field_size_limit(16*1024*1024)
with (R/'data/raw/results.csv').open(encoding='utf-8-sig',newline='') as f:
 for r in csv.DictReader(f):
  flow['source']+=1
  if r['MainBranch']!='I am a developer by profession':continue
  flow['professional']+=1
  if r['AISelect'] not in freq:continue
  flow['current_professional']+=1
  if r['AIAcc'] not in scale:continue
  flow['valid_AIAcc']+=1
  try:y=Decimal(r['WorkExp'])
  except InvalidOperation:continue
  if not y.is_finite() or y!=y.to_integral_value() or not 1<=y<=100:continue
  flow['primary']+=1
  b=0 if y<5 else (1 if y<10 else 2);role=roles.index(mp[r['DevType']]);use=freq.index(r['AISelect']);key=(b,role,use)
  patterns[key]+=1;outcomes[key]+=scale[r['AIAcc']];standard[(role,use)]+=1
n=flow['primary'];assert n==read(O/'fit_diagnostics.json')['n']
def design(b,r,u):return [1,int(b==1),int(b==2)]+[int(r==i) for i in range(1,8)]+[int(u==i) for i in range(1,3)]
def sigmoid(t):return 1/(1+math.exp(-t))
def prediction(x,beta):return sigmoid(math.fsum(a*b for a,b in zip(x,beta)))
q=len(terms);score=[0.]*q;info=[[0.]*q for _ in range(q)];ll=[]
for key,count in patterns.items():
 x=design(*key);p=prediction(x,beta);d=outcomes[key];ll.append(d*math.log(p)+(count-d)*math.log1p(-p))
 for j in range(q):
  score[j]+=x[j]*(d-count*p)
  for k in range(q):info[j][k]+=count*p*(1-p)*x[j]*x[k]
assert max(map(abs,score))<1e-7
with warnings.catch_warnings(record=True) as caught:
 warnings.simplefilter('always');inverse=inv(np.array(info))
assert not caught,'Unexpected scalar-verification inversion warning'
cov_error=max(abs(inverse[j,k]-V[j][k]) for j in range(q) for k in range(q));assert cov_error<1e-10
ll_error=abs(math.fsum(ll)-read(O/'fit_diagnostics.json')['log_likelihood']);assert ll_error<1e-7
z=NormalDist().inv_cdf(.975)
for i,r in enumerate(coef):
 se=math.sqrt(V[i][i]);assert abs(se-float(r['standard_error']))<1e-12
 assert abs(math.erfc(abs(beta[i]/se)/math.sqrt(2))-float(r['p_value']))<1e-12
 assert abs(beta[i]-z*se-float(r['wald95_lower']))<1e-12 and abs(beta[i]+z*se-float(r['wald95_upper']))<1e-12

def margins(b,parameters):
 return math.fsum(count*prediction(design(b,r,u),parameters) for (r,u),count in standard.items())/n
def gradient(b):
 out=[]
 for j in range(q):
  out.append(math.fsum(count*(lambda p:p*(1-p))(prediction(design(b,r,u),beta))*design(b,r,u)[j] for (r,u),count in standard.items())/n)
 return out
def quad(g,h):return math.fsum(g[j]*V[j][k]*h[k] for j in range(q) for k in range(q))
probrows=csvrows(O/'standardized_probabilities.csv');gradrows=csvrows(O/'standardization_gradients.csv');mus=[];grads=[];maxprob=0.;maxgrad=0.;maxfinite=0.
for b in range(3):
 mu=margins(b,beta);g=gradient(b);mus.append(mu);grads.append(g)
 maxprob=max(maxprob,abs(mu-float(probrows[b]['standardized_probability'])))
 maxgrad=max(maxgrad,max(abs(g[j]-float(gradrows[b][terms[j]])) for j in range(q)))
 for j in range(q):
  eps=1e-5;up=beta.copy();down=beta.copy();up[j]+=eps;down[j]-=eps
  finite=(margins(b,up)-margins(b,down))/(2*eps);maxfinite=max(maxfinite,abs(finite-g[j]))
 se=math.sqrt(quad(g,g));sl=se/(mu*(1-mu));l=math.log(mu/(1-mu));lo,hi=sigmoid(l-z*sl),sigmoid(l+z*sl)
 assert abs(se-float(probrows[b]['delta_probability_se']))<1e-11
 assert abs(lo-float(probrows[b]['logit_delta95_lower']))<1e-11 and abs(hi-float(probrows[b]['logit_delta95_upper']))<1e-11
assert maxprob<1e-11 and maxgrad<1e-11 and maxfinite<1e-8
c=read(O/'adjusted_contrast.json');dg=[a-b for a,b in zip(grads[2],grads[0])];delta=mus[2]-mus[0];sd=math.sqrt(quad(dg,dg))
assert abs(delta-c['adjusted_difference'])<1e-11 and abs(sd-c['delta_method_se'])<1e-11
assert abs(100*(delta-z*sd)-c['delta95_lower_pp'])<1e-9 and abs(100*(delta+z*sd)-c['delta95_upper_pp'])<1e-9
report=dict(producer='src/workflow/17_verify_adjustment_scalar.py',recorded_utc=datetime.now(timezone.utc).isoformat(),status='PASSED',type='Same-context automated raw-source scalar reconstruction; no second model fit; not human or Autonomous verification',source_row_flow=dict(flow),row_flow_reason='Exact approved identity -> current AI use -> valid AIAcc -> integer WorkExp1-100; no extra exclusions',raw_source_design_patterns=len(patterns),model_rows=n,scalar_score_max_abs=max(map(abs,score)),loglik_abs_error=ll_error,covariance_max_abs_error=cov_error,standardized_probability_max_abs_error=maxprob,gradient_max_abs_error=maxgrad,central_finite_difference_gradient_max_abs_error=maxfinite,coefficient_table_checks=True,all_probability_and_contrast_intervals_match=True,matmul_used_in_reconstruction=False,additional_fits=0,postfit_warning_assessment='All reported numerical outputs agree with scalar source reconstruction within recorded tolerances; no detected numerical impact. Exact backend cause of original matmul warnings remains unresolved, not claimed harmless without checks.',fit_warning_count_scope='Original fit_warning_count=0 describes captured Logit.fit only; postfit matmul warnings occurred and are separately preserved.',human_verification='PENDING',code_sha256=sha(Path(__file__)))
with (O/'scalar_source_checks.json').open('x') as f:json.dump(report,f,indent=2)
print(json.dumps(report,indent=2))
