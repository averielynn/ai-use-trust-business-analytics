"""Count candidate professional-work-experience bands and answer availability.

No trust-level frequencies, distrust indicators, rates, cross-outcome tables,
confidence intervals or hypothesis tests are computed. AIAcc is inspected ONLY
for membership in the five documented valid answers. No respondent rows leave
this local process. Original files and prior intake evidence remain unchanged.
"""
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
import csv
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/intake/band_availability"
MISSING = {"", "NA"}
PROFESSIONAL = "I am a developer by profession"
CURRENT_USE = {"Yes, I use AI tools daily", "Yes, I use AI tools weekly",
               "Yes, I use AI tools monthly or infrequently"}
VALID_ACCURACY_ANSWERS = {"Highly trust", "Somewhat trust", "Neither trust nor distrust",
                         "Somewhat distrust", "Highly distrust"}
GROUPS = [("<5 (recorded 1-4)", 1, 4), ("5 to <10", 5, 9), ("10+", 10, 100)]


def sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def work_years(value):
    if value in MISSING:
        return None, "missing"
    try:
        number = Decimal(value)
    except InvalidOperation:
        return None, "invalid"
    if not number.is_finite() or number != number.to_integral_value() or not 1 <= number <= 100:
        return None, "invalid"
    return int(number), "valid"


def write_csv(name, fields, records):
    with (OUT / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def main():
    csv.field_size_limit(16 * 1024 * 1024)
    # Validate that the proposed integer bands partition the permitted range.
    assert all(sum(low <= year <= high for _, low, high in GROUPS) == 1 for year in range(1, 101))
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((ROOT / "data/source_manifest.json").read_text())
    assert all(sha(ROOT / f["path"]) == f["sha256"] for f in manifest["files"])
    totals, available, missing_accuracy, missing_work, boundaries = Counter(), Counter(), Counter(), Counter(), Counter()
    source_n = professional_n = current_n = 0
    primary_n = sensitivity_high_years = 0
    with (ROOT / "data/raw/results.csv").open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            source_n += 1
            if row["MainBranch"] != PROFESSIONAL:
                continue
            professional_n += 1
            if row["AISelect"] not in CURRENT_USE:
                continue
            current_n += 1
            years, status = work_years(row["WorkExp"])
            if years is None:
                missing_work[status] += 1
                continue
            label = next(name for name, low, high in GROUPS if low <= years <= high)
            totals[label] += 1
            if years in {1, 4, 5, 9, 10, 60, 61, 100}:
                boundaries[years] += 1
            if row["AIAcc"] in VALID_ACCURACY_ANSWERS:
                available[label] += 1
                primary_n += 1
                sensitivity_high_years += years > 60
            else:
                missing_accuracy[label] += 1
    records = [{"Professional work experience (years)": label, "integer_min": low, "integer_max": high,
                "current_professionals_valid_WorkExp": totals[label],
                "also_valid_AIAcc_provisional_primary_n": available[label],
                "AIAcc_unavailable_after_valid_WorkExp": missing_accuracy[label]}
               for label, low, high in GROUPS]
    assert all(totals[label] == available[label] + missing_accuracy[label] for label, _, _ in GROUPS)
    assert sum(totals.values()) + sum(missing_work.values()) == current_n
    assert sum(available.values()) == primary_n
    prior = json.loads((ROOT / "results/intake/audit_summary.json").read_text())
    assert primary_n == prior["provisional_counts"]["valid_work_experience"]
    assert current_n == prior["provisional_counts"]["professional_current_ai"]
    write_csv("candidate_band_counts.csv", list(records[0]), records)
    steps = [("Source rows", source_n, "Read original pinned public file"),
             ("Professional identity", professional_n, "MainBranch exactly matches professional developer identity"),
             ("Current development-AI use", current_n, "AISelect daily, weekly, or monthly/infrequently; exclude plan-only use"),
             ("Valid recorded professional work experience", sum(totals.values()), "WorkExp integer 1-100; keep missing/invalid unallocated"),
             ("Valid accuracy answer available", primary_n, "AIAcc belongs to five documented options; no trust-value breakdown computed")]
    previous, flow = source_n, []
    for step, after, reason in steps:
        flow.append({"step": step, "before": previous, "after": after,
                     "excluded": previous - after, "reason": reason,
                     "status": "unapproved candidate availability diagnostic"})
        previous = after
    write_csv("row_flow.csv", list(flow[0]), flow)
    write_csv("boundary_value_counts.csv", ["WorkExp", "n_current_professionals"],
              [{"WorkExp": k, "n_current_professionals": n} for k, n in sorted(boundaries.items())])
    report = {"producer": "src/06_check_band_availability.py",
              "recorded_utc": datetime.now(timezone.utc).isoformat(),
              "source_sha256": next(f["sha256"] for f in manifest["files"] if f["path"] == "data/raw/results.csv"),
              "authorization": "User authorized only candidate band size/availability and plan/Workflow preparation",
              "candidate_bands_approved": False, "source_n": source_n,
              "professional_current_ai_n": current_n,
              "WorkExp_missing_in_current_professionals": missing_work["missing"],
              "WorkExp_invalid_nonmissing_in_current_professionals": missing_work["invalid"],
              "valid_WorkExp_n": sum(totals.values()), "provisional_primary_n": primary_n,
              "AIAcc_unavailable_with_valid_WorkExp_n": sum(missing_accuracy.values()),
              "primary_eligibility_n_excluded_if_WorkExp_gt_60": sensitivity_high_years,
              "minimum_candidate_primary_band_n": min(available.values()),
              "checks": {"all_original_hashes_match": True, "bands_nonoverlapping_cover_valid_range": True,
                         "counts_reconcile": True, "joint_eligibility_matches_prior_intake": True},
              "outcomes_computed": False, "trust_level_frequencies_computed": False,
              "distrust_indicator_computed": False, "statistical_tests_run": False,
              "filter_order_note": "This diagnostic applies WorkExp before AIAcc; final joint eligible count matches prior intake's opposite order.",
              "records": records}
    (OUT / "availability_summary.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
