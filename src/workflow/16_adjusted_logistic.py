"""One user-authorized supplementary logit; unchanged frozen primary sample.
Empirical standardization and model-covariance delta intervals, no model search.
"""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import csv,gzip,hashlib,json,math,sys,warnings,traceback
import numpy as np
import scipy
from scipy.special import expit,logit
from scipy.stats import norm
from scipy.optimize import linprog
import statsmodels
from statsmodels.discrete.discrete_model import Logit
R=Path(__file__).resolve().parents[2];O=R/'results/workflow/D'
PRODUCER='src/workflow/16_adjusted_logistic.py'
BANDS=['<5 (recorded 1-4)','5 to <10','10+']
ROLES=['Full-stack developer','Back-end developer','Front-end developer','Architect','AI/ML engineer','Data engineer','Engineering manager','Other reported roles']
FREQ=['daily','weekly','monthly_or_infrequently']
USE={'Yes, I use AI tools daily':'daily','Yes, I use AI tools weekly':'weekly','Yes, I use AI tools monthly or infrequently':'monthly_or_infrequently'}
SCALE={'Highly trust':0,'Somewhat trust':0,'Neither trust nor distrust':0,'Somewhat distrust':1,'Highly distrust':1}
TERMS=['Intercept']+['experience: '+s for s in BANDS[1:]]+['role: '+s for s in ROLES[1:]]+['frequency: '+s for s in FREQ[1:]]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def read(p):return json.loads(p.read_text())
def save(p,d):
 with p.open('x') as f:json.dump(d,f,indent=2,allow_nan=False)
def table(p,rr):
 with p.open('x',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
def inputs():
 checked={}
 c=read(R/'notes/workflow/C_execution.json')
 for f,h in {**c['input_hashes'],**c['output_hashes'],**read(R/'results/workflow/C/review_receipt.json')['file_sha256']}.items():
  actual=sha(R/f);assert actual==h,'Hash mismatch: '+f;checked[f]=actual
 for f in ['notes/plan_addendum_D.md','notes/workflow/D_approval.json']:
  checked[f]=sha(R/f)
 assert read(R/'notes/workflow/D_approval.json')['authorization']=='EXECUTE_D_SINGLE_SUPPLEMENTARY_LOGISTIC_MODEL'
 return checked

def main():
 assert not O.exists(),'Refusing to overwrite D evidence'
 start=datetime.now(timezone.utc).isoformat();hashed=inputs()
 with gzip.open(R/'data/derived/workflow/primary_sample.csv.gz','rt',newline='') as f:rows=list(csv.DictReader(f))
 with (R/'config/role_mapping.csv').open() as f:mapping={r['DevType_exact_source_label']:r['role_group'] for r in csv.DictReader(f)}
 issues=Counter()
 for r in rows:
  issues['invalid_experience_band']+=int(r['professional_work_experience_band'] not in BANDS)
  issues['invalid_role']+=int(r['role_group'] not in ROLES or mapping.get(r['DevType'])!=r['role_group'])
  issues['invalid_frequency']+=int(r['current_use_category'] not in FREQ or USE.get(r['AISelect'])!=r['current_use_category'])
  issues['invalid_outcome']+=int(r['explicit_distrust'] not in {'0','1'} or SCALE.get(r['AIAcc'])!=int(r['explicit_distrust']))
 O.mkdir();save(O/'sample_gate.json',dict(producer=PRODUCER,rows_before=len(rows),rows_after=len(rows) if not any(issues.values()) else None,excluded=0,issues=dict(issues),policy='No silent deletion; stop before fit on any invalid/missing required value'))
 assert not any(issues.values()),'Sample change would be needed: STOP for explanation before fitting'
 n=len(rows);X=np.array([[1]+[int(r['professional_work_experience_band']==g) for g in BANDS[1:]]+[int(r['role_group']==g) for g in ROLES[1:]]+[int(r['current_use_category']==g) for g in FREQ[1:]] for r in rows],dtype=float);y=np.array([int(r['explicit_distrust']) for r in rows],dtype=float)
 assert n==read(R/'results/workflow/A_availability_checks.json')['sample_counts']['primary']
 cat={name:{g:sum(r[col]==g for r in rows) for g in groups} for name,col,groups in [('experience','professional_work_experience_band',BANDS),('role','role_group',ROLES),('frequency','current_use_category',FREQ)]}
 assert all(v>0 for groups in cat.values() for v in groups.values())
 rank=int(np.linalg.matrix_rank(X));assert rank==len(TERMS),'Rank-deficient design: stop, no replacement model'
 signed=(2*y-1)[:,None]*X;constraints=np.unique(signed,axis=0)
 # Positive margin on all rows: complete separation. Weak margins plus one
 # strictly positive total: complete OR quasi-complete separation.
 complete=linprog(np.zeros(X.shape[1]),A_ub=-constraints,b_ub=-np.ones(len(constraints)),bounds=[(None,None)]*X.shape[1],method='highs')
 weak=linprog(np.zeros(X.shape[1]),A_ub=np.vstack([-constraints,-constraints.sum(axis=0)]),b_ub=np.r_[np.zeros(len(constraints)),-1.],bounds=[(None,None)]*X.shape[1],method='highs')
 sep=dict(complete_lp_status=int(complete.status),weak_or_quasi_lp_status=int(weak.status),complete_separation_feasible=bool(complete.success),complete_or_quasi_separation_feasible=bool(weak.success),constraint_rows_before=len(signed),constraint_rows_after=len(constraints),reason='Deduplicate identical signed constraints for separation diagnostics only; no model respondent rows deleted',definition='Complete: signed X b >=1 all; quasi/complete: signed X b >=0 all and sum signed X b >=1; unrestricted coefficients',solver='scipy.optimize.linprog HiGHS; numerical feasibility check')
 save(O/'separation_checks.json',sep)
 assert complete.status in [0,2] and weak.status in [0,2],'LP solver unresolved: stop'
 assert not complete.success and not weak.success,'Separation detected: stop without alternative fit'
 design=dict(producer=PRODUCER,n=n,columns=len(TERMS),rank=rank,terms=TERMS,references=dict(experience=BANDS[0],role=ROLES[0],frequency=FREQ[0]),category_counts=cat,condition_number=float(np.linalg.cond(X)),minimum_singular_value=float(np.linalg.svd(X,compute_uv=False).min()),formula='explicit_distrust ~ experience_band + role_group + current_use_category',interactions=False,fit_count=1)
 save(O/'design_checks.json',design)
 model=Logit(y,X,missing='raise',check_rank=True)
 with warnings.catch_warnings(record=True) as captured:
  warnings.simplefilter('always')
  fit=model.fit(start_params=np.zeros(X.shape[1]),method='newton',maxiter=100,tol=1e-10,disp=False)
 warning_list=[dict(category=w.category.__name__,message=str(w.message)) for w in captured]
 save(O/'fit_warnings.json',warning_list)
 assert fit.mle_retvals['converged'],'Nonconverged: stop'
 assert not warning_list,'Fit warning: preserve and stop for review'
 beta=np.asarray(fit.params);cov=np.asarray(fit.cov_params());se=np.asarray(fit.bse);z=norm.ppf(.975)
 fitted=expit(X@beta);information=(X.T*(fitted*(1-fitted)))@X
 eig=np.linalg.eigvalsh(information);score=X.T@(y-fitted)
 assert np.isfinite(beta).all() and np.isfinite(cov).all() and eig.min()>0
 assert np.max(np.abs(score))<1e-6
 assert np.allclose(information@cov,np.eye(len(TERMS)),rtol=1e-7,atol=1e-8)
 coef=[]
 for j,t in enumerate(TERMS):
  lo,hi=beta[j]-z*se[j],beta[j]+z*se[j]
  coef.append(dict(term=t,coefficient=float(beta[j]),standard_error=float(se[j]),z=float(beta[j]/se[j]),p_value=float(2*norm.sf(abs(beta[j]/se[j]))),wald95_lower=float(lo),wald95_upper=float(hi),odds_ratio=float(np.exp(beta[j])),odds_ratio95_lower=float(np.exp(lo)),odds_ratio95_upper=float(np.exp(hi))))
 table(O/'coefficients.csv',coef)
 table(O/'coefficient_covariance.csv',[dict(term=t,**{u:float(cov[i,j]) for j,u in enumerate(TERMS)}) for i,t in enumerate(TERMS)])
 probs=[];gradients=[]
 for group in BANDS:
  Z=X.copy();Z[:,1:3]=0
  if group!=BANDS[0]:Z[:,BANDS.index(group)]=1
  p=expit(Z@beta);mu=float(p.mean());g=(p*(1-p))@Z/n;variance=float(g@cov@g);s=math.sqrt(max(0,variance));sl=s/(mu*(1-mu));lo,hi=expit(logit(mu)+np.array([-1,1])*z*sl)
  probs.append(dict(experience_group=group,standardization_denominator=n,standardized_probability=mu,standardized_percent=100*mu,delta_probability_se=s,logit_delta95_lower=float(lo),logit_delta95_upper=float(hi),logit_delta95_lower_percent=float(100*lo),logit_delta95_upper_percent=float(100*hi)))
  gradients.append(g)
 table(O/'standardized_probabilities.csv',probs)
 table(O/'standardization_gradients.csv',[dict(experience_group=g,**{t:float(v) for t,v in zip(TERMS,grad)}) for g,grad in zip(BANDS,gradients)])
 gd=gradients[2]-gradients[0];delta=probs[2]['standardized_probability']-probs[0]['standardized_probability'];sd=math.sqrt(float(gd@cov@gd))
 contrast=dict(contrast='10+ minus <5 (recorded 1-4)',standardization_denominator=n,adjusted_difference=delta,adjusted_difference_pp=100*delta,delta_method_se=sd,delta95_lower_pp=100*(delta-z*sd),delta95_upper_pp=100*(delta+z*sd),cross_prediction_covariance=float(gradients[2]@cov@gradients[0]),method='Normal delta method with shared coefficient covariance; Gdiff=Ghigh-Glow; no independence assumption between predictions')
 save(O/'adjusted_contrast.json',contrast)
 diagnostics=dict(producer=PRODUCER,converged=bool(fit.mle_retvals['converged']),iterations=int(fit.mle_retvals['iterations']),log_likelihood=float(fit.llf),score_max_abs=float(np.max(np.abs(score))),information_min_eigenvalue=float(eig.min()),information_condition_number=float(np.linalg.cond(information)),coefficient_max_abs=float(np.max(np.abs(beta))),fitted_probability_min=float(fitted.min()),fitted_probability_max=float(fitted.max()),fit_warning_count=len(warning_list),complete_separation=False,quasi_complete_separation=False,fit_count=1,covariance='Nonrobust ordinary inverse observed information, model-based',rank=rank,n=n,source_data_modified=False,human_verification='PENDING')
 save(O/'fit_diagnostics.json',diagnostics)
 table(O/'row_flow.csv',[dict(operation='Read frozen primary sample',rows_before=n,rows_after=n,excluded=0,reason='All required categories/outcomes valid; no row deletion'),dict(operation='Fit and standardize',rows_before=n,rows_after=n,excluded=0,reason='Same respondents in likelihood and all three empirical standardizations')])
 save(O/'methods.json',dict(producer=PRODUCER,addendum='notes/plan_addendum_D.md',software=dict(python=sys.version,numpy=np.__version__,scipy=scipy.__version__,statsmodels=statsmodels.__version__),standardization='Equal-weight mean predictions after setting experience group in every frozen primary row, preserving each observed role/frequency; same joint empirical distribution for all groups',probability_interval='95% logit-scale delta method, inverse-logit back transformation',contrast_interval='95% normal delta method using difference gradient and shared model covariance',covariate_distribution='Empirical role/frequency distribution treated fixed; no sampling weights',fit='Single unpenalized Logit MLE, Newton, zeros start, maxiter100, tol1e-10',seed='Not applicable; no stochastic operation',Autonomous_original_spec_unchanged=True,Autonomous_regression_extension=False))
 assert hashed==inputs(),'Immutable input changed during D'
 outputs={str(p.relative_to(R)):sha(p) for p in O.iterdir() if p.is_file()}
 save(R/'notes/workflow/D_execution.json',dict(stage='D_supplementary',status='FITTED_AWAITING_AUTOMATED_REVIEW',started_utc=start,completed_utc=datetime.now(timezone.utc).isoformat(),actual_command='python3 src/workflow/16_adjusted_logistic.py',producer=PRODUCER,code_sha256=sha(Path(__file__)),input_hashes=hashed,output_hashes=outputs,fit_count=1,human_verification='PENDING',Autonomous_regression_extension=False,upload_submission='NOT AUTHORIZED'))
 print(json.dumps(dict(standardized_probabilities=probs,adjusted_contrast=contrast,design=design,diagnostics=diagnostics,separation=sep),indent=2))
if __name__=='__main__':
 try:main()
 except Exception:
  d=R/'notes/workflow/errors';d.mkdir(exist_ok=True)
  (d/('D_fit_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f')+'.txt')).write_text(traceback.format_exc());raise
