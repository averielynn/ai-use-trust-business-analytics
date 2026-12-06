# Isolated Autonomous run rules - template

Use this as the isolated package's AGENTS.md only after formal user approval and input-package validation. This template itself is not approval. Do not copy the main project's AGENTS.md or its required-read list into this workspace.

## Required reads

Read only these run-local inputs before analysis:

1. AGENTS.md
2. TASK.md
3. spec/analysis_spec.md
4. spec/data_dictionary.md
5. spec/role_mapping.csv
6. spec/approval_record.json
7. input_manifest.json
8. data/source_manifest.json

Then read only the source/schema/questionnaire/instrument files individually listed in input_manifest.json as needed. If approval/spec/input hashes are missing or inconsistent, stop. Do not ask for or retrieve main-project handoff, mistakes, history, reports, output, numerical answer keys, previous code or other chat context.

## Scope and implementation

- Communicate in Chinese; code comments, logs and submission artifacts use English.
- Answer the approved question using the exact frozen sample, current-use/trust coding, Professional work experience (years) bands, single-select role mapping, estimates/tests and sensitivity definitions in spec/analysis_spec.md.
- Independently author all analytic code and checks. Do not copy or import Workflow/intake analysis code, tests, helper implementations, notebooks or derived respondent data. Shared approved data/specification and ordinary third-party libraries are permitted; a data-only pinned downloader is not an analytical implementation.
- Never modify source files. Verify input/source hashes before processing. Record before/after/excluded row counts and reasons for every filter, merge or drop.
- Do not infer YearsCodePro, impute missing WorkExp as zero, conflate planned with current use or neutral with distrust, or assume a result direction.
- The approved specification constrains this Autonomous run; unapproved deviations require a stop/clarification. Autonomous does not mean changing the research question or method.

## Isolation

- Do not access any original project/parent folder, other chat, prior result, published result narrative, handoff, mistakes/history or implementation outside this local package.
- No result-site browsing or broad web searches. If source download is necessary, use only fixed official source URLs in the source manifest and validate hashes.
- If a needed input is absent, request that exact allowlisted item. Never inspect a sibling project or prior analysis to fill the gap.
- Record any accidental prior-result exposure immediately and stop claiming clean independence. Do not hide contamination.

## New run-local outputs

- Create new numbered src/ scripts and results/ aggregate tables/figures. Every reported number must name its generated file and producing script.
- Create new notes/run_log.json, notes/choices.md, notes/mistakes.md and notes/handoff.md. They start empty and record this run only; they are not permission to read similarly named main-project files.
- Record prompts, exact available model identifier/version, tool calls, choices and outputs. Do not invent a hidden model version or human approval. Fix seeds for stochastic operations.
- Preserve true error evidence and successful checks. Automated checks and independent AI replication are not human independent verification.
- Primary Wilson/Newcombe confidence intervals must remain distinct from missing-AIAcc worst-case identification bounds. For 10+ minus <5, bounds are [L_high - U_low, U_high - L_low]; they are not confidence intervals and do not resolve missing WorkExp.
- All raw and respondent-level data/intermediates remain LOCAL. Only reviewed aggregates, code, documentation and sanitized logs can leave this workspace for later submission preparation. No keys, identifiers, open text, private working workbooks or full/selected/compressed respondent datasets are uploaded.
- Make no causal, population-representativeness, retention/payment or error-detection-ability claims from this survey.
- Do not create/push a GitHub repository, change access or submit to Blackboard.

Before seeing Workflow results, finalize and seal this run's code/log/aggregate output hashes and state any unresolved issue. Comparison happens only after that seal. This is an independent AI implementation, not a student-performed verification.
