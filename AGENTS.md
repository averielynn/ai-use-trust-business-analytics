# Individual AI Project rules

This directory is the standalone submission workspace for the 2025 Stack Overflow Developer Survey project. The parent Bike Sharing plan is a historical candidate. HoloTree and other parent projects are out of scope.

- Communicate with the user in Chinese. Write project documents, code comments and submission content in English.
- In this main project, read this file, plan.md, data/README.md, mistakes.md and notes/handoff.md before work. This list must NOT be copied into the isolated Autonomous package; use its sanitized required-read list instead.
- The user formally approved plan v0.4 and its confirmation table; scope is frozen. Approval/freeze and Excel preparation are authorized. Workflow A has now been separately authorized and completed; Workflow B, later analysis steps and Autonomous launch still require their own explicit execution authorization. Human verification is PENDING.
- Never modify existing data/raw/ files. Verify data/source_manifest.json hashes before reading analysis data. Preserve source evidence and original archives.
- After every filter, merge or drop, save before/after/excluded row counts and a reason. No undocumented exclusions or silent deduplication.
- Every reported number must trace to results/ and a numbered src/ producer. Keep full precision in machine-readable outputs.
- Log key prompts, actual model identifiers, outputs and analysis choices. Do not invent a hidden backend model/version or reconstruct approvals as contemporaneous events.
- Fix random seeds when applicable. Distinguish respondent associations from causal effects and do not generalize this voluntary sample to all developers.
- Use data/README.md and the archived 2025 instrument. Do not import older-year field names or multi-select assumptions.
- Never equate planned use with current use, favorable sentiment with trust, or neutral trust with distrust. Never fill missing WorkExp with zero.
- Keep Workflow and Autonomous code/logs/results separate. A rerun in the same context is not an independent session. Do not expose Workflow answers to the Autonomous session before its run.
- AI audit, automated checks and model replication are not human independent verification. Leave human verification pending until the user supplies evidence.
- Do not print or transmit raw respondent IDs, row-level profiles or open-text responses. Analyze only the required fields locally and expose aggregate diagnostics. Review privacy and course model permissions before any new hosted-model data transmission.
- Do not publish, push, change repository access or submit to Blackboard without explicit user authorization. Review data packaging/privacy/size before publication.
- Preserve genuine error evidence before correction; record unsuccessful and successful checks without manufacturing errors.
- Maintain notes/handoff.md for the report chat. Never write reflection claims about the user's own experience without their confirmation.

## User-authorized terminology correction, 2026-12-04

Use the title **AI Use and Trust Among Professional Developers: Differences by Professional Work Experience and Role**. Label WorkExp **Professional work experience (years)**. It is not software-development tenure, professional coding experience or developer seniority. Do not infer YearsCodePro from YearsCode, age, education or other proxies. Never impute missing WorkExp as zero or label bands Junior/Mid-level/Senior. Experience-trust direction is untested; no error-recognition ability is measured. Future Workflow and Autonomous runs must use the same approved corrected plan. The user has approved <5 / 5 to <10 / 10+ boundaries; use the frozen v0.4 definition and do not change them.

## 2026-12-05 clarification-only rules

All original and derived respondent-level data remain LOCAL, including selected/de-identified/compressed rows, private Excel files and Autonomous input packages. Submit only the fixed-version downloader, hashes, code, documentation and reviewed aggregate results/evidence, plus non-respondent official instrument/license material. Never publish a minimized respondent subset, use Git LFS/releases to upload response rows, or treat source license permission as a privacy override.

For Autonomous, follow notes/autonomous_input_allowlist.md and use notes/templates/autonomous_AGENTS.md as the replacement rule file. Only share frozen approved normative definitions and the same pinned local source data; analytical implementation must be independent. No main-project handoff, mistakes, history, reports, results/output, analysis code/tests or answer keys enter the independent inputs. Generate a sanitized spec rather than copying the full working plan/data dictionary. No independent package is assembled before formal user approval.

The report-chat review and these documentation clarifications are not formal user approval of the research plan. Main analysis and each Workflow step remain gated.

## Current actual approval and remaining gates

See notes/approvals/v0.4/approval_record.json for the actual user approval, exact pre-status-update approved-document hashes and authorization limits. Approved active plan/confirmation hashes are recorded there. Results-free normative Autonomous specifications and approved role mapping are frozen under autonomous_spec/v0.4/; the freeze receipt seals hashes without including previous results or expected sample counts. Do not edit frozen specifications or mappings; a change requires explicit user approval and a new version. Preparing a blank student evidence form does not complete verification. notes/workflow_A_proposal.md is a proposal only; do not execute it until the user approves A. No automatic later-step execution or publication.

## Current Workflow status - 5 December 2026

The user separately approved A according to notes/workflow_A_proposal.md, and A completed with source-aligned automated verification. Actual approval/execution are notes/workflow/A_approval.json and A_execution.json. B is NOT AUTHORIZED. Do not compute outcome proportions, contrasts, intervals or tests without the next actual authorization. Frozen local A data are hash-controlled and must not be edited in place. Earlier proposal/preparation flags are historical. Human verification is still PENDING; Autonomous, upload and submission remain unauthorized.

## CURRENT superseding execution status - Workflow B

The user explicitly authorized B; it is now completed and stopped for report-chat review. Earlier A-only/B-not-authorized statements above are historical. See notes/workflow/B_approval.json and B_execution.json. No roles, sensitivities, regression, Autonomous, upload or submission authorized. Human verification remains pending. Do not edit frozen plans/specifications/data/code.

## CURRENT superseding execution status - 6 December 2026

The user separately approved C, now completed/stopped for report-chat review. Earlier B-only/C-unapproved wording is historical. See notes/workflow/C_approval.json and C_execution.json. Roles/four sensitivities completed; Autonomous checklist/launch draft prepared only. No package assembly/launch, regression, extra tests/comparisons, GitHub or Blackboard authorization. Human verification pending. Frozen v0.4/spec/mapping/data and prior code/results remain unchanged.

## CURRENT superseding execution status - supplementary D

User activated optional v0.4 section8; one specified logit and empirical standardization completed/stopped for review. Actual approval/addendum: notes/workflow/D_approval.json and notes/plan_addendum_D.md; execution D_execution.json. Prior regression-not-authorized statements are historical. Original Autonomous frozen scope/spec and launch drafts unchanged; regression is not included in its original comparison. No extra models, Autonomous assembly/launch, uploads or submission authorized; human evidence pending. Preserve actual post-fit runtime warning evidence and scalar verification.

## CURRENT local Autonomous assembly status

User explicitly approved assembly of original frozen v0.4 local inputs only. Package assembled/validated at /private/tmp/so2025-autonomous-v04-20261206-run01; no chat launched or data uploaded. Actual approval/receipts in notes/autonomous_preparation/*run01*. Original spec unchanged; D/Workflow code/results/history excluded. Earlier no-assembly statuses are historical. Do not copy this main rule/handoff into independent inputs. Further execution requires fresh-chat user authorization; human verification pending.

## CURRENT cross-run audit status

User reported independent run completed and separately authorized read-only original-v0.4 A/B/C integrity/comparison. Completed/stopped for review; report workflow_vs_autonomous.md and results/comparison/. Earlier assembled-not-launched status describes the previous turn, not current history. No independent/original sealed files edited, no D comparison/new models/upload/submission. Disclose real spec/output/provenance gaps despite numerical agreement; human evidence pending.

## CURRENT post-audit supplementation status

User authorized dated aggregate supplements/error-analysis draft/release file and missing-material planning only, with no rerun. Completed by24/25/26. Original first Autonomous, frozen specs and Workflow/comparison seals unchanged. New tables are post-audit, not original run output. Human verification pending and personal reflection not authored. No new analysis/model, staging/ZIP, upload/submission authorization.
