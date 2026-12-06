# Autonomous independent-input contract - draft v0.4

**This is a specification for a future local input package. It is not a package already assembled, an independent run, or evidence of user plan approval.**

## Purpose and freeze point

Share the same pinned official source data and user-approved normative definitions/methods, while requiring independent implementation of the analysis. Freeze the results-free specification after formal user approval and before Workflow produces outcome results. Do not copy the full working project or its conversation into the independent session.

The sanitized `spec/analysis_spec.md` must preserve the approved sample, exact use/trust labels, experience bounds, role mapping, estimates/tests, missingness-bound formula, sensitivity checks, stopping rules and expected output **structure**. It must not include observed results, expected numerical answers/sample counts, direction cues, implementation code, bug fixes or report conclusions. Check it against the approved plan for normative equivalence before freezing. Use `spec/data_dictionary.md`, not the original mutable data/README.md, to carry only results-free field definitions, special codes, routing and known measurement limitations.

## Exact permitted incoming file paths

No directory wildcards are permitted. An incoming file must be on this list and on the sealed input manifest. Conditional optional files must be individually listed as present/absent in that manifest; no other files can be substituted.

| Exact relative path | Permitted contents / condition |
| --- | --- |
| AGENTS.md | Sanitized isolated rule file from notes/templates/autonomous_AGENTS.md; no main-project required reads |
| TASK.md | Neutral research question, execute approved spec independently, run-local output locations and completion/stopping contract; no result hints |
| requirements.txt | Approved dependency names/versions only, not analytical implementation |
| input_manifest.json | Hashes and exact incoming paths, spec version and source commits; no expected analysis numbers. It lists every other input and does not self-hash |
| spec/analysis_spec.md | Frozen approved normative specification stripped of project results/prose, code and numerical answer keys |
| spec/data_dictionary.md | Results-free selected-field definitions, labels, missing codes and routing |
| spec/role_mapping.csv | Exact user-approved single-select mapping; no counts or outcomes |
| spec/approval_record.json | Actual user approval date/version and approved-spec hash, with no prior-analysis narrative. Cannot exist as an approved record before user approval |
| data/source_manifest.json | Package-specific source URL/commit/SHA-256 records for allowed source files only, not the full project manifest with unused paths or analysis references |
| data/raw/results.csv | Original pinned response file, unchanged, LOCAL ONLY; never part of a submission or cloud-upload package |
| data/raw/schema.csv | Original pinned official schema |
| data/raw/survey.pdf | Original pinned official questionnaire |
| data/raw/results.csv.lfs-pointer.txt | Optional original official source-object integrity evidence |
| data/raw/schema.csv.lfs-pointer.txt | Optional original official schema-object integrity evidence |
| data/raw/survey.pdf.lfs-pointer.txt | Optional original official PDF-object integrity evidence |
| data/raw/data_ODbL_1.0.html | Original data license notice |
| data/raw/contents_DbCL_1.0.html | Original cell-contents license notice |
| data/raw/official_code_LICENSE.md | Original license for copied official instrument definitions, distinct from data license |
| data/instrument/MainBranch.yaml | Original bytes extracted directly from the pinned official question-bank archive |
| data/instrument/Employment.yaml | Original official definition; employment restriction remains non-default |
| data/instrument/WorkExp.yaml | Original official definition and validation |
| data/instrument/YearsCode.yaml | Original official definition to preserve construct distinction, not authorize a new analysis |
| data/instrument/DevType.yaml | Original official single-select role definition |
| data/instrument/AISelect.yaml | Original official actual-use options |
| data/instrument/AIAcc.yaml | Original official accuracy-trust options |
| data/instrument/AISent.yaml | Original official sentiment definition to prevent conflation |
| data/instrument/AITool.yaml | Original official task matrix for the coding-use sensitivity |
| data/instrument/survey.yaml | Original archived flow; no project-generated results or commentary |
| tools/download_sources.py | Optional data-only downloader/hash verifier for the same pinned files, with no analytic code, derived data or expected analytic counts. It may be shared because acquisition is not the independent analysis implementation |

The imported instrument source is archived official documentation, not proof of each respondent's executed route. Source response data already being present locally is the preferred launch state; optional acquisition is restricted to fixed official source URLs and hash validation.

## Explicitly forbidden incoming material

- Main-project `AGENTS.md` without sanitization, full `plan.md`, original mutable `data/README.md`, all handoff files, `mistakes.md`, `notes/history/`, reports, reflection drafts and audit discussions.
- All project `results/`, `outputs/` and figures, including intake/availability tables, expected sample counts, human verification answers and corrected answer keys.
- Workflow or prior-agent source code, tests, notebooks, analysis helper libraries, cleaned/derived respondent tables, cached model objects or function implementations. Do not import the numbered intake scripts as analytical helpers.
- Prompt/chat transcripts, another chat's retrieval summary or inherited/forked context, prior interpretations, error/fix records or anticipated effect directions.
- `.git/`, git history, editor state, hidden caches, symlinks, parent-folder references, unrelated course files and any path outside the exact allowlist.
- Full question-bank source ZIP or application code is not included; extract only the exact official YAML definitions listed above. This avoids transferring unrelated executable source.

The raw source path `data/raw/results.csv` is the explicit local-data exception to the word "results"; it is not a Workflow result. No `results/` directory is pre-populated.

## Mandatory reads and execution boundaries

The isolated AGENTS.md requires only its own AGENTS.md, TASK.md, spec/analysis_spec.md, spec/data_dictionary.md, spec/role_mapping.csv, spec/approval_record.json, input_manifest.json and data/source_manifest.json. Read the allowlisted official questionnaire/schema definitions as needed. Do not require the main project's handoff, mistakes or history. Create new `notes/run_log.json`, `notes/choices.md`, `notes/mistakes.md`, `notes/handoff.md`, `src/` and `results/` inside the isolated run, initially absent/empty. These are new outputs, not additional incoming files.

Do not open original project folders, other chats, published result narratives or previous code. Do not browse official result pages to obtain answers. If input is missing/contradictory or a method requires an unapproved deviation, stop and request the missing allowlisted input/clarification; do not repair the gap by searching outside the package.

Use a truly fresh conversation with the local isolated directory as its workspace and no full-project attachment. A suggested local location is `/private/tmp/so2025-autonomous-<run-id>/`, outside B and its ancestor project instructions. Keep this package local and preserve it locally as needed; a temporary directory is not a durable archive. Directory separation/instructions are contamination controls, not a claim of OS-enforced access isolation.

## Assembly and comparison gates

1. Formal user approval must exist. Verify the normative spec and role mapping against it; sanitize documents before freezing.
2. Materialize only allowlisted files using explicit paths, no directory-recursive copy. Reject symlinks, traversal/absolute destinations and any extra incoming file. Preserve source bytes and source hashes.
3. Check required inputs and approval metadata; create the input manifest. Freeze spec and input hashes before launch. The launch message references only these files and does not quote Workflow findings or the parent handoff.
4. The new session independently writes and executes its own analysis under the approved scope. It logs discretionary choices but does not change the question, approved coding or method silently.
5. Seal the independent session's code/log/output hashes and completion state before cross-run comparison. Transfer only reviewed aggregate outputs, independent code and sanitized process logs to the main project's Autonomous result area for later audit. Respondent-level intermediates remain local.
6. If contamination occurs, record what was exposed and when. Do not present that run as clean independent evidence; decide on a fresh isolated rerun before claiming comparability.

No input package has been assembled and no new session launched as part of this clarification task.
