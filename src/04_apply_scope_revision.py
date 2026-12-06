"""Apply the user-authorized pre-analysis terminology revision to documents.

This maintenance script changes no raw data, sample or numerical result.
Pre-revision documents are preserved under notes/history/20261204_scope_v0.1.
It is a one-time migration, not an analytical producer or approval simulation.
"""
from datetime import datetime, timezone
from pathlib import Path
import csv
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
HISTORY = ROOT / "notes/history/20261204_scope_v0.1"
OLD_TITLE = "Using AI Without Trusting It: Differences Across Developer Experience and Roles"
TITLE = "AI Use and Trust Among Professional Developers: Differences by Professional Work Experience and Role"
LABEL = "Professional work experience (years)"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    evidence_path = ROOT / "results/intake/scope_revision_audit.json"
    if evidence_path.exists():
        raise FileExistsError("One-time revision already recorded; do not overwrite its evidence")
    raw_manifest = json.loads((ROOT / "data/source_manifest.json").read_text())
    assert all(sha(ROOT / f["path"]) == f["sha256"] for f in raw_manifest["files"])
    with (ROOT / "data/raw/schema.csv").open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        definition = None
        for row in reader:
            if row["qname"] == "WorkExp":
                definition = {**row, "schema_physical_line_end": reader.line_num}
    assert definition is not None and "professional work experience" in definition["question"]
    with (ROOT / "data/raw/results.csv").open(encoding="utf-8-sig", newline="") as stream:
        header = next(csv.reader(stream))
    assert "YearsCodePro" not in header
    code_before = {str(p.relative_to(ROOT)): sha(p) for p in (ROOT / "src").glob("0[0-3]_*.py")}
    changes = []

    def update(name, transform):
        path = ROOT / name
        original = path.read_text()
        archived = HISTORY / name
        assert archived.exists() and sha(path) == sha(archived), f"Snapshot mismatch: {name}"
        revised = transform(original)
        path.write_text(revised)
        changes.append({"path": name, "before_sha256": sha(archived),
                        "after_sha256": sha(path), "snapshot_status": "superseded draft"})

    def revise_plan(text):
        text = text.replace("DRAFT v0.1", "DRAFT v0.2")
        text = text.replace(OLD_TITLE, TITLE)
        text = text.replace("professional experience as the main dimension", "professional work experience as the main dimension")
        text = text.replace(
            "Among professional-developer respondents who currently use AI tools in their development process, does the share explicitly distrusting the accuracy of AI output differ across professional work-experience groups?",
            "Among professional-developer respondents who currently use AI tools in their development process and provide a valid substantive accuracy-trust response, does the proportion explicitly distrusting AI output accuracy differ by professional work experience and work role? Professional work experience is primary; role is supplementary.")
        text = text.replace(
            "- The title should be explained using these exact constructs. A more literal optional title is *Using AI Without Trusting It: Professional Work Experience and Roles in the 2025 Stack Overflow Developer Survey*.",
            f"- The mandatory variable/axis label is **{LABEL}**. Do not label WorkExp as software-development tenure, professional coding years, developer seniority, Junior, Mid-level or Senior. Do not infer YearsCodePro from YearsCode, age, education or any combination. Any separate use of YearsCode requires its own questionnaire definition and explicit approval.")
        text = text.replace(
            "More experienced respondents might be better able to recognize incorrect output, but different tools, task complexity, roles, exposure and selection could also explain differences. More experience could instead support effective adoption and confidence. The main question is non-directional and observational.",
            "Professional work experience may be associated with reported trust, but no direction is assumed and error-recognition ability is not measured. The main question is non-directional and observational. Professional-developer identity does not imply that all prior professional work was software development. WorkExp cannot distinguish software-development work from other professional work. Observed associations may also involve age, role, task characteristics and organizational environment. Do not claim that more professional work experience entails better error detection, causes trust changes, or establishes a retention/payment effect of a product feature.")
        text = text.replace("## 4. Experience groups", f"## 4. {LABEL}: candidate groups")
        text = text.replace(
            "Proposed groups: **1-5**, **6-10**, **11-20**, **21-100 years**. Use explicit closed, nonoverlapping boundaries. Label the last group `21+` with the validated upper limit disclosed. These are professional work-experience bands, not official job seniority titles. Do not adopt the website's overlapping prose boundaries without a reproducible mapping.",
            "User-suggested candidate boundaries: **<5**, **5 to <10**, **10+ years**. With recorded whole-number WorkExp constrained to 1-100, these map to **1-4**, **5-9**, **10-100**. Missing values are excluded from experience-band comparisons, not put into <5 or recoded as zero. Label the first band `<5 (recorded 1-4)` where needed to disclose the zero/nonresponse limitation. These boundaries remain UNAPPROVED until availability/sample counts have been reviewed and the user confirms them. No candidate-group counts or outcomes have been recomputed for this terminology-only revision. The previously proposed four bands are superseded in the active draft, not an approved earlier design. Never use Junior, Mid-level or Senior labels.")
        text = text.replace("equal across the four experience groups", "equal across the three candidate professional work-experience groups, if these boundaries are approved")
        text = text.replace("`p(21+) - p(1-5)`", "`p(10+) - p(<5)` if the three candidate boundaries are approved")
        text = text.replace("(four experience groups by binary outcome)", "(three candidate professional work-experience groups by binary outcome, subject to approval)")
        text = text.replace("The plan does not require the narrative that experienced developers distrust more.", "The plan does not require respondents with more professional work experience to distrust more. An uncertain or opposite result does not invalidate the study question and must not be rewritten into a supporting narrative.")
        text = text.replace("with the four experience groups,", "with the approved professional work-experience groups,")
        text = text.replace("for 1-5 and 21+", "for <5 and 10+ if those candidate bands are approved")
        text = text.replace("WorkExp construct and 1-5/6-10/11-20/21+ bands", "the corrected WorkExp construct and candidate <5 / 5 to <10 / 10+ bands after availability review")
        text = text.replace(
            "Zero means *not explicitly distrusting*, not *trusting*.",
            "The official AIAcc question has no separate unknown/unsure option. Do not import AISent's `Unsure` into this scale. An unexpected future label must be flagged and left out of binary coding pending review, not folded into neutral. Zero means *not explicitly distrusting*, not *trusting*.")
        text += "\n## Revision record\n\nOn 4 December 2026 the user authorized the corrected title and mandatory WorkExp terminology. Only documentation and proposed group boundaries changed. No primary analysis, approved sample or model existed to recalculate. Source evidence and the impact audit are in results/intake/scope_revision_audit.json; prior draft documents are preserved as superseded in notes/history/20261204_scope_v0.1. The source and interpretation are fixed; candidate sample/coding/method details remain awaiting approval. Future Workflow and Autonomous runs must use the same approved revised version and source hashes.\n"
        return text

    update("plan.md", revise_plan)
    update("README.md", lambda s: s.replace(OLD_TITLE, TITLE).replace(
        "Working title:", "User-confirmed title:") +
        f"\n## Terminology revision\n\nWorkExp is labeled **{LABEL}**, not software-development tenure or professional coding years. No YearsCodePro exists in the 2025 export and no proxy will be constructed. See notes/terminology.md and the superseded draft archive. The corrected title/construct is authorized; the analysis plan is still unapproved.\n")
    update("data/README.md", lambda s: s.replace(
        "| WorkExp | Years of professional work experience, rounded to whole years |",
        f"| WorkExp | **{LABEL}**, rounded to whole years |") +
        "\n## Authorized construct clarification (4 December 2026)\n\nMainBranch professional-developer identity does not make all past work software development. WorkExp mixes potentially different professional histories and cannot separate them. Do not create YearsCodePro from YearsCode, age or education. Source locations: raw/schema.csv, QID14 / qname WorkExp; raw/survey.pdf page 6; official source archive member questions/education-career/WorkExp.yaml. YearsCode's separate wording is in schema QID13 and PDF page 9. See results/intake/scope_revision_audit.json for exact source/member/hash evidence. Use the corrected label on every future table/axis.\n")
    update("reports/intake_report.md", lambda s: s.replace(
        "# Source and field audit - 2025 Developer Survey", f"# Source and field audit - 2025 Developer Survey\n\nProject: *{TITLE}*.") +
        f"\n## Pre-analysis construct clarification\n\nThe active label for WorkExp is **{LABEL}**. This variable cannot distinguish software-development work from other professional work. Age, role, task and organizational environment may be associated with any eventual pattern. YearsCodePro is absent and will not be inferred. No primary estimate or model existed at this revision, so no numerical recalculation or estimate-bias claim is warranted. Candidate <5 / 5 to <10 / 10+ groups are pending availability review and approval.\n")
    update("AGENTS.md", lambda s: s +
        f"\n## User-authorized terminology correction, 2026-12-04\n\nUse the title **{TITLE}**. Label WorkExp **{LABEL}**. It is not software-development tenure, professional coding experience or developer seniority. Do not infer YearsCodePro from YearsCode, age, education or other proxies. Never impute missing WorkExp as zero or label bands Junior/Mid-level/Senior. Experience-trust direction is untested; no error-recognition ability is measured. Future Workflow and Autonomous runs must use the same approved corrected plan. The user's <5 / 5 to <10 / 10+ boundaries remain candidates until checked and approved.\n")
    update("notes/decisions.md", lambda s: s.replace(
        "| Nonoverlapping experience bands 1-5, 6-10, 11-20, 21+ | Proposed, unapproved | Avoid overlapping website prose and outcome-based cut-point search |",
        "| Prior four-band proposal | Superseded, never approved | Preserved in notes/history/20261204_scope_v0.1 |\n| <5 / 5 to <10 / 10+ Professional work experience (years) | Candidate, unapproved | User suggested new boundaries; check availability before confirmation |") +
        f"\n## Authorized terminology correction\n\nThe user fixed the title to *{TITLE}* and the WorkExp label to **{LABEL}**. Official schema QID14 and PDF page 6 support the definition. No main analysis was run, no estimates changed, and no YearsCodePro proxy was created. Prior ambiguous developer-experience title is superseded; this is a pre-analysis construct clarification, not evidence of estimation bias.\n")
    def handoff(s):
        s = s.replace(OLD_TITLE, TITLE).replace("DRAFT v0.1", "DRAFT v0.2")
        s = s.replace(
            "Primary experience bands 1-5 / 6-10 / 11-20 / 21+ with instrument-valid upper bound 100. Outcome combines somewhat/highly distrust; valid neutral answers remain in denominator. Non-directional 4x2 chi-square, Wilson group intervals and one 21+ minus 1-5 percentage-point contrast with Newcombe interval.",
            "The corrected dimension label is Professional work experience (years). New candidate bands are <5 / 5 to <10 / 10+ (observed integer ranges 1-4 / 5-9 / 10-100). They are not approved and require availability review. The previous four bands are superseded, never approved. Proposed methods become a non-directional 3x2 chi-square, Wilson intervals and 10+ minus <5 Newcombe contrast if these bands are approved. Outcome still combines somewhat/highly distrust; neutral stays in the denominator.")
        s += "\n## User-authorized construct correction and impact\n\nWorkExp must mean Professional work experience (years), not software-development years or professional coding tenure. Professional-developer identity does not identify every past job as software development. No YearsCodePro exists and none may be inferred from YearsCode, age or education. Source: schema.csv QID14; survey.pdf page 6; archived WorkExp.yaml. Original code already validated numeric WorkExp without a coding-tenure transformation. No main analysis/chart/model or prior Workflow/Autonomous run exists. Therefore only title/terminology, proposed boundaries and explanation changed; no numerical recalculation was needed and no estimate bias is claimed. The issue is a pre-analysis terminology/construct clarification. Old documents are preserved and marked superseded under notes/history/20261204_scope_v0.1. Both future runs must use the same approved corrected plan.\n"
        return s
    update("notes/handoff.md", handoff)
    code_after = {str(p.relative_to(ROOT)): sha(p) for p in (ROOT / "src").glob("0[0-3]_*.py")}
    assert code_before == code_after
    output_folders = {name: [p.name for p in (ROOT / "results" / name).iterdir()]
                      for name in ["workflow", "autonomous", "verification"]}
    assert all(not entries for entries in output_folders.values())
    report = {"producer": "src/04_apply_scope_revision.py", "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "authorization": "User explicitly authorized WorkExp construct and title correction, not main analysis",
        "title": TITLE, "WorkExp_label": LABEL, "official_schema": definition,
        "questionnaire_pdf_page": 6,
        "question_bank_evidence": json.loads((ROOT / "results/intake/instrument_evidence.json").read_text())["WorkExp"],
        "YearsCodePro_present": "YearsCodePro" in header,
        "raw_sources_unchanged": True, "intake_code_hashes_before": code_before,
        "intake_code_hashes_after": code_after, "intake_code_changed": False,
        "recalculation_performed": False, "sample_changed": False, "models_changed": False,
        "primary_analysis_outputs": output_folders,
        "candidate_band_proposal_changed": "four unapproved bands superseded by three user-suggested unapproved bands",
        "estimation_bias_established": False, "documents": changes}
    evidence_path.write_text(json.dumps(report, indent=2))
    print("Updated seven active documents; preserved superseded drafts. No data/code/estimate changes.")


if __name__ == "__main__":
    main()
