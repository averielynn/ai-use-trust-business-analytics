"""Approved Workflow A: freeze local samples/coding, without outcome summaries.

No sums/frequencies/rates of explicit_distrust or trust levels, group contrasts,
confidence intervals, statistical tests, sensitivity effects or models are made.
Only necessary source fields are retained; all respondent data stay local.
"""
from collections import Counter, defaultdict
from contextlib import ExitStack
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
import csv
import gzip
import hashlib
import io
import json
import os
import platform
import subprocess
import traceback

ROOT = Path(__file__).resolve().parents[2]
PRODUCER = "src/workflow/10_prepare_sample.py"
MISSING = {"", "NA"}
PRO = "I am a developer by profession"
USE = {"Yes, I use AI tools daily": "daily", "Yes, I use AI tools weekly": "weekly",
       "Yes, I use AI tools monthly or infrequently": "monthly_or_infrequently"}
NONUSE = {"No, but I plan to soon", "No, and I don't plan to"}
TRUST = {"Highly trust", "Somewhat trust", "Neither trust nor distrust", "Somewhat distrust", "Highly distrust"}
DISTRUST = {"Somewhat distrust", "Highly distrust"}
TASK_COLUMNS = ["AIToolCurrently mostly AI", "AIToolCurrently partially AI", "AIToolPlan to mostly use AI",
                "AIToolPlan to partially use AI", "AIToolDon't plan to use AI for this task"]
SOURCE_FIELDS = ["ResponseId", "MainBranch", "AISelect", "AIAcc", "WorkExp", "DevType"] + TASK_COLUMNS
DERIVED_FIELDS = ["current_use_category", "AIAcc_valid", "AIAcc_missing", "WorkExp_integer",
                  "professional_work_experience_band", "role_group", "role_missing", "explicit_distrust",
                  "writing_code_current", "writing_code_status", "task_status_conflict", "writing_code_conflict",
                  "task_status_answers_missing", "WorkExp_gt_60"]
BANDS = ["<5 (recorded 1-4)", "5 to <10", "10+"]
TASKS = {"Learning about a codebase", "Project planning", "Writing code", "Documenting code",
         "Debugging or fixing code", "Testing code", "Committing and reviewing code", "Deployment and monitoring",
         "Predictive analytics", "Search for answers", "Generating content or synthetic data",
         "Creating or maintaining documentation", "Learning new concepts or technologies", "Other (write in):"}


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def event(name, **details):
    with (ROOT / "notes/workflow/A_events.jsonl").open("a") as stream:
        stream.write(json.dumps({"recorded_utc": now(), "event": name, **details}) + "\n")


def require(condition, code):
    if not condition:
        raise RuntimeError(code)


def parse_years(value):
    if value in MISSING:
        return None, "missing"
    try:
        number = Decimal(value)
    except InvalidOperation:
        return None, "invalid"
    if not number.is_finite() or number != number.to_integral_value() or not 1 <= number <= 100:
        return None, "invalid"
    return int(number), "valid"


def band(years):
    return BANDS[0] if years < 5 else BANDS[1] if years < 10 else BANDS[2]


def code_accuracy(value):
    if value in MISSING:
        return ""
    require(value in TRUST, "UNEXPECTED_ACCURACY_LABEL")
    return int(value in DISTRUST)


def task_flags(row):
    assignments = defaultdict(set)
    repeated = unknown = 0
    all_missing = all(row[c] in MISSING for c in TASK_COLUMNS)
    for column in TASK_COLUMNS:
        values = [] if row[column] in MISSING else row[column].split(";")
        repeated += len(values) - len(set(values))
        for value in values:
            # Do not silently normalize an unknown token or use substring matching.
            unknown += value not in TASKS
            assignments[value].add(column)
    conflicts = any(len(columns) > 1 for columns in assignments.values())
    writing = assignments.get("Writing code", set())
    writing_conflict = len(writing) > 1
    if writing_conflict:
        current, status = "", "conflict"
    elif not writing:
        current, status = "", "unanswered"
    elif writing.intersection(TASK_COLUMNS[:2]):
        current, status = 1, "current"
    else:
        current, status = 0, "noncurrent_recorded"
    return {"writing_code_current": current, "writing_code_status": status,
            "task_status_conflict": int(conflicts), "writing_code_conflict": int(writing_conflict),
            "task_status_answers_missing": int(all_missing)}, repeated, unknown


def verify_inputs():
    a = json.loads((ROOT / "notes/workflow/A_approval.json").read_text())
    require(a["authorization"] == "EXECUTE_A_ONLY", "A_EXECUTION_NOT_AUTHORIZED")
    require(sha(ROOT / a["proposal_path"]) == a["proposal_sha256"], "A_PROPOSAL_HASH_CHANGED")
    require(sha(ROOT / a["proposal_snapshot"]) == a["proposal_sha256"], "A_PROPOSAL_SNAPSHOT_CHANGED")
    approval_path = ROOT / "notes/approvals/v0.4/approval_record.json"
    require(sha(approval_path) == a["plan_approval_record_sha256"], "PLAN_APPROVAL_RECORD_CHANGED")
    approval = json.loads(approval_path.read_text())
    checked = {}
    for path, digest in approval["active_status_updated_documents"].items():
        require(sha(ROOT / path) == digest, "APPROVED_ACTIVE_DOCUMENT_CHANGED")
        checked[path] = digest
    for entry in approval["approved_documents_original_bytes"].values():
        require(sha(ROOT / entry["snapshot"]) == entry["sha256"], "ORIGINAL_APPROVED_SNAPSHOT_CHANGED")
    receipt_path = ROOT / "notes/approvals/v0.4/freeze_receipt.json"
    require(sha(receipt_path) == a["freeze_receipt_sha256"], "FREEZE_RECEIPT_CHANGED")
    receipt = json.loads(receipt_path.read_text())
    freeze_path = ROOT / receipt["freeze_manifest_path"]
    require(sha(freeze_path) == receipt["freeze_manifest_sha256"], "FREEZE_MANIFEST_CHANGED")
    frozen = json.loads(freeze_path.read_text())
    for path, digest in frozen["files"].items():
        require(sha(freeze_path.parent / path) == digest, "FROZEN_AUTONOMOUS_SPEC_CHANGED")
    require(sha(ROOT / "config/role_mapping.csv") == approval["role_mapping"]["sha256"], "APPROVED_ROLE_MAPPING_CHANGED")
    require((ROOT / "config/role_mapping.csv").read_bytes() == (freeze_path.parent / "spec/role_mapping.csv").read_bytes(), "ROLE_MAPPING_COPIES_DIFFER")
    source_path = ROOT / "data/source_manifest.json"
    require(sha(source_path) == frozen["approved_source_identity"]["source_manifest_sha256"], "SOURCE_MANIFEST_CHANGED")
    source = json.loads(source_path.read_text())
    for entry in source["files"]:
        require(sha(ROOT / entry["path"]) == entry["sha256"], "RAW_SOURCE_HASH_MISMATCH")
    with (ROOT / "config/role_mapping.csv").open(newline="") as stream:
        pairs = list(csv.DictReader(stream))
    mapping = {x["DevType_exact_source_label"]: x["role_group"] for x in pairs}
    require(len(mapping) == len(pairs), "ROLE_MAPPING_DUPLICATE_KEY")
    return a, source, checked, frozen, mapping


def main():
    csv.field_size_limit(16 * 1024 * 1024)
    output_paths = ["data/derived/workflow/primary_sample.csv.gz", "data/derived/workflow/missingness_base.csv.gz",
                    "data/derived/workflow/provenance.json", "results/workflow/A_row_flow.csv",
                    "results/workflow/A_availability_checks.json", "results/workflow/A_manifest.json"]
    require(all(not (ROOT / p).exists() for p in output_paths), "REFUSE_TO_OVERWRITE_FROZEN_A_OUTPUT")
    started = now()
    event("A_execution_started", producer=PRODUCER, scope="sample/coding preparation only")
    approval, sources, approved_hashes, frozen, mapping = verify_inputs()
    event("approved_sources_specs_mapping_verified")
    # Boundary and label tests are synthetic coding checks, not survey outcomes.
    require([band(x) for x in [1, 4, 5, 9, 10, 100]] == [BANDS[0], BANDS[0], BANDS[1], BANDS[1], BANDS[2], BANDS[2]], "BAND_BOUNDARY_TEST_FAILED")
    require(all(parse_years(x)[0] is None for x in ["", "NA", "0", "-1", "1.5", "101", "NaN", "Infinity", "text"]), "INVALID_YEAR_CODING_TEST_FAILED")
    require(code_accuracy("Neither trust nor distrust") == 0 and code_accuracy("NA") == "", "NEUTRAL_OR_MISSING_CODING_TEST_FAILED")
    require(all(code_accuracy(x) == (1 if x in DISTRUST else 0) for x in TRUST), "SCALE_CODING_TEST_FAILED")
    stage = ROOT / "data/derived/workflow" / (".A_stage_" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f"))
    stage.mkdir(parents=True, exist_ok=False)
    flow, missing = Counter(), Counter()
    band_base, band_primary, band_unavailable = Counter(), Counter(), Counter()
    checks = Counter({k: 0 for k in ["source_missing_id", "source_duplicate_id", "source_csv_shape_errors", "unexpected_AISelect", "unexpected_AIAcc", "invalid_nonmissing_WorkExp_current_professionals", "role_missing_base", "role_missing_primary", "role_unknown_base", "role_multiselect_base", "task_unknown_token_rows_base", "task_duplicate_same_status_rows_base", "task_status_conflict_rows_base", "writing_code_conflict_rows_base", "task_status_answers_missing_base", "row_outcome_coding_errors", "WorkExp_gt_60_primary"]})
    seen = set()
    with ExitStack() as stack:
        writers = {}
        for name in ["primary_sample.csv.gz", "missingness_base.csv.gz"]:
            binary = stack.enter_context((stage / name).open("xb"))
            compressed = stack.enter_context(gzip.GzipFile(filename="", mode="wb", fileobj=binary, mtime=0))
            text = stack.enter_context(io.TextIOWrapper(compressed, encoding="utf-8", newline=""))
            writer = csv.DictWriter(text, fieldnames=SOURCE_FIELDS + DERIVED_FIELDS, lineterminator="\n")
            writer.writeheader()
            writers[name] = writer
        source_stream = stack.enter_context((ROOT / "data/raw/results.csv").open(encoding="utf-8-sig", newline=""))
        reader = csv.reader(source_stream)
        header = next(reader)
        require(all(c in header for c in SOURCE_FIELDS), "REQUIRED_SOURCE_COLUMN_MISSING")
        indices = {c: header.index(c) for c in SOURCE_FIELDS}
        for values in reader:
            flow["source"] += 1
            if len(values) != len(header):
                checks["source_csv_shape_errors"] += 1
                continue
            row = {c: values[i] for c, i in indices.items()}
            key = row["ResponseId"]
            checks["source_missing_id"] += key in MISSING
            checks["source_duplicate_id"] += key in seen
            seen.add(key)
            checks["unexpected_AISelect"] += row["AISelect"] not in MISSING | set(USE) | NONUSE
            checks["unexpected_AIAcc"] += row["AIAcc"] not in MISSING | TRUST
            if row["MainBranch"] != PRO:
                continue
            flow["professional"] += 1
            if row["AISelect"] not in USE:
                continue
            flow["current_professional"] += 1
            valid_acc = row["AIAcc"] in TRUST
            missing["AIAcc_missing_current_professionals"] += row["AIAcc"] in MISSING
            years, status = parse_years(row["WorkExp"])
            missing["WorkExp_missing_current_professionals"] += status == "missing"
            checks["invalid_nonmissing_WorkExp_current_professionals"] += status == "invalid"
            if valid_acc:
                flow["valid_accuracy"] += 1
            if years is None:
                if valid_acc:
                    missing["WorkExp_unavailable_after_valid_accuracy"] += 1
                continue
            flow["missingness_base"] += 1
            label = band(years)
            band_base[label] += 1
            role_missing = row["DevType"] in MISSING
            checks["role_missing_base"] += role_missing
            checks["role_unknown_base"] += not role_missing and row["DevType"] not in mapping
            checks["role_multiselect_base"] += ";" in row["DevType"]
            flags, repeated, unknown = task_flags(row)
            checks["task_unknown_token_rows_base"] += unknown > 0
            checks["task_duplicate_same_status_rows_base"] += repeated > 0
            checks["task_status_conflict_rows_base"] += flags["task_status_conflict"]
            checks["writing_code_conflict_rows_base"] += flags["writing_code_conflict"]
            checks["task_status_answers_missing_base"] += flags["task_status_answers_missing"]
            outcome = code_accuracy(row["AIAcc"])
            checks["row_outcome_coding_errors"] += (valid_acc and outcome not in {0, 1}) or (not valid_acc and outcome != "")
            prepared = {**row, "current_use_category": USE[row["AISelect"]], "AIAcc_valid": int(valid_acc),
                        "AIAcc_missing": int(row["AIAcc"] in MISSING), "WorkExp_integer": years,
                        "professional_work_experience_band": label,
                        "role_group": "" if role_missing else mapping.get(row["DevType"], ""),
                        "role_missing": int(role_missing), "explicit_distrust": outcome,
                        "WorkExp_gt_60": int(years > 60), **flags}
            writers["missingness_base.csv.gz"].writerow(prepared)
            if valid_acc:
                flow["primary"] += 1
                band_primary[label] += 1
                checks["role_missing_primary"] += role_missing
                checks["WorkExp_gt_60_primary"] += years > 60
                writers["primary_sample.csv.gz"].writerow(prepared)
            else:
                band_unavailable[label] += 1
    fatal_keys = ["source_missing_id", "source_duplicate_id", "source_csv_shape_errors", "unexpected_AISelect", "unexpected_AIAcc", "invalid_nonmissing_WorkExp_current_professionals", "role_unknown_base", "role_multiselect_base", "row_outcome_coding_errors"]
    require(all(checks[k] == 0 for k in fatal_keys), "SOURCE_OR_CODING_INTEGRITY_FAILURE_REVIEW_REQUIRED")
    previous_intake = json.loads((ROOT / "results/intake/band_availability/availability_summary.json").read_text())
    require(flow["primary"] == previous_intake["provisional_primary_n"], "PRIMARY_SAMPLE_DIFFERS_FROM_INTAKE")
    require(flow["missingness_base"] == previous_intake["valid_WorkExp_n"], "MISSINGNESS_BASE_DIFFERS_FROM_INTAKE")
    for entry in previous_intake["records"]:
        label = entry["Professional work experience (years)"]
        require(band_primary[label] == entry["also_valid_AIAcc_provisional_primary_n"] and band_base[label] == entry["current_professionals_valid_WorkExp"], "BAND_DENOMINATOR_DIFFERS_FROM_INTAKE")
    row_flow = []
    def branch_flow(branch_name, steps):
        before = steps[0][1]
        for step, after, reason in steps:
            row_flow.append({"branch": branch_name, "step": step, "before": before, "after": after,
                             "excluded": before - after, "reason": reason, "producer": PRODUCER})
            before = after
    branch_flow("primary", [("read_source", flow["source"], "Original rows; selected columns only, no row loss"),
                ("professional_identity", flow["professional"], "Exact MainBranch professional identity"),
                ("current_use", flow["current_professional"], "Three actual-use AISelect labels"),
                ("valid_AIAcc", flow["valid_accuracy"], "Five valid accuracy-trust answers; no category count"),
                ("valid_WorkExp", flow["primary"], "Recorded finite integer WorkExp 1-100; no zero imputation")])
    branch_flow("missingness_base", [("current_professionals", flow["current_professional"], "Same current-professional pool as primary flow"),
                ("valid_WorkExp_keep_missing_AIAcc", flow["missingness_base"], "Keep missing AIAcc; valid recorded WorkExp only")])
    require(all(r["before"] == r["after"] + r["excluded"] for r in row_flow), "ROW_FLOW_DOES_NOT_RECONCILE")
    require(sum(band_primary.values()) == flow["primary"] and sum(band_base.values()) == flow["missingness_base"], "BANDS_DO_NOT_RECONCILE")
    # Recheck original hashes after read/preparation; never mutate source/specs.
    verify_inputs()
    warning_keys = ["task_unknown_token_rows_base", "task_duplicate_same_status_rows_base", "task_status_conflict_rows_base", "writing_code_conflict_rows_base"]
    warnings = [k for k in warning_keys if checks[k]]
    local_paths = ["data/derived/workflow/primary_sample.csv.gz", "data/derived/workflow/missingness_base.csv.gz", "data/derived/workflow/provenance.json"]
    ignore = subprocess.run(["git", "check-ignore", "--no-index", "--stdin"], input="\n".join(local_paths) + "\n", cwd=ROOT, text=True, capture_output=True)
    require(ignore.returncode == 0 and set(ignore.stdout.splitlines()) == set(local_paths), "LOCAL_DATA_NOT_IGNORED")
    availability = {"producer": PRODUCER, "scope": "sample and coding integrity only; no outcome summaries",
        "sample_counts": dict(flow), "missingness": dict(missing), "integrity_counts": dict(checks),
        "band_denominators": [{"Professional work experience (years)": label, "missingness_base_n": band_base[label],
            "primary_n": band_primary[label], "AIAcc_missing_n": band_unavailable[label]} for label in BANDS],
        "warnings": warnings, "writing_code_sensitivity_needs_review_before_use": bool(warnings),
        "coding_checks": {"synthetic_boundary_and_missingness_cases": True, "five_level_scale_preserved_rowwise": True,
                          "neutral_not_distrust": True, "missing_outcome_not_zero": True,
                          "source_and_frozen_hashes_unchanged": True, "no_merge_or_deduplication": True,
                          "local_data_ignored": True, "sample_denominators_match_prior_intake": True},
        "explicit_distrust_aggregated": False, "trust_level_frequencies_computed": False,
        "outcome_rates_or_group_differences_computed": False, "intervals_tests_or_models_computed": False,
        "human_verification": "PENDING", "Workflow_B": "AWAITING USER APPROVAL"}
    with (stage / "A_row_flow.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(row_flow[0]), lineterminator="\n")
        writer.writeheader(); writer.writerows(row_flow)
    (stage / "A_availability_checks.json").write_text(json.dumps(availability, indent=2))
    derived_hashes = {"data/derived/workflow/" + name: sha(stage / name) for name in ["primary_sample.csv.gz", "missingness_base.csv.gz"]}
    provenance = {"producer": PRODUCER, "plan_version": "v0.4", "source_manifest_sha256": sha(ROOT / "data/source_manifest.json"),
        "approved_plan_and_confirmation": approved_hashes, "approved_role_mapping_sha256": sha(ROOT / "config/role_mapping.csv"),
        "Autonomous_freeze_manifest_sha256": sha(ROOT / "autonomous_spec/v0.4/freeze_manifest.json"),
        "preparation_code_sha256": sha(Path(__file__)), "derived_files_sha256": derived_hashes,
        "retained_source_fields": SOURCE_FIELDS, "derived_fields": DERIVED_FIELDS,
        "serialization": "UTF-8 CSV, LF, source row order, gzip filename empty and mtime=0",
        "coding_notes": {"explicit_distrust": "row-local only; 1=somewhat/highly distrust, 0=other valid answers, empty=missing",
            "writing_code_current": "1=current exact token, 0=recorded single noncurrent status, empty=unanswered/conflict",
            "WorkExp": "Professional work experience (years); missing never zero",
            "role": "single-select approved exact mapping; missing not Other"},
        "privacy": "All derived respondent-level data and this local manifest stay local; no row profiles printed/uploaded"}
    (stage / "provenance.json").write_text(json.dumps(provenance, indent=2))
    manifest = {"producer": PRODUCER, "stage": "A", "started_utc": started, "prepared_utc": now(),
        "status": "PREPARED_AWAITING_SEPARATE_INTEGRITY_REVIEW", "step_approval_sha256": sha(ROOT / "notes/workflow/A_approval.json"),
        "preparation_code_sha256": sha(Path(__file__)), "plan_version": "v0.4", "source_commit": sources["data_commit"],
        "approved_plan_and_confirmation_sha256": approved_hashes, "frozen_spec_sha256": frozen["files"],
        "role_mapping_sha256": sha(ROOT / "config/role_mapping.csv"), "source_hashes_verified_before_and_after": True,
        "local_derived_sha256": derived_hashes, "aggregate_outputs_sha256": {"results/workflow/" + name: sha(stage / name) for name in ["A_row_flow.csv", "A_availability_checks.json"]},
        "environment": {"python": platform.python_version(), "libraries": "Python standard library only", "stochastic_operations": False},
        "discretionary_choices": ["Keep source order and original selected strings; parsed numeric coding in separate columns",
            "Deterministic gzip; no respondent-level data upload", "Tri-state current code-writing flag; missing/conflict is not non-use",
            "No outcome counts/frequencies/rates in sample-preparation stage", "Task anomalies retained as flags; not used to filter primary sample"],
        "warnings": warnings, "student_verification": "PENDING", "Workflow_B": "NOT_AUTHORIZED", "Autonomous_launch": "NOT_AUTHORIZED"}
    (stage / "A_manifest.json").write_text(json.dumps(manifest, indent=2))
    destinations = {"primary_sample.csv.gz": "data/derived/workflow/primary_sample.csv.gz", "missingness_base.csv.gz": "data/derived/workflow/missingness_base.csv.gz",
                    "provenance.json": "data/derived/workflow/provenance.json", "A_row_flow.csv": "results/workflow/A_row_flow.csv",
                    "A_availability_checks.json": "results/workflow/A_availability_checks.json", "A_manifest.json": "results/workflow/A_manifest.json"}
    for name, destination in destinations.items():
        target = ROOT / destination; target.parent.mkdir(parents=True, exist_ok=True)
        # Hard-link installation is atomic and refuses an existing destination.
        os.link(stage / name, target)
    for name in destinations:
        (stage / name).unlink()
    stage.rmdir()
    event("A_local_sample_preparation_completed", primary_n=flow["primary"], missingness_base_n=flow["missingness_base"], warnings=warnings,
          next_gate="separate integrity review then stop before B")
    execution = {"step": "A", "status": "PREPARED_AWAITING_INTEGRITY_REVIEW", "producer": PRODUCER,
        "started_utc": started, "prepared_utc": now(), "approval_record": "notes/workflow/A_approval.json",
        "actual_command": "python3 src/workflow/10_prepare_sample.py", "scope": "approved sample/coding preparation only",
        "outputs": output_paths, "warnings": warnings, "human_verification": "PENDING", "Workflow_B": "NOT_AUTHORIZED",
        "Autonomous_launch": "NOT_AUTHORIZED", "GitHub_upload": "NOT_AUTHORIZED", "Blackboard_submission": "NOT_AUTHORIZED"}
    (ROOT / "notes/workflow/A_execution.json").write_text(json.dumps(execution, indent=2))
    for entry in row_flow:
        print(f"{entry['branch']}: {entry['step']}: {entry['before']} -> {entry['after']}; excluded={entry['excluded']}; {entry['reason']}")
    print(json.dumps({"prepared_primary_n": flow["primary"], "missingness_base_n": flow["missingness_base"], "warnings": warnings,
                      "outcome_aggregation": "NOT PERFORMED", "human_verification": "PENDING", "next_gate": "integrity review; no B execution"}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        error_dir = ROOT / "notes/workflow/errors"
        error_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
        (error_dir / ("A_" + stamp + ".txt")).write_text(traceback.format_exc())
        event("A_execution_failed", error_type=type(error).__name__, detail="See preserved code traceback; no respondent rows printed")
        raise
