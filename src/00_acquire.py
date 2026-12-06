"""Acquire pinned official sources without overwriting existing raw files.

No respondent-level data are printed. Python standard library only.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
MAIN = "9dd5c163b7ec09ce5503f711c37a99dbd80ff3c7"
QUESTIONS = "a66df96d66027d54576fa92f893f67036a29dcfd"
REPO = "https://raw.githubusercontent.com/StackExchange/Survey"


def acquire(item):
    name, url = item
    path = RAW / name
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite {path}")
    request = urllib.request.Request(url, headers={"User-Agent": "Bocconi-Individual-AI-Project-source-intake"})
    with urllib.request.urlopen(request, timeout=120) as response:
        content = response.read()
        final_url = response.url
        content_type = response.headers.get("Content-Type")
    with path.open("xb") as stream:
        stream.write(content)
    receipt = {"path": f"data/raw/{name}", "requested_url": url,
               "resolved_url": final_url, "bytes": len(content),
               "sha256": hashlib.sha256(content).hexdigest(),
               "retrieved_utc": datetime.now(timezone.utc).isoformat(),
               "content_type": content_type}
    print(f"Acquired {name}: {len(content):,} bytes", flush=True)
    return receipt


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    files = [
        ("results.csv", f"https://media.githubusercontent.com/media/StackExchange/Survey/{MAIN}/packages/archive/2025/results.csv"),
        ("schema.csv", f"https://media.githubusercontent.com/media/StackExchange/Survey/{MAIN}/packages/archive/2025/schema.csv"),
        ("survey.pdf", f"https://media.githubusercontent.com/media/StackExchange/Survey/{MAIN}/packages/archive/2025/survey.pdf"),
        ("question_bank_source.zip", f"https://codeload.github.com/StackExchange/Survey/zip/{QUESTIONS}"),
        ("official_repository_README.md", f"{REPO}/{MAIN}/README.md"),
        ("official_code_LICENSE.md", f"{REPO}/{MAIN}/LICENSE.md"),
        ("methodology.html", "https://survey.stackoverflow.co/2025/methodology"),
        ("data_ODbL_1.0.html", "https://opendatacommons.org/licenses/odbl/1-0/"),
        ("contents_DbCL_1.0.html", "https://opendatacommons.org/licenses/dbcl/1-0/"),
    ]
    with ThreadPoolExecutor(max_workers=4) as pool:
        receipts = list(pool.map(acquire, files))
    manifest = {"official_repository": "https://github.com/StackExchange/Survey",
                "data_commit": MAIN, "question_bank_commit": QUESTIONS,
                "question_bank_requested_branch": "releases/v2025-questions",
                "question_bank_resolved_branch": "releases/2025-questions",
                "data_license": "ODbL-1.0", "cell_contents_license": "DbCL-1.0",
                "code_license_distinct_from_data": "Apache-2.0",
                "files": receipts}
    destination = ROOT / "data/source_manifest.json"
    with destination.open("x") as stream:
        json.dump(manifest, stream, indent=2)


if __name__ == "__main__":
    main()
