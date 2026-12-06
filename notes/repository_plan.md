# Standalone repository and publication proposal

**Status: the local-only respondent-data policy is user-authorized. Repository packaging/synchronization remain subject to review. No GitHub repository, remote, upload, publication or submission has been created.**

Suggested repository name: `bocconi-ai-trust-so2025` (user can choose another).

Only `/Users/averieeee/Documents/ChatGPT/B/individual-ai-project` is the project source boundary. Do not initialize, stage, upload or ZIP the parent B directory. Its HoloTree, Bike Sharing, slide/video and other course content are excluded. Because B already has a Git repository, do not use parent-repository `git add .`; prepare a separate clean staging directory from an explicit file allowlist before any new Git repository initialization.

## Proposed submission contents

| Path | Contents | Current state / release condition |
| --- | --- | --- |
| README.md | Question, folder map, results/evidence locations, reproduction commands and limits | Draft; finish after analysis |
| AGENTS.md, plan.md | Corrected rules and user-approved frozen plan | Rules and v0.4 plan approved/frozen; executions separately gated |
| requirements*.txt | Actual tested runtime dependencies with versions | Intake versions saved; add analysis dependencies when used |
| config/role_mapping.csv | Approved exact single-select role-to-display mapping | Frozen identical copy in autonomous_spec/v0.4/spec/; no outcomes |
| data/README.md, data/source_manifest.json | Dictionary, source/version/hash and license records | Present; immutable-source hashes retained |
| data/raw/schema.csv, survey.pdf, question_bank_source.zip | Official non-respondent question/schema and archived instrument code | Include only source documents; no response rows. The questionnaire-source ZIP is not a compressed response-data file |
| data/raw/*lfs-pointer.txt and original license/methodology notices | Small official integrity, attribution and provenance evidence | Include reviewed named files only |
| src/ | Numbered intake/analysis producers, separated Workflow/Autonomous implementations, later verification/packaging code | Intake only so far; main code not written/executed |
| results/intake/ | Aggregate audit/availability and source evidence | Present; use explicit allowlist to omit large/redundant previews if not useful |
| results/workflow/, autonomous/ | Aggregate tables/figures and machine-readable summaries for each run | Pending; no respondent-level data |
| results/verification/ | Automated receipts and redacted/aggregate student evidence | Pending; private working workbooks excluded |
| reports/analysis.md | Main analysis and limitations | Pending |
| reports/error_analysis.md | Separate true-error analysis, locations, checks and impact | Pending; based on mistakes.md and actual evidence |
| reports/reflection.md or reflection.pdf | One-page reflection | Pending; user must confirm personal judgments |
| mistakes.md, notes/ | Actual prompt/choice/approval/run records and report handoff | Present in part; privacy review before inclusion |
| notes/history/ | Clearly marked superseded draft plans needed for revision provenance | Optional selected history only; never HoloTree/parent documents |
| DATA_LICENSE.md | Data attribution and distinct ODbL/DbCL terms; distinguish original code from third-party code | Prepare before release |

Empty pending folders are not deliverables. Do not describe a proposed README/report/check as complete.

## Large-file and respondent-data policy

The full raw results.csv is 140,893,245 bytes according to data/source_manifest.json. Keep it unchanged locally, excluded from repository and ZIP. Compressing the complete file does not solve the user's privacy restriction, so do not upload it as ZIP/GZIP, Git LFS or a release attachment either. No signed/API-authenticated download URLs, credentials or keys go into code or notes.

Reproducibility uses the official pinned downloader, original SHA-256, questionnaire/schema and aggregate outputs. A reviewer can download the original official data locally and execute the same scripts. Human Excel verification uses that original file locally; its working workbook may contain source rows and must stay outside the release. Publish only aggregate calculation sheets or redacted screenshots/formula records after checking they reveal no row-level profiles, identifiers or open text.

Exclude ALL original and derived respondent-level files, including selected-column, de-identified/rekeyed and compressed versions. No respondent-subset publication option remains in this plan. This also excludes full or partial local Autonomous input packages, source-row Excel workbooks and respondent-level intermediates. Submit only the fixed-version official downloader, SHA-256/version records, code, data documentation and reviewed aggregate results/verification evidence, plus non-respondent official questionnaire/schema/license material. Source license permission is not a blanket privacy clearance or model-processing permission.

Data attribution: Stack Overflow Developer Survey 2025, Stack Exchange, Inc. Keep applicable ODbL/DbCL notices and source hashes. Original project code and third-party data/instrument licenses must not be conflated.

## Proposed ignore rules

The policy template is notes/gitignore.proposed and the same rules are installed in the active .gitignore as a local safeguard. It excludes response/local row data, local independent-input packages, secret files, private human working files, environments/caches and build archives, with a named allowlist for safe official non-respondent documentation. This is not proof that a release-content review has passed.

The active .gitignore was synchronized on 5 December 2026 under the user-authorized local-only policy. This does not approve the research plan, initialize a Git repository, authorize staging or permit publication. Before any release, audit tracked/staged files and use the explicit release allowlist. Git ignore alone does not remove tracked secrets or prevent the mixed parent directory from being packaged.

## Final review and synchronization sequence

1. Complete approved analysis, actual independent-run comparison and student verification evidence; write final English reports.
2. Build a clean release tree from this project's explicit file allowlist. Exclude all raw response/derived row-level files, private Excel files, credentials, parent files and previous ZIPs.
3. Validate source instructions, rerun reproduction from clean local source acquisition where feasible, check report-number provenance and scan filenames/content for unintended data/secret disclosure. A secret-pattern scan is not sufficient privacy clearance by itself.
4. Generate a file manifest with SHA-256 for the release tree. Prepare the ZIP from that same tree with an identical file set and hashes. Do not recursively include the ZIP in itself. The local archive staging/output directory is excluded from Git.
5. Give the user the release tree/file list, reports, privacy/size/reproducibility check results and same-version ZIP to review.
6. Only after explicit authorization create/connect/synchronize the independent GitHub repository with the chosen visibility. Do not change access or submit to Blackboard automatically.

## Submission versus independent-input packages

These are different allowlists. The final submission can include reviewed aggregate Workflow/Autonomous results, independent code and sanitized audit/report records. The future local Autonomous INPUT package must exclude those results, code, reports, handoff, mistakes and history, using notes/autonomous_input_allowlist.md instead. It shares only frozen approved normative specifications, source data/instrument definitions and provenance. Any local package containing source responses stays out of GitHub and the submission ZIP.

## Current planning pointer - post-audit

Earlier intake-only/pending-main-analysis states above are HISTORICAL. The current proposed file structure and exact candidates are notes/final_repository_plan.md and final_repository_file_inventory.csv; true gaps are missing_materials.csv. No release tree/ZIP/GitHub/Blackboard action performed. This proposal is not final privacy approval. Original sealed run artifacts remain unchanged; new post-audit tables/draft error analysis are separately labeled.
