# Workflow A: sample preparation and integrity report

**Status: completed; stopped before Workflow B. No outcome summaries, proportions, group differences, intervals, tests or models were calculated.**

Plan v0.4 was followed without modification. Actual separate A approval is recorded in notes/workflow/A_approval.json, with the exact proposal snapshot/hash. Execution events and completion are in notes/workflow/A_events.jsonl and A_execution.json. Approval-record timestamps are recording times, not asserted exact message-send times.

## Sample flow

| Primary restriction | Rows remaining |
| --- | ---: |
| Original source responses | 49,191 |
| Professional-developer MainBranch identity | 37,467 |
| Three current-use AISelect labels | 21,034 |
| Valid five-level AIAcc | 20,775 |
| Recorded integer WorkExp 1-100 | 20,285 |

The local missingness base contains 20,512 current professional users with valid recorded WorkExp, keeping missing AIAcc. It is not the same denominator as all current professionals. The base supports the approved later missing-outcome bounds; those bounds were NOT computed in A. All restrictions reconcile with the prior intake availability diagnostics. Every before/after/excluded count and reason is saved in results/workflow/A_row_flow.csv.

Sources for these counts: results/workflow/A_availability_checks.json, producer src/workflow/10_prepare_sample.py. Source-aligned row counts and membership are separately verified by src/workflow/11_verify_sample.py in A_verification.json. This automated same-context check is not independent human verification or an Autonomous session.

## Integrity results

- Exact approved source, plan/confirmation, role mapping and frozen Autonomous spec hashes matched before/after preparation and in verification.
- Source-key, parser-shape and required-label checks passed. No source deduplication, merge, extra employment/age/geography restriction or result-driven exclusion was performed.
- Selected original source cells are unchanged in the local derivatives, and their ID sets exactly match independently reconstructed eligible source sets.
- Recorded professional work experience uses the approved disjoint bands. Missing remains unallocated; no YearsCodePro proxy or zero imputation.
- Single-select role mapping is correct. Neutral and missing accuracy responses retain the approved distinction. Row-level outcome coding mismatches: 0.
- Task tokens have no unexpected-label or status-conflict finding in the eligible base; unanswered task data are not interpreted as non-use. This does not claim that self-reports are substantively true.
- GZIP headers have fixed zero mtime; source order, selected strings and deterministic serialization are documented. Derived-file hashes are frozen. Local respondent files are ignored by Git and excluded from publication.

## Flagged source limitations, not blocking errors

- 4 primary records have WorkExp >60. They remain in the primary sample under the approved 1-100 range, flagged for the already planned later sensitivity. No trimming or winsorization occurred.
- 1,438 records in the valid-WorkExp missingness base have all task-status columns unanswered. Current writing-code use remains unknown where appropriate, not zero. The later coding-use sensitivity has a narrower, answer-dependent denominator.
- The previously recorded official-site/export total discrepancy remains unresolved. No undocumented exclusions were introduced to force agreement.
- WorkExp is Professional work experience (years), not development tenure; missingness and voluntary selection remain limitations. No outcome interpretation is made at this preparation stage.

## Files and privacy

Local only: data/derived/workflow/primary_sample.csv.gz, missingness_base.csv.gz and provenance.json. They contain respondent-level selected/coded records and must not enter GitHub, Git LFS, release attachments, input uploads or submission ZIPs, even compressed.

Aggregate review evidence: results/workflow/A_row_flow.csv, A_availability_checks.json, A_manifest.json, A_verification.json. Producers are src/workflow/10_prepare_sample.py and 11_verify_sample.py. These are Workflow artifacts and must not enter the Autonomous input package.

## Remaining gates

Human verification is PENDING and must be performed by the student. Workflow B is NOT AUTHORIZED. Autonomous specification components remain frozen, but no full independent input package has been assembled or launched. GitHub synchronization and Blackboard submission remain unauthorized. Stop here until the user separately approves B.
