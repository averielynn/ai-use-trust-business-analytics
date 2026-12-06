# Error analysis

## Scope and conclusion

The supervised Workflow and first separately executed Autonomous implementation agreed on common numerical results. Auditing nevertheless identified a requirement lost during specification transfer, an omitted Workflow output, and incomplete execution evidence. Numerical correctness and complete delivery are different evaluation targets. No numerical correction or independent rerun was justified by these findings.

This error analysis documents technical findings separately from my personal reflection. I recalculated the headline difference and obtained a matching result. Detailed evidence, locations and prevention measures are preserved in [the technical record](error_analysis_technical_record.md), mistakes.md and results/comparison/qualitative_differences.csv. Comparison producers are src/21_audit_run_integrity.py, 22_compare_original_v04.py and 23_write_comparison_review.py.

## Requirement lost during transfer

The approved main plan required counts for original role labels. The sanitized Autonomous specification preserved the mapping but omitted an explicit constituent-table output requirement. Workflow produced this table; Autonomous did not. The audit detected the gap by comparing requirements, specifications, code and inventories, rather than checking numerical agreement alone.

The failure was in transferring the specification, not demonstrated refusal to follow a supplied instruction. No effect on mapped-role counts or principal estimates was detected. The previous claim of complete normative equivalence was too strong. Future preparation should use a requirement-to-specification-to-artifact coverage matrix without including numerical answer keys.

## Missing Workflow companion output

Workflow retained five-level trust counts but did not separately emit the required trust/neutral/distrust companion. Autonomous did. Neutral was correctly preserved and binary coding was correct; the issue was output completeness, not a changed denominator or estimated effect.

After audit, src/24_post_audit_tables.py regrouped saved aggregate counts and republished original-role constituents in results/post_audit_supplement/20261206_v1/. Each addition has its own date and provenance. Neither is presented as an original missing run output; original seals and omissions remain preserved.

## Defensive coverage and evidence limits

The implementations differed in task-conflict detection scope and stopping behavior. No relevant conflict occurred in this dataset, so this is a prospective defensive weakness, not an observed numerical error. Synthetic contract checks would improve future implementations.

The independent run recorded parser/finalizer/sealing problems but did not retain complete failure events, original failed code, stderr or an exhaustive access trail. Corrected code and retrospective prose cannot recover those historical records. The audit checked saved artifacts and original source but cannot prove that no external information was ever accessed. Exact model snapshots were unavailable, so different-model replication is not claimed.

For future runs, preserve failure evidence before repair, record actual tool outcomes contemporaneously, and retain an external handover digest. Do not invent missing history or rerun merely to replace an imperfect original record.

## Technical failures and source issues

The intake parser exceeded its default field-size limit; its capacity was increased without altering source data. Supplementary regression encountered an authoring encoding failure and post-fit matrix warnings. A separately implemented scalar check found no numerical impact; the backend warning cause remains unresolved. Supplementary regression was outside the original independent comparison. These issues are documented as technical events rather than fabricated estimation bias.

The downloadable export and published website have different response totals. This remains a source discrepancy, not an agent-created error or permission to delete rows. WorkExp terminology was clarified before main analysis; it must not be retold as proven numerical bias. Tiny floating-point and formatting differences are distinguished from substantive errors.

## What the evidence supports

Input identities and sealed-artifact consistency passed; common numerical estimates reproduced within stated tolerances. Shared sources/specifications may still create common-mode mistakes. Numerical agreement does not establish complete compliance, human verification, population validity, causal identification or general agent reliability.

The original run is preserved. Post-audit presentation supplements are labeled separately. I completed the headline recalculation and obtained matching results. Technical implementation checks remain distinct from my own verification. My learning and decisions are discussed separately in the reflection.
