"""Render supplementary D report from saved results; no fitting or new model."""
from pathlib import Path
from collections import Counter
from datetime import datetime,timezone
import csv,gzip,json,hashlib
R=Path(__file__).resolve().parents[2];O=R/'results/workflow/D'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def save(p,d):
 with p.open('x') as f:json.dump(d,f,indent=2)
run=read(R/'notes/workflow/D_execution.json')
for f,h in {**run['input_hashes'],**run['output_hashes']}.items():assert sha(R/f)==h,f
assert sha(R/run['producer'])==run['code_sha256']
check=read(O/'scalar_source_checks.json');assert check['status']=='PASSED'
assert sha(R/check['producer'])==check['code_sha256']
with gzip.open(R/'data/derived/workflow/primary_sample.csv.gz','rt',newline='') as f:rows=list(csv.DictReader(f))
bands=['<5 (recorded 1-4)','5 to <10','10+']
observed=Counter((r['professional_work_experience_band'],r['role_group'],r['current_use_category']) for r in rows)
weights=Counter((r['role_group'],r['current_use_category']) for r in rows)
support=[]
for b in bands:
 absent=[k for k in weights if (b,*k) not in observed]
 support.append(dict(experience_group=b,observed_role_frequency_cells=sum((b,*k) in observed for k in weights),standardization_role_frequency_cells=len(weights),unobserved_cell_count=len(absent),standardization_weight_rows_in_unobserved_cells=sum(weights[k] for k in absent),standardization_denominator=len(rows)))
save(O/'standardization_support.json',dict(producer='src/workflow/18_finalize_D_review.py',observed_design_patterns=len(observed),role_frequency_cells=len(weights),by_experience=support,note='Model predictions for unsupported experience-role-frequency combinations rely on additive logistic extrapolation; no observations added/deleted. Diagnostic uses predictors only.'))
probs=list(csv.DictReader((O/'standardized_probabilities.csv').open()));coefs=list(csv.DictReader((O/'coefficients.csv').open()));contrast=read(O/'adjusted_contrast.json');diag=read(O/'fit_diagnostics.json');design=read(O/'design_checks.json');method=read(O/'methods.json')
report='''# Supplementary Workflow D: adjusted logistic association

Status: completed, stopped for report-chat review. User approval: notes/workflow/D_approval.json (faithful English translation of the actual instruction). Pre-fit rationale/methods: notes/plan_addendum_D.md. This activates optional plan v0.4 section 8 AFTER B/C findings were known; it is not an outcome-blind preregistration. No model search or significance-driven changes. B/C remain the main and sensitivity analyses; D does not replace them.

Every analytical number here traces to results/workflow/D/ and producer src/workflow/16_adjusted_logistic.py, with separate raw-source scalar verification by 17_verify_adjustment_scalar.py. This report/support diagnostic is produced by 18_finalize_D_review.py.

## Sample, one model and design

All 20,285 frozen primary rows were used; no predictor/outcome missingness, new filter, merge or deletion. The approved experience bands, eight single-select role groups and three actual-use frequencies are categorical main effects. Outcome: explicit_distrust. No interactions, selection, regression alternatives, age, country or other predictors. References: <5 (recorded 1-4), Full-stack developer and daily. Full coefficients/SE/z/p/Wald intervals/odds ratios are in coefficients.csv; the full covariance is in coefficient_covariance.csv. Coefficients and odds ratios are not percentage-point effects.

The 12-column design has rank 12. Category counts and design conditioning are in design_checks.json. Complete and quasi-complete separation feasibility checks were both negative (HiGHS reported infeasible); they deduplicated identical signed diagnostic constraints only, never model rows. The single unpenalized maximum-likelihood fit converged in 5 Newton iterations. Score and positive-definite information checks passed; no model refit occurred. Original captured Logit.fit warnings: none, but post-fit runtime warnings DID occur and are addressed below.

## Standardized predictions and adjusted contrast

For each experience band, set ONLY experience indicators to that band for every frozen sample row, hold its observed role/frequency fixed, predict, then average equally. All three groups use the same joint empirical role-frequency distribution. The standardization denominator is 20,285 for every row below; it is not the observed size of that experience band. This is sample-standardized association, not a causal intervention.

| Professional work experience (years) | Standardized explicit distrust | 95% logit-delta CI |
| --- | ---: | --- |
'''
for r in probs:report+=f"| {r['experience_group']} | {float(r['standardized_percent']):.2f}% | {float(r['logit_delta95_lower_percent']):.2f}% to {float(r['logit_delta95_upper_percent']):.2f}% |\n"
report+=f"\nPre-specified adjusted contrast, **10+ minus <5 = {contrast['adjusted_difference_pp']:.6f} percentage points**, with **95% normal delta-method interval [{contrast['delta95_lower_pp']:.6f}, {contrast['delta95_upper_pp']:.6f}] percentage points**. The interval includes zero: direction is uncertain under this conditional model. This does not establish equality or prove that role/frequency explains the unadjusted association.\n"
report+='''
## Interval and standardization methods

Let mu_g be the mean predicted probability and G_g the mean of p_i(g)(1-p_i(g)) X_i(g). V is ordinary nonrobust inverse observed-information coefficient covariance. SE(mu_g)=sqrt(G_g V G_g'). Probability intervals use logit(mu_g) +/- z_.975 SE(mu_g)/[mu_g(1-mu_g)], followed by inverse-logit. For the probability difference use Gdiff=G_10plus-G_low and SE(Delta)=sqrt(Gdiff V Gdiff'), then Delta +/- z_.975 SE, multiplied by 100. This retains the cross-prediction covariance; the two margins are not independent. Covariates' empirical distribution is treated fixed. No bootstrap, survey design correction or population weights.

Standardization support diagnostics are in standardization_support.json. Some imposed experience-role-frequency combinations may not be observed in this sample; these predictions rely on the additive logistic model, not observed within-cell rates. No interaction model or alternative fit was added.

## Full regression coefficients

The table is diagnostic supplementary output, not a search for significant terms. References are omitted dummy categories; their effects are represented by the intercept and included terms. Exact p-values/full precision and odds-ratio intervals are in coefficients.csv.

| Term | Log-odds coefficient | SE | z | p | 95% Wald CI (log odds) | Odds ratio |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
'''
for r in coefs:report+=f"| {r['term']} | {float(r['coefficient']):.6f} | {float(r['standard_error']):.6f} | {float(r['z']):.4f} | {float(r['p_value']):.6g} | {float(r['wald95_lower']):.6f} to {float(r['wald95_upper']):.6f} | {float(r['odds_ratio']):.6f} |\n"
report+='''
## Actual numerical warnings and verification

A pre-fit documentation-authoring command failed with a Python stdin encoding error before any model/output existed; the retry used explicit UTF-8/English documentation. Evidence: notes/workflow/errors/D_pre_fit_authoring.txt. No sample or estimate was affected.

During the first and only model script execution, post-fit NumPy matmul emitted divide-by-zero/overflow/invalid warnings at information, score and standardized-margin calculations. Evidence: notes/workflow/errors/D_postfit_runtime_warnings.txt. All outputs were finite; fit_warning_count=0 in fit_diagnostics.json refers ONLY to the captured Logit.fit call and MUST NOT be read as no runtime warnings anywhere. This is a genuine observed warning, not a manufactured error or demonstrated estimation bias. The exact backend cause remains unresolved.

The model was NOT refitted or changed. Separately written 17_verify_adjustment_scalar.py reconstructed the approved sample directly from original CSV, aggregated design patterns in memory, and used scalar sums (no NumPy matmul) for score, likelihood, information, standardization and gradients. It inverted reconstructed information using SciPy, checked the full coefficient table/covariance, compared probability/contrast intervals and checked analytical gradients against central finite differences. All reported numerical outputs agreed within recorded tolerances; no numerical impact was detected. Exact differences and evidence are in scalar_source_checks.json. This supports the current results while retaining the unresolved warning provenance, not a claim that every warning can safely be ignored. These are same-context automated checks, not independent human or Autonomous verification.

## Versions, limitations and stop

Software versions and fit settings: methods.json; pinned supplementary packages: requirements-adjustment.txt. No stochastic operation or seed. All source/approved/frozen/prior-output hashes matched; no raw/derived respondent files were modified, printed or released. Only aggregates, coefficients/covariance and process evidence were saved.

These are model-dependent associations in a voluntary complete-case survey. Conditional confidence intervals do not capture unknown selection probabilities, all missingness, measurement error, misspecification or uncertainty from a population covariate distribution. WorkExp means Professional work experience (years), not software-development tenure; omitted age/tasks/organization and heterogeneous role measurement may remain relevant. No causal, representative-population, error-detection-ability, retention or payment interpretation.

The original results-free Autonomous spec and launch templates remain unchanged: complete its original scope first. This supplementary regression/addendum/code/results must not enter that independent input package and are not automatically a comparison item. Human verification remains pending. Stop for report-chat review; no Autonomous assembly/launch, external upload, GitHub or Blackboard authorization.
'''
with (R/'reports/workflow_D.md').open('x') as f:f.write(report)
save(R/'notes/workflow/D_fitted_execution.json',run)
run.update(status='COMPLETED_STOPPED_FOR_REPORT_REVIEW',review_completed_utc=datetime.now(timezone.utc).isoformat(),verification_producer=check['producer'],verification_result='results/workflow/D/scalar_source_checks.json',report='reports/workflow_D.md',warning_provenance='notes/workflow/errors/D_postfit_runtime_warnings.txt',additional_model_fits=0)
(R/'notes/workflow/D_execution.json').write_text(json.dumps(run,indent=2))
print(json.dumps(dict(report='reports/workflow_D.md',support=support,versions=method['software'],status=run['status']),indent=2))
