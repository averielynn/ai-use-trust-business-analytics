# Reproduction and evidence review

## Verify the submitted payload

Run `python3 verify_package.py` from the repository root. This checks every payload hash listed in release_manifest.json without accessing response data, the network or numerical packages. It does not claim statistical replication.

## Obtain official data locally

The response CSV is deliberately omitted. The authoritative pins/URLs and expected SHA-256 values are in data/source_manifest.json. In a separate local working copy, use src/00_acquire.py to obtain sources into an EMPTY data/raw directory. It intentionally refuses overwrite and writes a new acquisition receipt. Keep the submitted manifest as the expected source-identity record; acquisition time/resolved URL metadata can differ. The submitted schema/questionnaire/license documents should be preserved separately before acquisition rather than overwritten.

## Understand original execution order

Install numerical dependencies from requirements-workflow.txt and requirements-adjustment.txt in a local virtual environment. PDF intake uses requirements-intake.txt; reflection rendering optionally uses requirements-report.txt. Original stage environment details and commands are in notes/workflow and results/workflow/D/methods.json.

1. Source intake: src/01_audit_sources.py, 02_inspect_questionnaire.py, 03_verify_intake.py and 06_check_band_availability.py.
2. A: src/workflow/10_prepare_sample.py and 11_verify_sample.py.
3. B: src/workflow/12_main_estimates.py and 13_finalize_B_review.py.
4. C: src/workflow/14_roles_sensitivities.py and 15_verify_C_from_source.py.
5. D: src/workflow/16_adjusted_logistic.py, 17_verify_adjustment_scalar.py and 18_finalize_D_review.py; supplementary, not independently replicated.
6. Cross-run audit: src/21–23; post-audit tables: src/24.

These are the ORIGINAL evidence-producing scripts, not a fully portable single-command pipeline. Their approval/source/output hashes bind the original run; provenance with new timestamps requires new receipts. Derived local sample files must be rebuilt, not uploaded. Existing outputs must be preserved: never remove or overwrite original seals to force a rerun. Runtime script paths use the project root inferred from __file__, while historical record text may contain the original local directory.

The independent implementation is preserved under results/comparison/evidence/autonomous/src/. Its original source-data input package is not distributed; reconstruct only the allowlisted inputs using autonomous_spec/v0.4 and notes/autonomous_input_allowlist.md if doing a separate replication. Original external input receipts and code/output hashes are retained for audit. Never treat a new run as the historical one.

No new participant-level files should be committed or added to submission archives. Numeric artifacts are attributable to numbered scripts. Post-audit presentation tables are labeled separately. Current package verification and original statistical checks have different scopes.
