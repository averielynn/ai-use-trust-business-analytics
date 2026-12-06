# Approved supplementary adjustment addendum D - 6 December 2026

Recorded BEFORE model execution. Actual user authorization (English translation): notes/workflow/D_approval.json. This activates the optional adjustment in frozen plan v0.4 section 8. The base plan and original Autonomous frozen specification remain byte-identical. This addendum is Workflow-only and MUST NOT enter the original independent input package.

## Reason and timing

After B/C descriptive and sensitivity results were available, the user requested a supplementary association conditional on role and current-use frequency, not significance seeking. This is post-descriptive authorization, not a fully outcome-blind preregistration. Do not select or change the model according to observed direction/significance. Retain all outputs and do not replace B/C.

## Single model, coding and sample gate

Fit ONE unpenalized binary logistic maximum-likelihood model: explicit_distrust ~ approved professional-work-experience group + approved role group + current AI-use frequency, main effects only. No interactions, stepwise selection, alternative covariates, extra models, age or countries. Reference categories fixed before fitting: <5 (recorded 1-4), Full-stack developer, daily. Remaining labels and order follow approved mapping and use categories. Reference choice changes coefficient representation, not standardized estimands.

Use the exact frozen primary sample. Verify every required value and coding, all categories represented, no missing predictor/outcome and source hashes. No silent missing-row deletion. If the sample would change, stop and explain before fitting. Save before/after counts and design term names, rank, category counts and numerical condition diagnostics. Do not save respondent-level design matrices or predictions as release outputs.

Check complete and quasi-complete separation using feasibility linear programs on signed design rows, with all coefficient bounds unrestricted. Duplicate signed constraints may be compressed for diagnostics only, recording counts; no respondent is dropped from the model. If separation, deficient rank, warnings threatening fit validity or nonconvergence occurs, preserve evidence and stop for review instead of choosing another model/penalty.

Fit statsmodels Logit by Newton maximum likelihood with zero starting coefficients, maxiter=100, tolerance=1e-10, ordinary inverse-information covariance. Capture software versions, convergence, score norm, Hessian definiteness, fitted probability range, coefficient magnitudes and all warnings. No stochastic operation or seed is required. Save complete coefficient/SE/z/p/95% Wald intervals, odds ratios and covariance for audit; odds ratios are not percentage-point effects.

## Standardization and intervals fixed before fitting

For each approved experience group, replace ONLY the experience-group indicators for every frozen sample row, hold that row's observed role and frequency fixed, predict logistic probability and average equally over all frozen rows. All groups thus use the SAME joint empirical role-frequency distribution. These are sample-standardized associations, not causal interventions; the distribution of standardizing covariates is treated as fixed.

For standardized probability mu_g, compute gradient G_g = mean[p_i(g)(1-p_i(g)) X_i(g)]. Use the fitted model-based covariance V. Probability intervals use a logit-scale delta method: SE(logit(mu_g)) = sqrt(G_g V G_g')/[mu_g(1-mu_g)], followed by inverse-logit of logit(mu_g) +/- z_.975 SE. This keeps intervals within [0,1].

For contrast Delta=mu_10plus-mu_low, use gradient G_10plus-G_low, SE=sqrt(Gdiff V Gdiff'), and a two-sided normal 95% delta-method interval Delta +/- z_.975 SE, multiplied by 100 for percentage points. Account for covariance between the two standardized predictions; do not combine marginal SEs as if independent. No bootstrap, alternative interval search or extra hypothesis-test family.

Automated verification will check coding/design, score/information/covariance and delta arithmetic without fitting another model. Preserve successful checks and actual failures honestly. This is not human independent verification.

## Limits and stop

Conditional model-based uncertainty does not account for voluntary-survey selection, unknown inclusion probabilities, all missingness or model misspecification. General professional experience is not software-development tenure. Role is heterogeneous/self-reported and no validated task responsibility measure; residual unmeasured differences may remain. No causal/population/retention/payment/error-detection claims.

Stop after saving aggregate results/report/logs for report-chat review. Original Autonomous must finish its original frozen scope first; regression is not automatically a comparable independent-run task. No Autonomous assembly/launch, external upload, GitHub or Blackboard authorization. Human checks remain pending.
