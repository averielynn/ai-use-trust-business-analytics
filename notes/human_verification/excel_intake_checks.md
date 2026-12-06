# Three student-performed Excel intake checks

**Preparation only. No human check has been completed by the agent.**

These are source/intake checks, not the later independent recomputation of the headline experience-group contrast. The student must perform the operations, inspect their meaning, save evidence and report disagreements. Agent-written instructions and an empty form do not constitute verification.

## Files and local-only handling

- Original input: `/Users/averieeee/Documents/ChatGPT/B/individual-ai-project/data/raw/results.csv`.
- Source identity/hash: `data/source_manifest.json`. Use the original local file, not any agent-derived table.
- Blank form: `outputs/verification-preparation/intake_verification_blank.xlsx`.
- Save a working COPY as `results/verification/human/local/intake_checks_student.xlsx`. Create that local directory if needed. Never save changes over the original CSV or upload the working workbook, source rows, IDs or free text.
- Expected AI claims are separately recorded in `notes/human_verification/expected_intake_claims.md`. Calculate and record your own results before opening that comparison file. Do not copy its values into the form as if independently computed.

The form's cells B7:B11, C7:F11, source-file entry and import/version notes are blank. Use B for your result, C for literal formula/steps, D for evidence location, E for the actual check date/time and F for your comparison after calculating. Paste formula evidence in column C as text using a leading apostrophe, or use a formula-bar screenshot. Do not prefill a comparison/date before performing the check.

## Import only four fields, without filtering rows

Use desktop Excel locally. For Microsoft 365 Excel for Mac, the documented Power Query route is **Data > Get Data (Power Query)**, choose Text/CSV, then **Transform Data** or **Launch Power Query Editor**. Power Query Editor availability depends on the Excel edition/version; Microsoft documents Mac Microsoft 365 support from version 16.69. If these options are absent, report the Excel version/menu wording instead of silently substituting an agent-produced dataset. [Microsoft: Mac import and editor](https://support.microsoft.com/en-us/excel/import-and-shape-data-in-excel-for-mac-power-query)

1. Open a copy of the blank form and save it under the local-only working path above.
2. Select the original results.csv as the local Text/CSV source. Choose UTF-8/65001 and **comma** delimiter. Preserve quoted fields; do not use manual line splitting. Use Transform Data before loading.
3. If an automatic Changed Type step was added, remove that step. Keep the promoted header step if the column names are correct.
4. Choose ONLY `ResponseId`, `MainBranch`, `AISelect`, `AIAcc` using Choose Columns/Remove Other Columns. Set these four columns to **Text**. Do not filter rows, replace values, trim labels, remove duplicates or replace NA/blank with zero. This is column minimization only, not a row exclusion. Keep literal `NA` if present; a null/blank should remain missing.
5. Close & Load to a new worksheet named `Local_data`. Name the Excel table **Survey**. Wait until loading/refresh finishes. Verify there is one header row, the four exact headers, and no Totals row counted as source data. Use the loaded table's ROWS calculation, not the editor's limited preview-row count. The working table contains respondent-level data and stays local.
6. Record the source filename, Excel version, delimiter/encoding, kept fields and NA/null behavior in the Evidence form. Save the query's Applied Steps and original source path. Do not capture respondent rows in any screenshot intended for sharing.

This import-before-selection route avoids loading unnecessary long free-text answers into worksheet cells. Microsoft documents explicit delimiter choice and transformation before loading. [Microsoft: Text/CSV import](https://support.microsoft.com/en-us/excel/get-started/import-or-export-text-txt-or-csv-files)

Formulas below use English function names and comma argument separators. If your Excel uses localized function names or semicolon separators, use the displayed local equivalents and record them; do not change quoted source labels. `Survey[Column]` and `[@Column]` are Excel structured table references. [Microsoft: structured references](https://support.microsoft.com/en-us/excel/using-structured-references-with-excel-tables)

## Q1. Public response count and ID integrity

Purpose: check that import retained the source rows and that each response ID is nonmissing and unique. Do not perform a row deletion to force uniqueness.

On the Evidence sheet, enter:

- B7 (source data rows, excluding header): `=ROWS(Survey[ResponseId])`
- B9 (missing IDs): `=COUNTBLANK(Survey[ResponseId])+COUNTIF(Survey[ResponseId],"NA")`
- If B9 is zero, B8 (distinct IDs): `=ROWS(UNIQUE(Survey[ResponseId]))`

If B9 is nonzero, stop claiming complete ID integrity and investigate the import/source; do not replace missing IDs. Compare B7 and B8 for uniqueness. If they differ, document the discrepancy rather than remove duplicates. The use of UNIQUE here returns distinct values, not the separate exactly-once option. [Microsoft: UNIQUE](https://support.microsoft.com/en-us/excel/functions/unique-function)

If UNIQUE is unavailable, create a **reference** query from the four-field import (do not change the base query), keep ResponseId, and use Group By ResponseId with Count Rows. Load only a summary of the number of groups and how many groups have Count >1; keep any ID-level table local. Record before/after counts and operations. A duplicate-key check must not become deduplication of the source.

Evidence: screenshot the three aggregate cells and the formula bar; save the formula strings and query steps. No respondent IDs in the shared screenshot.

## Q2. Professional identity AND actual current AI use

Purpose: distinguish current use from planning and professional identity from a role/employment proxy. This check does not require valid WorkExp or AIAcc and must not apply those filters.

Add a calculated helper column to the LOCAL Survey table named **CurrentProfessional**. Enter and verify the table fills it down:

```excel
=--AND([@MainBranch]="I am a developer by profession",OR([@AISelect]="Yes, I use AI tools daily",[@AISelect]="Yes, I use AI tools weekly",[@AISelect]="Yes, I use AI tools monthly or infrequently"))
```

In Evidence B10 enter:

```excel
=SUM(Survey[CurrentProfessional])
```

Interpretation: one point per response meeting both conditions. Neither non-use answer counts; role and employment do not override MainBranch. No source rows have been removed. Record any actual row-filter operation and its before/after count if you choose a filtered-table/pivot alternative instead.

Evidence: the aggregate result and helper/summary formula text. Keep helper-row screenshots local because they are respondent-level information.

## Q3. Missing accuracy-trust answers within the Q2 pool

Purpose: check missingness, not distrust or any particular trust category. Neutral is a valid substantive answer and must not count as missing.

Add another local helper column named **AccuracyMissing**:

```excel
=--OR([@AIAcc]="",[@AIAcc]="NA")
```

In Evidence B11 enter:

```excel
=SUMIFS(Survey[AccuracyMissing],Survey[CurrentProfessional],1)
```

This sums missing AIAcc only for the professional/current-use pool from Q2. Do not restrict WorkExp; otherwise you would be checking a different denominator. Literal `NA` and an Excel error `#N/A` are different. If the import created errors, stop and inspect the type-conversion steps; do not use ISNA/IFERROR to silently classify errors as source missingness.

Evidence: aggregate result, formulas and the import's NA/null handling. Do not compute or infer distrust rates from this check.

## Record, compare and share safely

After completing all checks, save your working workbook locally. Record your own computed results, formulas/steps, evidence filenames and actual check timestamps in the blank form. Then compare with expected_intake_claims.md and mark Agree, Disagree or Unresolved. An identical result alone is not enough; preserve how you checked it. If something differs, retain the first result and investigation rather than overwriting the evidence.

For review, provide only the Evidence sheet's aggregate cells/formula strings or cropped screenshots and a text record of query steps. Do not share the Local_data sheet, IDs, source-row formulas/profiles, free text or the full working workbook. A copied visible sheet can retain connections or hidden data: check any separate evidence workbook before sharing. All human verification stays PENDING until the student supplies actual evidence. The later headline contrast still needs its own independent student recomputation.
