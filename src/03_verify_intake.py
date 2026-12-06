"""Verify official Git LFS object hashes and reconcile generated intake files.

On first run, saves the official pinned LFS pointer evidence without overwriting
existing raw files. Later runs use the saved evidence and require no network.
No main analysis, row-level output or human verification is performed.
"""
from datetime import datetime, timezone
from pathlib import Path
import csv
import hashlib
import json
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    manifest_path = ROOT / "data/source_manifest.json"
    manifest = json.loads(manifest_path.read_text())
    known = {entry["path"] for entry in manifest["files"]}
    added = False
    objects = []
    for name in ["results.csv", "schema.csv", "survey.pdf"]:
        relative = f"data/raw/{name}.lfs-pointer.txt"
        destination = ROOT / relative
        url = ("https://raw.githubusercontent.com/StackExchange/Survey/"
               f"{manifest['data_commit']}/packages/archive/2025/{name}")
        if not destination.exists():
            request = urllib.request.Request(url, headers={"User-Agent": "Bocconi-Individual-AI-Project-source-verification"})
            with urllib.request.urlopen(request, timeout=60) as response:
                content = response.read()
                resolved = response.url
            assert content.startswith(b"version https://git-lfs.github.com/spec/v1\n"), "Unexpected pointer content"
            with destination.open("xb") as stream:
                stream.write(content)
            if relative not in known:
                manifest["files"].append({"path": relative, "requested_url": url,
                    "resolved_url": resolved, "bytes": len(content),
                    "sha256": hashlib.sha256(content).hexdigest(),
                    "retrieved_utc": datetime.now(timezone.utc).isoformat(),
                    "purpose": "Official pinned LFS object hash and size evidence",
                    "producer": "src/03_verify_intake.py"})
                known.add(relative)
                added = True
                # Persist each successful receipt, even if a later request fails.
                manifest_path.write_text(json.dumps(manifest, indent=2))
        pointer = destination.read_text()
        lines = pointer.splitlines()
        expected_hash = next(line.split("sha256:", 1)[1] for line in lines if line.startswith("oid sha256:"))
        expected_size = int(next(line.split()[1] for line in lines if line.startswith("size ")))
        source = ROOT / "data/raw" / name
        result = {"source": str(source.relative_to(ROOT)), "expected_sha256": expected_hash,
                  "actual_sha256": sha256(source), "expected_bytes": expected_size,
                  "actual_bytes": source.stat().st_size}
        result["pass"] = result["actual_sha256"] == expected_hash and result["actual_bytes"] == expected_size
        objects.append(result)
    assert all(item["pass"] for item in objects), "Official LFS integrity mismatch"
    checks = {}
    for entry in manifest["files"]:
        checks[entry["path"]] = sha256(ROOT / entry["path"]) == entry["sha256"]
    assert all(checks.values())
    audit = json.loads((ROOT / "results/intake/audit_summary.json").read_text())
    with (ROOT / "results/intake/provisional_row_flow.csv").open() as stream:
        flow = list(csv.DictReader(stream))
    row_reconciliation = all(int(r["before"]) - int(r["after"]) == int(r["excluded"]) for r in flow)
    linkage = all(int(flow[i]["after"]) == int(flow[i+1]["before"]) for i in range(len(flow)-1))
    with (ROOT / "results/intake/field_missingness_current_professionals.csv").open() as stream:
        missingness = list(csv.DictReader(stream))
    missingness_reconciliation = all(int(r["missing"]) + int(r["observed"]) == audit["provisional_counts"]["professional_current_ai"] for r in missingness)
    no_primary_output = all(not list((ROOT / "results" / folder).glob("*")) for folder in ["workflow", "autonomous", "verification"])
    assert row_reconciliation and linkage and missingness_reconciliation and no_primary_output
    report = {"producer": "src/03_verify_intake.py", "official_lfs_object_checks": objects,
        "all_saved_source_hashes": checks, "row_flow_arithmetic": row_reconciliation,
        "row_flow_sequential_linkage": linkage, "missingness_totals": missingness_reconciliation,
        "reserved_analysis_folders_empty": no_primary_output,
        "human_verification": "PENDING - this is automated source/intake verification only"}
    (ROOT / "results/intake/integrity_verification.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({"official_lfs_matches": len(objects), "all_sources_match": all(checks.values()),
        "row_flow_reconciles": row_reconciliation and linkage, "missingness_reconciles": missingness_reconciliation,
        "primary_analysis_not_run": no_primary_output, "human_verification": "PENDING"}, indent=2))


if __name__ == "__main__":
    main()
