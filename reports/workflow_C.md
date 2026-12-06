# Workflow C: supplementary roles and four fixed sensitivities

Status: completed, stopped for report-chat review. User approval: notes/workflow/C_approval.json. Frozen v0.4/data/mapping unchanged. Numerical producer: src/workflow/14_roles_sensitivities.py; all numbers below come from results/workflow/C/ CSV/JSON. Full precision is retained there. No role tests, new significance tests, regression, country comparisons or outcome-driven groups.

## Single-select role descriptions

Same primary complete-case sample as B. Each response contributes to exactly one mapped role. Original-label constituent counts are in role_constituent_counts.csv. Other reported roles is a heterogeneous residual, not a coherent profession. Missing roles must not become Other (none found here). This fixed presentation order is not a ranking. Role describes the current job or most of the past year, not validated task responsibility.

| Role | Distrust numerator | Denominator | Distrust % | 95% Wilson CI % |
| --- | ---: | ---: | ---: | --- |
| Full-stack developer | 2,794 | 7,340 | 38.07 | 36.96 to 39.18 |
| Back-end developer | 1,542 | 3,795 | 40.63 | 39.08 to 42.20 |
| Front-end developer | 367 | 1,152 | 31.86 | 29.23 to 34.60 |
| Architect | 545 | 1,470 | 37.07 | 34.64 to 39.57 |
| AI/ML engineer | 97 | 362 | 26.80 | 22.49 to 31.58 |
| Data engineer | 144 | 423 | 34.04 | 29.69 to 38.68 |
| Engineering manager | 175 | 501 | 34.93 | 30.88 to 39.21 |
| Other reported roles | 2,052 | 5,242 | 39.15 | 37.83 to 40.47 |

## Sensitivities 1-3: experience estimates

Each restriction is applied independently to the SAME frozen primary sample, not cumulatively. Wilson/Newcombe intervals are conditional summaries; no new tests are conducted.

| Restriction | Professional work experience (years) | Distrust n / denominator | Distrust % | Wilson 95% CI % |
| --- | --- | ---: | ---: | --- |
| daily_weekly | <5 (recorded 1-4) | 1177 / 3619 | 32.52 | 31.02 to 34.07 |
| daily_weekly | 5 to <10 | 1259 / 3926 | 32.07 | 30.63 to 33.55 |
| daily_weekly | 10+ | 3183 / 9549 | 33.33 | 32.39 to 34.29 |
| current_writing_code | <5 (recorded 1-4) | 668 / 2249 | 29.70 | 27.85 to 31.62 |
| current_writing_code | 5 to <10 | 820 / 2562 | 32.01 | 30.23 to 33.84 |
| current_writing_code | 10+ | 2008 / 6313 | 31.81 | 30.67 to 32.97 |
| WorkExp_le_60 | <5 (recorded 1-4) | 1523 / 4146 | 36.73 | 35.28 to 38.21 |
| WorkExp_le_60 | 5 to <10 | 1759 / 4688 | 37.52 | 36.15 to 38.92 |
| WorkExp_le_60 | 10+ | 4433 / 11447 | 38.73 | 37.84 to 39.62 |

| Restriction | 10+ minus <5 (pp) | 95% Newcombe interval (pp) |
| --- | ---: | --- |
| daily_weekly | 0.810537 | -0.996460 to 2.593091 |
| current_writing_code | 2.105292 | -0.127931 to 4.290889 |
| WorkExp_le_60 | 1.992102 | 0.266713 to 3.700440 |

Row counts before/after/excluded for every restriction and band are in row_flow.csv. Daily/weekly excludes infrequent use and changes the target population. Current Writing code matches complete semicolon-delimited tokens in current task columns; planning does not qualify. Unknown task answers are not proof of non-use. No task-status conflicts were found; if they had been found the analysis would have stopped for review. The >60 sensitivity changes only the sensitivity denominator; original records and primary estimates remain unchanged.

Current Writing code selection diagnostics (primary sample): {"included_current": 11124, "excluded_recorded_noncurrent": 7645, "excluded_unknown": 1516}.

## Sensitivity 4: missing AIAcc worst-case bounds

Base: current professional users with valid recorded WorkExp, retaining missing AIAcc. D = observed distrust; V = five valid scale answers; M = missing answers. L=D/(V+M), U=(D+M)/(V+M). These bounds assign missing outcomes, not experience, and do not assume missing-at-random.

| Professional work experience (years) | D | V | M | V+M | AIAcc missing % | Distrust bounds % |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| <5 (recorded 1-4) | 1523 | 4146 | 84 | 4230 | 1.99 | 36.004728 to 37.990544 |
| 5 to <10 | 1759 | 4688 | 61 | 4749 | 1.28 | 37.039377 to 38.323858 |
| 10+ | 4434 | 11451 | 82 | 11533 | 0.71 | 38.446198 to 39.157201 |

Extreme-group difference bounds: **[0.455654, 3.152473] percentage points**, using [L_high-U_low, U_high-L_low]. Checked against all four corner assignments. These are **not confidence intervals**, do not quantify sampling uncertainty, and do not solve missing WorkExp, measurement error or voluntary-response selection.

## Interpretation limits and stop

All planned results are retained regardless of direction or intervals. No significance-threshold-based selection is used. WorkExp means **Professional work experience (years)**, not software-development tenure; <5 is recorded 1-4. Professional identity does not make all past jobs software development. Neutral is not distrust; the complement is not equivalent to trust. Optional unanswered tasks can change the strict coding-use sample. Role compositions, age, tasks and organizational environment may relate to the associations. No causal, population-representativeness, superior error-detection, retention or payment claims follow.

All raw/derived respondent files remain local; only aggregates were exported. Automated checks are not independent student verification. Human Excel evidence remains pending. Autonomous checklist and neutral launch drafts are preparation only, not an assembled package or a launched independent session. No Workflow code/results/report/handoff may be supplied as independent inputs. Regression, extra analysis, Autonomous launch, GitHub upload and Blackboard submission remain unauthorized. Stop for report-chat review.
