"""Source-aligned automated verification of Workflow A, in this same context.

Separately written verifier: no import of the preparation implementation.
It checks each local row against source/approved definitions without summing
outcomes, calculating trust frequencies/rates, comparing groups or running tests.
This is not human verification or an independent Autonomous session.
"""
from bisect import bisect_right
from datetime import datetime, timezone
from pathlib import Path
import csv
import gzip
import hashlib
import json
import math
import traceback

ROOT = Path(__file__).resolve().parents[2]
PRODUCER = "src/workflow/11_verify_sample.py"
USE = {"Yes, I use AI tools daily": "daily", "Yes, I use AI tools weekly": "weekly",
       "Yes, I use AI tools monthly or infrequently": "monthly_or_infrequently"}
SCALE_CODE = {"Highly trust": "0", "Somewhat trust": "0", "Neither trust nor distrust": "0",
              "Somewhat distrust": "1", "Highly distrust": "1"}
TASK_COLS = ["AIToolCurrently mostly AI", "AIToolCurrently partially AI", "AIToolPlan to mostly use AI",
             "AIToolPlan to partially use AI", "AIToolDon't plan to use AI for this task"]
SOURCE_COLS = ["ResponseId", "MainBranch", "AISelect", "AIAcc", "WorkExp", "DevType"] + TASK_COLS
BAND_NAMES = ["<5 (recorded 1-4)", "5 to <10", "10+"]
EMPTY = {"", "NA"}


def sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    csv.field_size_limit(16 * 1024 * 1024)
    output = ROOT / "results/workflow/A_verification.json"
    check(not output.exists(), "DO_NOT_OVERWRITE_A_VERIFICATION_EVIDENCE")
    manifest = json.loads((ROOT / "results/workflow/A_manifest.json").read_text())
    local_provenance = json.loads((ROOT / "data/derived/workflow/provenance.json").read_text())
    check(local_provenance["retained_source_fields"] == SOURCE_COLS, "RETAINED_SOURCE_COLUMNS_DIFFER")
    for path, digest in manifest["local_derived_sha256"].items():
        check(sha(ROOT / path) == digest, "FROZEN_LOCAL_DATA_HASH_MISMATCH")
    for path, digest in manifest["aggregate_outputs_sha256"].items():
        check(sha(ROOT / path) == digest, "A_AGGREGATE_EVIDENCE_HASH_MISMATCH")
    check(sha(ROOT / "src/workflow/10_prepare_sample.py") == manifest["preparation_code_sha256"], "PREPARATION_CODE_CHANGED")
    source_manifest = json.loads((ROOT / "data/source_manifest.json").read_text())
    for entry in source_manifest["files"]:
        check(sha(ROOT / entry["path"]) == entry["sha256"], "RAW_SOURCE_HASH_MISMATCH")
    with (ROOT / "config/role_mapping.csv").open(newline="") as stream:
        role_mapping = {r["DevType_exact_source_label"]: r["role_group"] for r in csv.DictReader(stream)}

    # Independently reconstruct the eligible ID sets from original selected fields.
    expected_base, expected_primary = {}, set()
    with (ROOT / "data/raw/results.csv").open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream); columns = next(reader)
        positions = [columns.index(c) for c in SOURCE_COLS]
        for values in reader:
            check(len(values) == len(columns), "SOURCE_CSV_SHAPE_CHANGED")
            selected = dict(zip(SOURCE_COLS, (values[i] for i in positions)))
            if selected["MainBranch"] != "I am a developer by profession" or selected["AISelect"] not in USE:
                continue
            try:
                numeric = float(selected["WorkExp"])
            except ValueError:
                continue
            if not math.isfinite(numeric) or numeric % 1 != 0 or not 1 <= numeric <= 100:
                continue
            key = selected["ResponseId"]
            check(key not in expected_base, "DUPLICATE_ELIGIBLE_SOURCE_KEY")
            expected_base[key] = selected
            if selected["AIAcc"] in SCALE_CODE:
                expected_primary.add(key)

    dataset_counts = {}
    observed_ids = {}
    for name in ["primary_sample.csv.gz", "missingness_base.csv.gz"]:
        path = ROOT / "data/derived/workflow" / name
        with path.open("rb") as stream:
            header = stream.read(10)
        check(header[:2] == b"\x1f\x8b" and int.from_bytes(header[4:8], "little") == 0, "GZIP_HEADER_NOT_DETERMINISTIC")
        seen = set()
        with gzip.open(path, "rt", encoding="utf-8", newline="") as stream:
            for record in csv.DictReader(stream):
                key = record["ResponseId"]
                check(key in expected_base and key not in seen, "UNEXPECTED_OR_DUPLICATED_DERIVED_KEY")
                seen.add(key)
                source = expected_base[key]
                check(all(record[c] == source[c] for c in SOURCE_COLS), "ORIGINAL_SELECTED_FIELD_CHANGED")
                years = int(float(source["WorkExp"]))
                check(record["WorkExp_integer"] == str(years), "YEAR_CODING_MISMATCH")
                check(record["professional_work_experience_band"] == BAND_NAMES[bisect_right([5, 10], years)], "BAND_CODING_MISMATCH")
                check(record["current_use_category"] == USE[source["AISelect"]], "USE_CATEGORY_MISMATCH")
                expected_outcome = SCALE_CODE.get(source["AIAcc"], "")
                check(record["explicit_distrust"] == expected_outcome, "ROW_LEVEL_OUTCOME_CODING_MISMATCH")
                valid = source["AIAcc"] in SCALE_CODE
                check(record["AIAcc_valid"] == str(int(valid)), "ACCURACY_VALIDITY_MISMATCH")
                check(record["AIAcc_missing"] == str(int(source["AIAcc"] in EMPTY)), "ACCURACY_MISSINGNESS_MISMATCH")
                check(record["WorkExp_gt_60"] == str(int(years > 60)), "HIGH_END_FLAG_MISMATCH")
                missing_role = source["DevType"] in EMPTY
                check(record["role_missing"] == str(int(missing_role)), "ROLE_MISSINGNESS_MISMATCH")
                check(record["role_group"] == ("" if missing_role else role_mapping[source["DevType"]]), "ROLE_MAPPING_MISMATCH")
                task_lists = [([] if source[c] in EMPTY else source[c].split(";")) for c in TASK_COLS]
                task_locations = {t: [i for i, tokens in enumerate(task_lists) if t in tokens] for tokens in task_lists for t in tokens}
                locations = task_locations.get("Writing code", [])
                if len(locations) == 0:
                    code, status = "", "unanswered"
                elif len(locations) > 1:
                    code, status = "", "conflict"
                elif locations[0] < 2:
                    code, status = "1", "current"
                else:
                    code, status = "0", "noncurrent_recorded"
                check(record["writing_code_current"] == code and record["writing_code_status"] == status, "CODE_WRITING_FLAG_MISMATCH")
                check(record["writing_code_conflict"] == str(int(len(locations) > 1)), "CODE_WRITING_CONFLICT_MISMATCH")
                check(record["task_status_conflict"] == str(int(any(len(loc) > 1 for loc in task_locations.values()))), "TASK_CONFLICT_MISMATCH")
                check(record["task_status_answers_missing"] == str(int(all(source[c] in EMPTY for c in TASK_COLS))), "TASK_MISSINGNESS_MISMATCH")
                if name == "primary_sample.csv.gz":
                    check(valid, "PRIMARY_INCLUDES_MISSING_ACCURACY")
        expected = expected_primary if name == "primary_sample.csv.gz" else set(expected_base)
        check(seen == expected, "ELIGIBLE_SOURCE_AND_DERIVED_ID_SETS_DIFFER")
        dataset_counts[name] = len(seen)
        observed_ids[name] = seen
    check(observed_ids["primary_sample.csv.gz"] <= observed_ids["missingness_base.csv.gz"], "PRIMARY_NOT_SUBSET_OF_MISSINGNESS_BASE")
    # The set difference is checked rowwise for source missingness, never outcomes.
    check(all(expected_base[k]["AIAcc"] in EMPTY for k in observed_ids["missingness_base.csv.gz"] - observed_ids["primary_sample.csv.gz"]), "BASE_EXTRA_ROWS_NOT_EXPLAINED_BY_MISSING_ACCURACY")
    availability = json.loads((ROOT / "results/workflow/A_availability_checks.json").read_text())
    check(dataset_counts["primary_sample.csv.gz"] == availability["sample_counts"]["primary"], "PRIMARY_COUNT_DOES_NOT_RECONCILE")
    check(dataset_counts["missingness_base.csv.gz"] == availability["sample_counts"]["missingness_base"], "BASE_COUNT_DOES_NOT_RECONCILE")
    frozen_path = ROOT / "autonomous_spec/v0.4/freeze_manifest.json"
    frozen = json.loads(frozen_path.read_text())
    receipt = json.loads((ROOT / "notes/approvals/v0.4/freeze_receipt.json").read_text())
    check(sha(frozen_path) == receipt["freeze_manifest_sha256"], "FROZEN_MANIFEST_CHANGED")
    for path, digest in frozen["files"].items():
        check(sha(frozen_path.parent / path) == digest, "FROZEN_SPEC_CHANGED")
    for path, digest in manifest["approved_plan_and_confirmation_sha256"].items():
        check(sha(ROOT / path) == digest, "APPROVED_PLAN_CHANGED")
    report = {"producer": PRODUCER, "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "verification_type": "source-aligned automated check, separately written code in the same context; not student or Autonomous verification",
        "status": "PASSED", "dataset_rows": dataset_counts, "exact_source_membership": True,
        "selected_source_cells_unchanged": True, "row_level_coding_checked_against_source": True,
        "single_select_mapping_correct": True, "neutral_and_missing_preserved": True,
        "code_writing_unknowns_not_coerced_to_nonuse": True, "deterministic_gzip_headers": True,
        "all_original_source_hashes_match": True, "approved_plan_mapping_and_frozen_spec_unchanged": True,
        "output_file_hashes_match": True, "row_level_mismatch_count": 0,
        "outcomes_aggregated": False, "rates_differences_intervals_tests_or_models_computed": False,
        "human_verification": "PENDING", "Workflow_B": "AWAITING USER APPROVAL",
        "verification_code_sha256": sha(Path(__file__)), "sample_manifest_sha256": sha(ROOT / "results/workflow/A_manifest.json")}
    with output.open("x") as stream:
        json.dump(report, stream, indent=2)
    execution_path = ROOT / "notes/workflow/A_execution.json"
    execution = json.loads(execution_path.read_text())
    snapshot = ROOT / "notes/workflow/A_prepared_execution.json"
    with snapshot.open("x") as stream:
        json.dump(execution, stream, indent=2)
    execution.update({"status": "COMPLETED_STOPPED_BEFORE_B", "verified_utc": report["recorded_utc"],
                      "verification_producer": PRODUCER, "verification_file": "results/workflow/A_verification.json",
                      "verification_file_sha256": sha(output), "human_verification": "PENDING", "Workflow_B": "NOT_AUTHORIZED"})
    execution_path.write_text(json.dumps(execution, indent=2))
    with (ROOT / "notes/workflow/A_events.jsonl").open("a") as stream:
        stream.write(json.dumps({"recorded_utc": report["recorded_utc"], "event": "A_source_aligned_integrity_review_passed_and_stopped_before_B", "verification_file_sha256": sha(output)}) + "\n")
    print(json.dumps({"A_verification": "PASSED", "dataset_rows": dataset_counts,
                      "row_level_mismatches": 0, "outcome_aggregation": "NOT PERFORMED",
                      "human_verification": "PENDING", "Workflow_B": "AWAITING USER APPROVAL"}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        error_dir = ROOT / "notes/workflow/errors"
        error_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
        (error_dir / ("A_verification_" + stamp + ".txt")).write_text(traceback.format_exc())
        raise
