# Supplementary Workflow D: adjusted logistic association

Status: completed, stopped for report-chat review. User approval: notes/workflow/D_approval.json (faithful English translation of the actual instruction). Pre-fit rationale/methods: notes/plan_addendum_D.md. This activates optional plan v0.4 section 8 AFTER B/C findings were known; it is not an outcome-blind preregistration. No model search or significance-driven changes. B/C remain the main and sensitivity analyses; D does not replace them.

Every analytical number here traces to results/workflow/D/ and producer src/workflow/16_adjusted_logistic.py, with separate raw-source scalar verification by 17_verify_adjustment_scalar.py. This report/support diagnostic is produced by 18_finalize_D_review.py.

## Sample, one model and design

All 20,285 frozen primary rows were used; no predictor/outcome missingness, new filter, merge or deletion. The approved experience bands, eight single-select role groups and three actual-use frequencies are categorical main effects. Outcome: explicit_distrust. No interactions, selection, regression alternatives, age, country or other predictors. References: <5 (recorded 1-4), Full-stack developer and daily. Full coefficients/SE/z/p/Wald intervals/odds ratios are in coefficients.csv; the full covariance is in coefficient_covariance.csv. Coefficients and odds ratios are not percentage-point effects.

The 12-column design has rank 12. Category counts and design conditioning are in design_checks.json. Complete and quasi-complete separation feasibility checks were both negative (HiGHS reported infeasible); they deduplicated identical signed diagnostic constraints only, never model rows. The single unpenalized maximum-likelihood fit converged in 5 Newton iterations. Score and positive-definite information checks passed; no model refit occurred. Original captured Logit.fit warnings: none, but post-fit runtime warnings DID occur and are addressed below.

## Standardized predictions and adjusted contrast

For each experience band, set ONLY experience indicators to that band for every frozen sample row, hold its observed role/frequency fixed, predict, then average equally. All three groups use the same joint empirical role-frequency distribution. The standardization denominator is 20,285 for every row below; it is not the observed size of that experience band. This is sample-standardized association, not a causal intervention.

| Professional work experience (years) | Standardized explicit distrust | 95% logit-delta CI |
| --- | ---: | --- |
| <5 (recorded 1-4) | 37.85% | 36.44% to 39.29% |
| 5 to <10 | 37.46% | 36.14% to 38.79% |
| 10+ | 38.34% | 37.49% to 39.20% |

Pre-specified adjusted contrast, **10+ minus <5 = 0.488574 percentage points**, with **95% normal delta-method interval [-1.188302, 2.165450] percentage points**. The interval includes zero: direction is uncertain under this conditional model. This does not establish equality or prove that role/frequency explains the unadjusted association.

## Interval and standardization methods

Let mu_g be the mean predicted probability and G_g the mean of p_i(g)(1-p_i(g)) X_i(g). V is ordinary nonrobust inverse observed-information coefficient covariance. SE(mu_g)=sqrt(G_g V G_g'). Probability intervals use logit(mu_g) +/- z_.975 SE(mu_g)/[mu_g(1-mu_g)], followed by inverse-logit. For the probability difference use Gdiff=G_10plus-G_low and SE(Delta)=sqrt(Gdiff V Gdiff'), then Delta +/- z_.975 SE, multiplied by 100. This retains the cross-prediction covariance; the two margins are not independent. Covariates' empirical distribution is treated fixed. No bootstrap, survey design correction or population weights.

Standardization support diagnostics are in standardization_support.json. Some imposed experience-role-frequency combinations may not be observed in this sample; these predictions rely on the additive logistic model, not observed within-cell rates. No interaction model or alternative fit was added.

## Full regression coefficients

The table is diagnostic supplementary output, not a search for significant terms. References are omitted dummy categories; their effects are represented by the intercept and included terms. Exact p-values/full precision and odds-ratio intervals are in coefficients.csv.

| Term | Log-odds coefficient | SE | z | p | 95% Wald CI (log odds) | Odds ratio |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| Intercept | -0.938013 | 0.040401 | -23.2175 | 3.03177e-119 | -1.017198 to -0.858828 | 0.391405 |
| experience: 5 to <10 | -0.018605 | 0.046280 | -0.4020 | 0.687681 | -0.109312 to 0.072103 | 0.981567 |
| experience: 10+ | 0.022770 | 0.039916 | 0.5704 | 0.568375 | -0.055464 to 0.101004 | 1.023031 |
| role: Back-end developer | 0.071031 | 0.042818 | 1.6589 | 0.097131 | -0.012890 to 0.154952 | 1.073615 |
| role: Front-end developer | -0.240371 | 0.070589 | -3.4052 | 0.000661121 | -0.378723 to -0.102019 | 0.786336 |
| role: Architect | -0.070517 | 0.062766 | -1.1235 | 0.261231 | -0.193537 to 0.052503 | 0.931912 |
| role: AI/ML engineer | -0.327292 | 0.124786 | -2.6228 | 0.00872037 | -0.571868 to -0.082716 | 0.720873 |
| role: Data engineer | -0.192500 | 0.110320 | -1.7449 | 0.0809976 | -0.408724 to 0.023723 | 0.824894 |
| role: Engineering manager | -0.128286 | 0.101533 | -1.2635 | 0.206414 | -0.327288 to 0.070716 | 0.879602 |
| role: Other reported roles | -0.045790 | 0.039019 | -1.1735 | 0.240581 | -0.122267 to 0.030686 | 0.955242 |
| frequency: weekly | 0.875993 | 0.036278 | 24.1466 | 8.11469e-129 | 0.804889 to 0.947097 | 2.401259 |
| frequency: monthly_or_infrequently | 1.605659 | 0.042394 | 37.8745 | 0 | 1.522568 to 1.688751 | 4.981144 |

## Actual numerical warnings and verification

A pre-fit documentation-authoring command failed with a Python stdin encoding error before any model/output existed; the retry used explicit UTF-8/English documentation. Evidence: notes/workflow/errors/D_pre_fit_authoring.txt. No sample or estimate was affected.

During the first and only model script execution, post-fit NumPy matmul emitted divide-by-zero/overflow/invalid warnings at information, score and standardized-margin calculations. Evidence: notes/workflow/errors/D_postfit_runtime_warnings.txt. All outputs were finite; fit_warning_count=0 in fit_diagnostics.json refers ONLY to the captured Logit.fit call and MUST NOT be read as no runtime warnings anywhere. This is a genuine observed warning, not a manufactured error or demonstrated estimation bias. The exact backend cause remains unresolved.

The model was NOT refitted or changed. Separately written 17_verify_adjustment_scalar.py reconstructed the approved sample directly from original CSV, aggregated design patterns in memory, and used scalar sums (no NumPy matmul) for score, likelihood, information, standardization and gradients. It inverted reconstructed information using SciPy, checked the full coefficient table/covariance, compared probability/contrast intervals and checked analytical gradients against central finite differences. All reported numerical outputs agreed within recorded tolerances; no numerical impact was detected. Exact differences and evidence are in scalar_source_checks.json. This supports the current results while retaining the unresolved warning provenance, not a claim that every warning can safely be ignored. These are same-context automated checks, not independent human or Autonomous verification.

## Versions, limitations and stop

Software versions and fit settings: methods.json; pinned supplementary packages: requirements-adjustment.txt. No stochastic operation or seed. All source/approved/frozen/prior-output hashes matched; no raw/derived respondent files were modified, printed or released. Only aggregates, coefficients/covariance and process evidence were saved.

These are model-dependent associations in a voluntary complete-case survey. Conditional confidence intervals do not capture unknown selection probabilities, all missingness, measurement error, misspecification or uncertainty from a population covariate distribution. WorkExp means Professional work experience (years), not software-development tenure; omitted age/tasks/organization and heterogeneous role measurement may remain relevant. No causal, representative-population, error-detection-ability, retention or payment interpretation.

The original results-free Autonomous spec and launch templates remain unchanged: complete its original scope first. This supplementary regression/addendum/code/results must not enter that independent input package and are not automatically a comparison item. Human verification remains pending. Stop for report-chat review; no Autonomous assembly/launch, external upload, GitHub or Blackboard authorization.
