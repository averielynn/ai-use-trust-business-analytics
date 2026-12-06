# Formal approval and freeze evidence

- `approval_record.json`: actual user approval excerpts, recording time (not an invented exact send timestamp), scope/execution limits and document hashes.
- `plan_as_approved.md`, `plan_confirmation_as_approved.md`: exact bytes of the documents the user approved. They retain their pre-approval draft/status wording because they are original snapshots, not active instructions.
- `role_mapping_as_approved.csv`: exact proposed mapping present at approval, including its historical status column.
- The active `plan.md` and `notes/plan_confirmation.md` have only administrative approval-status updates. Their hashes are separately recorded in approval_record.json. No scope or analytical rule changed.
- `config/role_mapping.csv` removes the historical proposal-status column; every exact source-label-to-group pair is unchanged. The frozen Autonomous mapping is byte-identical to this approved mapping.
- `autonomous_spec/v0.4/spec/` contains the results-free normative specification, dictionary, mapping and sanitized approval metadata. `freeze_receipt.json` seals its manifest hash and source identity. These files are frozen; changes require a newly authorized version.

The sanitized approval metadata's `launch_authorized_now: false` describes authorization at freeze time. A future Autonomous launch needs a separate actual user launch instruction/TASK; this record is not a launch authorization or a claim that the full local input package exists. No Workflow or Autonomous outcome, expected sample count, prior implementation or human-check answer is included in the frozen normative spec.

Student verification is PENDING. Workflow A, later Workflow steps, Autonomous launch, GitHub synchronization and Blackboard submission are not authorized by plan approval. Current authorization covers freeze, Excel instructions/blank evidence form, and a proposal for A only.
