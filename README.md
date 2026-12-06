# AI Use and Trust Among Professional Developers

Business Analytics Individual AI Project, Bocconi University. Stack Overflow Developer Survey 2025.

## Submission guide

| Required item | File |
| --- | --- |
| Analysis and conclusions | [reports/analysis.md](reports/analysis.md) |
| Code | [src/workflow](src/workflow), [independent implementation](results/comparison/evidence/autonomous/src) |
| Error analysis | [reports/error_analysis.md](reports/error_analysis.md) |
| One-page reflection | [reports/reflection.pdf](reports/reflection.pdf) ([editable text](reports/reflection.md)) |
| Verification | [reports/verification_summary.md](reports/verification_summary.md), [recorded recalculation](results/verification/report_human_recalculation/report.md) |
| Workflow versus Autonomous audit | [reports/workflow_vs_autonomous.md](reports/workflow_vs_autonomous.md) |

## Main finding

Professional work-experience differences in explicit AI distrust are small, sensitive to the user definition, and weaker after adjustment for role and usage frequency. The study is observational and does not establish causality or population representativeness. Regression is supplementary and outside the original independent-run comparison.

## Project structure

- `src/workflow/`: sample preparation, main analysis, sensitivities, supplementary regression and numerical checks.
- `src/`: pinned acquisition, input preparation, comparison and post-audit table scripts. Authoring/migration scripts preserve history and are not statistical rerun steps.
- `results/workflow/`: original aggregate results and stage receipts for A/B/C/D.
- `results/comparison/`: numerical and qualitative differences plus sealed independent code, logs and outputs.
- `results/post_audit_supplement/`: dated additions; not represented as original missing outputs.
- `results/verification/`: recorded recalculation materials; file-generation metadata retains its original source.
- `reports/`: final narrative, one-page reflection and historical stage reports. `reports/editorial/` contains wording-edited copies; original B/C reports retain sealed bytes.
- `data/`: dictionary, source manifest and selected official non-respondent documentation. Response rows are excluded.
- `autonomous_spec/`, `config/`, `plan.md`, `AGENTS.md`, `notes/`: frozen definitions, mapping, approvals, prompts and process evidence. Historical pending/approval statements describe their recording time, not the current delivery state.

## Running and reviewing the code

Read [REPRODUCTION.md](REPRODUCTION.md) first. Original staged scripts deliberately validate hashes and refuse overwriting sealed outputs. Do not execute every numbered file blindly. Clean end-to-end rerunning of the complete staged workflow has not been validated; the original numerical checks and direct-source reconstruction are retained. The final package verifier can be run with `python3 verify_package.py` using only the standard library.

## Data and access

Original source: [Stack Overflow Developer Survey](https://github.com/StackExchange/Survey). See [DATA_LICENSE.md](DATA_LICENSE.md) and data/source_manifest.json. Original and derived respondent-level records, private workbooks, the full local independent input package, unrelated courses and credentials are excluded. The pinned downloader obtains official response data locally; it does not upload data. Upstream software licensing is distinct from survey database licensing.

One-page Reflection PDF was rendered and checked to preserve the author-approved text. Aggregate results, original code and scope are unchanged by release preparation. This repository and the separate submission ZIP carry the same reviewed payload; the ZIP excludes Git metadata. `release_manifest.json` lists payload hashes and excludes itself and the package verifier from self-hashing.
