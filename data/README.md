# Data dictionary and source handling

## Source and immutability

Use the official Stack Overflow Developer Survey 2025 archive only. Official landing page: https://survey.stackoverflow.co/2025/. Repository: https://github.com/StackExchange/Survey.

`source_manifest.json` records requested/resolved URLs, acquisition timestamps, SHA-256 hashes, bytes and pinned Git commits for every downloaded source. `raw/results.csv`, `raw/schema.csv`, `raw/survey.pdf`, `raw/question_bank_source.zip` and the downloaded license/methodology notices are immutable. Never rewrite, normalize, rename in place or deduplicate them.

`src/00_acquire.py` resolves Git LFS content through the official media endpoint rather than mistaking a small LFS pointer for the CSV or PDF. The official main-branch snapshot and questionnaire branch have separate pinned commits. The requested questionnaire branch redirected to `releases/2025-questions`; both names and the commit are recorded. The imported question bank is an official archival representation, not an individual respondent's execution log.

The data file contains 49,191 response rows and 172 columns. These are counts from `results/intake/audit_summary.json`, produced by `src/01_audit_sources.py`. Official methodology reports 49,009 responses, a discrepancy of 182. No inferred exclusion rule has been applied. Do not equate public-site denominators with this project's sample.

## Focused variables

| Field | Meaning and unit | Coding / missingness / permitted use |
| --- | --- | --- |
| ResponseId | Anonymous source response index | Local uniqueness check only. No predictive role or public row-level export. No blank or duplicated IDs were found by the intake script. |
| MainBranch | Self-description of relationship to coding | Single-select. Proposed professional identity is the exact label `I am a developer by profession`. It does not by itself prove current paid employment. |
| AISelect | Current use of AI tools in the development process | Single-select: daily, weekly, monthly/infrequently, plan to soon, do not plan. Only the three `Yes` labels count as current use. Missing is not non-use. Not restricted to generating code. |
| AIAcc | Trust in accuracy of AI-tool output in development workflow | Single-select five-level scale. `Somewhat distrust` and `Highly distrust` are explicit distrust. Neutral remains distinct. Missing stays missing. |
| AISent | Favorability toward AI tools in workflow | A different construct from accuracy trust. Six options including indifferent and unsure. Used to check conceptual distinctions, not substitute for AIAcc. |
| WorkExp | **Professional work experience (years)**, rounded to whole years | Optional numeric entry. Instrument validation 1-100. Respondents with answer zero are instructed to leave blank. Missing therefore mixes possible zero experience and nonresponse. Not specifically professional coding years. |
| YearsCode | Years coding including education, rounded to whole years | Optional numeric entry. Not WorkExp and not YearsCodePro. Available for context only; not a planned substitute analysis. |
| DevType | Current job or job held for most of the past year | **Single-select in 2025**, not multi-select. Preserve exact labels and avoid parsing role lists from older years. The public file retains a bounded Other label, not a model-readable job-description write-in. |
| Employment | Primary current employment status | Single-select; employed, independent/freelancer/self-employed, not employed, student, retired, prefer not to say. **Non-default extension only**: employment restriction is excluded from the four core sensitivity analyses and needs a separate scope proposal and user approval. |
| Age | Age band | Used only to inspect the methodological qualification discrepancy; not a primary predictor or requested age comparison. No under-18 label was observed by the intake audit. |
| AIToolCurrently mostly AI | Workflow tasks reported as currently mostly AI | Matrix exported into a semicolon-delimited list of task labels. Exact `Writing code` token can identify stricter current code-writing use. |
| AIToolCurrently partially AI | Workflow tasks reported as currently partially AI | Same format. Union of the two current-use columns, deduplicated **within response**, can identify code-writing use without counting a respondent twice. |
| Other AITool-prefixed columns | Planned or no-planned use for workflow tasks | Not evidence of current task use. Keep separate from the two current-use columns. |

Missing values are literal `NA` or empty strings at CSV-read time. Inspect before retyping. No sentinel is recoded as zero. Intake found no unexpected nonmissing AISelect/AIAcc labels or semicolons in DevType. This does not establish that all self-reports are substantively true.

Full schema evidence for the selected variables is `results/intake/relevant_schema.csv`. Exact question-bank definitions and flow are preserved in `results/intake/instrument_evidence.json` with archive-member hashes. The entire original schema and questionnaire remain in raw/.

## Routing and requiredness

- The archived flow shows AISelect followed by AISent, AIAcc and AIComplex without an AISelect-based branch. Current use must therefore be explicitly filtered.
- AISelect and AIAcc are optional. Missing answers may reflect nonresponse or not reaching that part of the survey; they cannot be confidently assigned one reason from the public CSV.
- The archived flow shows WorkExp and DevType without an employment gate. WorkExp is optional; the imported DevType definition is required. Observed availability is still verified from the actual data rather than assumed from requiredness.
- EmploymentAddl, unlike Employment and DevType, is multi-select and is conditionally shown when Employment is not prefer-not-to-say. It is not part of the primary analysis.
- AITool is a single choice per task in a matrix; its exported columns contain multiple task tokens. Do not confuse this representation with multi-select DevType.
- The PDF print preview is dated 31 July 2025, after fieldwork. PDF wording and the imported source agree for the study's key constructs, but the archival flow is not proof of exactly what each individual respondent saw.

Relevant PDF pages: 3 (professional identity), 4 (anonymized public-data consent), 6 (WorkExp), 9-10 (YearsCode and role options), 48-49 (AI use, sentiment and accuracy trust), 50 (workflow tasks). The extraction/render producer is `src/02_inspect_questionnaire.py`.

## Privacy and redistribution

The publisher describes this as an anonymized public response file, with identifying answers removed. Nevertheless, the full export contains unneeded write-in and demographic fields. Intake code parses the local file but prints/exports only aggregate diagnostics and bounded instrument labels. Do not send free text, respondent IDs, row-level profiles or the complete file to another hosted model.

No blanket full-data privacy/model-processing clearance has been claimed. The original source responses and ALL respondent-level derivatives remain LOCAL, including selected-column/de-identified/rekeyed/compressed data, private Excel workbooks and Autonomous input packages. Do not publish a minimized respondent subset, raw-data archive, Git LFS object or release attachment. Submission contents are the fixed-version downloader, source hashes, code, data documentation, non-respondent official instrument/license material and reviewed aggregate results/evidence. Reproduce using each reviewer's local official download. The active .gitignore excludes response data and local row-level files; an explicit release allowlist and content review are still required. Preserve source originals unchanged. The source CSV also exceeds GitHub's regular 100 MiB file limit, but compression does not override the local-only policy. Official GitHub limit: https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github.

Data attribution: **Stack Overflow Developer Survey 2025, Stack Exchange, Inc.** Database license: ODbL 1.0; individual cell contents: DbCL 1.0. Preserve notices, attribution and applicable adapted-database terms. The repository code's Apache 2.0 license does not replace these data terms. Original license HTML and the official README license section are retained in raw/.

## Authorized construct clarification (4 December 2026)

MainBranch professional-developer identity does not make all past work software development. WorkExp mixes potentially different professional histories and cannot separate them. Do not create YearsCodePro from YearsCode, age or education. Source locations: raw/schema.csv, QID14 / qname WorkExp; raw/survey.pdf page 6; official source archive member questions/education-career/WorkExp.yaml. YearsCode's separate wording is in schema QID13 and PDF page 9. See results/intake/scope_revision_audit.json for exact source/member/hash evidence. Use the corrected label on every future table/axis.

## Isolated Autonomous dictionary

Do not copy this full working dictionary to the independent input package: it contains project diagnostics and may later include findings. After formal approval, freeze a results-free spec/data_dictionary.md with only the exact approved field meanings, labels, units, special codes, routing and measurement limitations, checked against this dictionary and the original questionnaire. The exact incoming allowlist is notes/autonomous_input_allowlist.md. Share the same local official raw responses, but no derived sample or analytic implementation.

## Workflow A local derivatives (completed, outcome analysis not started)

Producers src/workflow/10_prepare_sample.py and 11_verify_sample.py created/verified data/derived/workflow/primary_sample.csv.gz and missingness_base.csv.gz. Exact retained source/derived columns, serialization and hashes are in the LOCAL provenance.json and results/workflow/A_manifest.json. Raw files remain unchanged. The primary file applies all approved filters; the base retains missing AIAcc among current professionals with valid recorded WorkExp. No YearsCode/age/employment proxy or extra sample restriction is present.

AIAcc_valid/AIAcc_missing, WorkExp_integer, the approved professional-work-experience band, exact single-select role_group/role_missing and explicit_distrust are row-level local coding fields. explicit_distrust has not been summed/tabulated in A. writing_code_current is tri-state: 1=current exact Writing code token, 0=one explicit recorded noncurrent status, blank=unanswered/conflict. Task conflicts/missingness and WorkExp_gt_60 are separate flags, not primary exclusions. All original selected strings are preserved in separate source columns.

Only aggregate sample/availability/integrity evidence is available in results/workflow/. The derivative data, including the selected fields, IDs and compressed files, remain local and excluded from every publication/submission package. Future stages must verify frozen hashes rather than edit these files in place. Workflow B and the four sensitivity estimates are not executed or authorized yet.

## Current stage update - B completed

The earlier A-only/no-outcomes status above is historical. B read the exact frozen primary sample without exclusions, computed approved aggregate trust distributions and experience estimates/tests only, and stored results/workflow/B/. No raw/derived respondent files were modified or released. See notes/workflow/B_execution.json. Roles/sensitivities remain unexecuted; human checks pending.

## Stage C update - 6 December 2026

C read frozen primary/base files unchanged. Role descriptions and four pre-specified sensitivities are now aggregate outputs in results/workflow/C/. Current Writing code unknown (task-specific unanswered) differs from an entirely unanswered matrix; neither proves non-use. Missing-AIAcc bounds retain valid WorkExp and are not confidence intervals. No new respondent-level data exports. Earlier not-yet-executed sensitivity statements describe historical status; current evidence is notes/workflow/C_execution.json.

## Supplementary adjustment D - current stage

User separately activated optional adjustment, documented before fit in notes/plan_addendum_D.md; base plan/spec unchanged. Exact A primary sample used with no row deletion, unchanged categorical experience/role/current-use definitions. No respondent-level predictions or model matrix exported. Aggregate coefficients/covariance/margins/diagnostics in results/workflow/D/. Original Autonomous uses the original frozen scope without D.
