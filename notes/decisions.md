# Analysis and execution choices

All choices below are agent proposals or intake implementation choices, not user-approved research decisions unless explicitly stated.

| Choice | Status | Reason / effect |
| --- | --- | --- |
| Stack Overflow Developer Survey 2025; one year; experience primary and roles supplementary | User authorized | Explicit latest request |
| Standalone individual-ai-project directory | Intake implementation | Isolate HoloTree and historical Bike Sharing files; no legacy originals moved/changed |
| Official pinned GitHub data and question-bank sources | Intake implementation | Reproducible source version; avoid third-party reposts |
| Git LFS media endpoint for data/schema/PDF | Intake implementation | Retrieve actual files rather than pointer text |
| Standard-library CSV audit with large-field parser limit | Intake implementation | Read source without modification; fix actual parser failure |
| No primary outcome-by-experience/role computation | Current scope gate | Await plan and major-step approval |
| MainBranch identity with three current-use AISelect categories | Proposed, unapproved | Clear current-use rule; excludes planning only |
| Broad development AI primary; current Writing code use sensitivity | Proposed, unapproved | Match AISelect wording while auditing narrower coding construct |
| No extra primary employment restriction | Proposed, unapproved | Professional identity differs from employment; restrict only in sensitivity |
| Positive valid WorkExp complete cases | Proposed, unapproved | Missing mixes zero and nonresponse; preserves interpretability with limited target |
| Prior four-band proposal | Superseded, never approved | Preserved in notes/history/20261204_scope_v0.1 |
| <5 / 5 to <10 / 10+ Professional work experience (years) | Candidate, unapproved | User suggested new boundaries; check availability before confirmation |
| Seven role labels plus other reported roles | Proposed, unapproved | Bounded supplementary scope; no role-by-outcome search or multi-membership |
| Uncompressed full raw export not staged for Git | Temporary publication safeguard | File size and non-analysis text/privacy require review; source stays locally intact |
| Disclosure of official-published-results exposure | Evidence integrity | Avoid claiming fully blind preregistration |

No merges, deduplication, imputation, sample reweighting, regressions or hypothesis tests have been executed. Provisional eligibility diagnostics and exclusions are explicitly logged in results/intake/provisional_row_flow.csv.

## Authorized terminology correction

The user fixed the title to *AI Use and Trust Among Professional Developers: Differences by Professional Work Experience and Role* and the WorkExp label to **Professional work experience (years)**. Official schema QID14 and PDF page 6 support the definition. No main analysis was run, no estimates changed, and no YearsCodePro proxy was created. Prior ambiguous developer-experience title is superseded; this is a pre-analysis construct clarification, not evidence of estimation bias.

## Candidate size review and final plan proposal, 2026-12-04

The user authorized only candidate band sizes/availability and final plan/Workflow preparation. src/06_check_band_availability.py counted three proposed bands and valid-answer availability, without counting trust-level categories, defining distrust or computing outcome rates/tests. Source hashes matched; final joint candidate eligibility matched prior intake. See results/intake/band_availability/.

Draft v0.3 recommends the three user-suggested bands without merger. The role mapping remains seven named single-select groups plus documented remaining roles; config/role_mapping.proposed.csv provides exact labels. No new role-outcome calculation was run.

To keep workload controlled, the v0.3 proposal retains only four core sensitivity checks (frequency, current writing-code use, WorkExp >60 and missing-trust bounds). Prior employment and highly-distrust-only extras are deferred, not silently run or selected by results. Optional adjustment remains outside default execution. These are agent recommendations requiring one-time user plan confirmation; no approval is recorded yet.

Repository policy is proposed in notes/repository_plan.md and notes/gitignore.proposed. No GitHub repo, remote, upload or ZIP exists. Full original responses and all local respondent-level derived data stay excluded even if compressed. Active .gitignore is unchanged pending the packaging decision. Excel human-check instructions are to be prepared after plan confirmation; no student check has been performed.

## 2026-12-05 - clarification-only response to review

The user's latest request authorizes documentation/ignore-policy clarification, not plan approval or analysis. Draft v0.4 preserves the v0.3 sample list, outcome coding, experience groups, exact role mapping, primary methods and four sensitivity checks. Section 2's stale employment sentence is marked non-default to match the existing default scope.

Exact incoming Autonomous paths are specified in notes/autonomous_input_allowlist.md; notes/templates/autonomous_AGENTS.md replaces the main project's mandatory reads. Share frozen approved normative definitions and identical local source data but independently implement analysis. Exclude original handoff/mistakes/history/report/result/analysis code, generated answer keys and inherited chat context. The input package is local-only and is not assembled yet.

All original and derived respondent-level data remain local; no subset/compression/LFS/release publication option is permitted under this plan. The active .gitignore and notes/gitignore.proposed are now synchronized as an authorized local safeguard, superseding the earlier unchanged-ignore status recorded above. No repository was initialized, staged, uploaded or submitted. notes/clarification_review_20261205.json records the unchanged core specification and effective ignore-rule checks. Formal user approval and all subsequent Workflow step approvals remain PENDING.

## 2026-12-05 - formal user approval, freeze and verification preparation

The user formally approved plan v0.4 and the matching confirmation. The actual message and limits are in notes/approvals/v0.4/approval_record.json. Scope, sample coding, bands, role pairs, methods and sensitivities are frozen. Exact approved pre-status-update documents are preserved; active copies changed only administrative approval wording. Frozen results-free Autonomous normative components and approved role mapping were created before any Workflow outcomes. No whole input package or launch occurred.

Excel guide and a truly blank evidence workbook were prepared after the freeze. No survey data were loaded into the template; student result/evidence/date/verdict fields remain empty. Official Microsoft documentation was checked for Mac Power Query, CSV import, structured references and UNIQUE. No actual Excel/student check was performed by the agent. Future headline recomputation is distinct from the three intake checks.

Workflow A is proposed in notes/workflow_A_proposal.md with exact operations, local-only data outputs, aggregate checks and a stop before B. It has not been executed or approved. No primary analysis, scope expansion, GitHub synchronization or submission occurred.

## 2026-12-05 - actual Workflow A authorization and execution

The user approved executing the concrete A proposal, not B or later steps. Actual quote/proposal/hash and limits are in notes/workflow/A_approval.json. The frozen v0.4 plan/confirmation/spec/mapping and original sources were checked before/after preparation. No scope or rule change.

Implementation choices: stream the local CSV, retain only necessary source fields, preserve source order/strings, write UTF-8/LF with deterministic gzip mtime=0, refuse overwriting frozen A outputs, and keep row-level data local. Code-writing availability is tri-state, preserving unanswered/conflict separately from explicit noncurrent. Primary and missingness-base datasets are separate. No merges, source deduplication, extra employment/age/geography filters, experience imputation or outcome aggregation.

Separate verifier 11 independently reconstructs eligible source membership and per-row expected coding without importing preparation helpers. This is source-aligned automated QA in the SAME chat context, not the independent Autonomous run or human verification. No new analyst decision was justified using an outcome result. The user must approve B before any distrust rate, group difference, interval/test or sensitivity effect. Old handoff states are clearly historical; the current handoff states A completed/B pending.

## Workflow B implementation choices within approved v0.4

No new filters: all frozen primary rows retained. Overall trust distribution uses the same primary complete-case denominator as grouped analysis. Pearson expected-count gate: all six >=5; only one test, correction=False. Wilson uses two-sided z=.975 normal quantile. Newcombe uses unpaired hybrid-score/root-sum-of-squares Wilson distances, no continuity correction. Do not substitute direct endpoint subtraction or missing-outcome bounds. Full precision CSV/JSON; rounded report; 0-100% interval chart axis. Standard Python CSV/gzip, SciPy 1.13.1 and Matplotlib 3.9.4. No stochastic operations. No role, sensitivity or model execution.

## Workflow C implementation choices within v0.4

Role presentation follows frozen named-group order, never outcome sorting; exact-label constituent counts preserved. Three restrictions applied independently to A primary data, never cumulatively; all before/after counts saved by band and overall. Current Writing code exact semicolon tokens reconstructed from all five task-status columns; conflict would stop, unknown excluded from strict sample but not called non-use. Fourth sensitivity reads frozen A valid-WorkExp missingness base, computes crossed-endpoint bounds and checks all four extreme assignments. No new hypothesis tests. Shared within-Workflow definitions independently checked by source reconstruction; this code must not enter Autonomous inputs. Autonomous preparation remains neutral templates/checklist only, with no assembly/launch.

## D supplement - approved before fit

See notes/plan_addendum_D.md for exact fixed specification/reference categories and empirical-standardization/delta interval definitions. One Logit MLE, no sample deletion or search. All standardizations average over the same empirical role-frequency profiles; contrast covariance uses shared beta covariance. Complete/quasi-separation feasibility checks are diagnostics, not alternative model fits. Actual post-fit matmul warnings triggered scalar raw-source verification without refit; all values matched. Exact warning backend cause unresolved. Original Autonomous spec remains unchanged; D excluded from its inputs and comparison scope.

## Original-scope local assembly decisions

Explicit file copies only, independent /private/tmp workspace outside B and ancestor project instructions. Frozen normative files copied byte-identically. Official YAML extracted as original bytes from pinned archive, only allowed members, no whole application ZIP. Source manifest is a package-specific subset with official URL/commit/member hashes, no analytical counts. Optional LFS pointers present, data-only downloader omitted because sources already local. requirements.txt contains original-scope ordinary dependency names/versions only, no code. Manifest does not self-hash; its hash stored in operator receipt. Read-only copied inputs, writable workspace for future new outputs, no symlinks/hidden state. Fresh-chat launch text is operator-side, not another incoming file. Current assembly is not launch/analysis or independent verification.

## Comparison audit rules, fixed before substantive interpretation

Read-only original-v0.4 A/B/C scope; D excluded. Capture original inventories and byte-exact code/logs/aggregate evidence before investigation. Check independent input_manifest against separately retained pre-run external digest and each assembled input against external hash; distinguish that from output-seal same-directory self-consistency. Full precision first: exact counts; float relative1e-12 plus absolute probability1e-12, pp/statistic1e-10, expected-count1e-8. Classify nonzero within-tolerance differences explicitly. Direct common sealed metrics separated from audit-derived/reconstruction checks. Source reconstruction verifies semantics, not unretained historical in-memory records. Qualitative coverage/provenance gaps preserved, no original repairs, no invented failures.

## Post-audit aggregate/documentation decisions

Reuse sealed Workflow C constituent counts (already audited), and regroup sealed Workflow B five-level counts; do not reparse respondent data, rerun Autonomous or relabel historical outputs. New per-row UTC/source/producer/non-original metadata, separate result directory and receipt. Preserve original gaps in error analysis. Final release inventory is explicit planning only with review statuses, hashes and excluded data; student evidence/reflection remain genuine missing inputs, not agent-authored claims.
