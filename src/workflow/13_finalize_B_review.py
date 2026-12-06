"""Render bounded B report from machine-readable aggregates and seal QA receipt."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib
R=Path(__file__).resolve().parents[2];O=R/'results/workflow/B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
e=json.loads((R/'notes/workflow/B_execution.json').read_text())
for f,h in {**e['input_hashes'],**e['output_hashes']}.items():assert sha(R/f)==h,f
assert sha(R/e['producer'])==e['code_sha256']
rows=list(csv.DictReader((O/'five_level_distribution.csv').open()));est=list(csv.DictReader((O/'experience_distrust.csv').open()))
t=json.loads((O/'pearson_test.json').read_text());c=json.loads((O/'extreme_group_contrast.json').read_text())
text='''# Workflow B: primary descriptive estimates and approved comparisons

Status: COMPLETED; stopped for report-chat review. User authorization: notes/workflow/B_approval.json. Plan v0.4, frozen A data and results-free specifications were unchanged. No new exclusions, role comparisons, sensitivities or regression were run. Human verification remains PENDING.

## Denominators and definitions

Every table below uses the SAME frozen primary complete-case sample: professional-developer identity, actual current AI use, one of five valid AIAcc answers, and recorded integer WorkExp 1-100. The overall denominator is 20,285, not all AI users or all professional respondents. Each band denominator is its own complete-case count. Missing AIAcc and missing WorkExp are not assigned neutral/zero or included here. WorkExp means **Professional work experience (years)**, including work outside software development; <5 is recorded 1-4, excluding unidentified zero-year/nonresponses. Explicit distrust comprises Somewhat distrust and Highly distrust. Neutral is not distrust; the complement of distrust is not synonymous with trust.

Producer for every analytical number: src/workflow/12_main_estimates.py. Full-precision evidence: results/workflow/B/five_level_distribution.csv, experience_distrust.csv, pearson_test.json and extreme_group_contrast.json. This report is rendered from those files by src/workflow/13_finalize_B_review.py.

## Five-level trust distribution

Cells show count (within-row percentage). Percentages are rounded independently.

| Group | Denominator | Highly trust | Somewhat trust | Neither trust nor distrust | Somewhat distrust | Highly distrust |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
'''
for g in ['Overall primary sample','<5 (recorded 1-4)','5 to <10','10+']:
 rr=[r for r in rows if r['group']==g];text+='| '+g+' | '+rr[0]['denominator']+' | '+' | '.join(f"{int(r['count']):,} ({float(r['percent']):.2f}%)" for r in rr)+' |\n'
text+='\n## Explicit distrust and 95% Wilson intervals\n\n| Professional work experience (years) | Distrust numerator | Denominator | Distrust | 95% Wilson CI |\n| --- | ---: | ---: | ---: | --- |\n'
for r in est:text+=f"| {r['group']} | {int(r['distrust_numerator']):,} | {int(r['denominator']):,} | {float(r['percent']):.2f}% | {float(r['wilson95_lower_percent']):.2f}% to {float(r['wilson95_upper_percent']):.2f}% |\n"
text+=f'''
## Pre-specified comparisons

All six expected counts exceed 5 (minimum {t['min_expected']:.6f}); the assumption gate passed before the single 3x2 Pearson test was invoked. Observed and expected tables are in pearson_test.json. No continuity correction or pairwise test search was used.

Pearson chi-square({t['df']}) = {t['statistic']:.6f}, p = {t['p_value']:.8f}. At alpha .05 the omnibus null of equal proportions is NOT rejected. This is insufficient omnibus evidence of differences, not proof of equality.

The independently pre-specified extreme-group contrast, 10+ minus <5, is **{c['difference_percentage_points']:.6f} percentage points**, with **95% Newcombe interval [{c['newcombe95_lower_percentage_points']:.6f}, {c['newcombe95_upper_percentage_points']:.6f}] percentage points**. This unpaired hybrid-score method combines the two Wilson intervals using root-sum-of-squares, without continuity correction. It is not direct subtraction of Wilson endpoints and is not the missing-outcome identification bound.

The contrast interval excludes zero even though the omnibus p exceeds .05. These procedures address different hypotheses with different statistical constructions; the pre-specified contrast is reported as planned, without claiming that the omnibus hypothesis was rejected. No additional testing or method change was performed after seeing this pattern. No multiplicity-adjusted family-wide inference is claimed. Increasing point estimates do not establish a monotonic gradient.

## Integrity, plots and limits

Original source, frozen A files/code, approved plan/confirmation/mapping/specification hashes matched before and after the run. All five-level counts reconcile with denominators and binary counts; manual Pearson-statistic calculation and the df=2 closed-form tail agree with the single SciPy test. Synthetic Wilson boundary/reference checks passed. These are automated same-context checks, not human or Autonomous verification. Output hashes and software versions are in notes/workflow/B_execution.json. requirements-workflow.txt pins the numerical/plotting packages. Both PNG figures were visually reviewed: labels, scale categories and interval annotations are legible, with no cropped content.

Figures: figures/experience_distrust.png and figures/five_level_distribution.png under results/workflow/B/. All respondent-level data remain local; B outputs contain aggregates only. The runtime font cache under outputs/local/ is not evidence or a submission artifact.

These are conditional statistical summaries from a voluntary survey, not design-based population inference. Unknown selection probabilities, self-report, missingness and the unresolved official-site/export total discrepancy remain. WorkExp cannot separate software-development from other professional histories. Age, role, tasks and organizational environment may be related to the observed association. No causality, superior error-detection ability, retention or payment effects are established.

## Stop and remaining gates

Report-chat review is next. Role analysis, sensitivities, regression, interpretation expansion, Autonomous launch, GitHub upload and Blackboard submission remain unauthorized. No student verification has been marked complete. Do not copy any B results, report, code or this context into the independent Autonomous input package.
'''
with (R/'reports/workflow_B.md').open('x') as f:f.write(text)
receipt=dict(recorded_utc=datetime.now(timezone.utc).isoformat(),stage='B',status='COMPLETED_STOPPED_FOR_REPORT_REVIEW',producer='src/workflow/13_finalize_B_review.py',file_sha256={f:sha(R/f) for f in list(e['output_hashes'])+['src/workflow/12_main_estimates.py','src/workflow/13_finalize_B_review.py','notes/workflow/B_approval.json','notes/workflow/B_execution.json','reports/workflow_B.md','requirements-workflow.txt']},checks='All execution input/output/code hashes match; report read directly from saved aggregate results; figures visually reviewed',human_verification='PENDING')
with (O/'review_receipt.json').open('x') as f:json.dump(receipt,f,indent=2)
print(text)
