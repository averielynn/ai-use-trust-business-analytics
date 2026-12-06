# Frozen results-free data dictionary v0.4

Source: official Stack Overflow Developer Survey 2025, pinned versions/hashes in the package-specific source manifest. Source/schema/questionnaire files are immutable. Use the allowlisted official question definitions and survey flow to resolve wording, not another project's analysis.

| Field | Approved meaning and handling |
| --- | --- |
| ResponseId | Anonymous source response index; local integrity check only, never a predictor or public row-level key. |
| MainBranch | Single-select relationship to coding. Professional identity is exactly `I am a developer by profession`. It does not imply current employment or all past jobs being software development. |
| AISelect | Single-select current AI use in the development process. Three Yes options: daily, weekly, monthly or infrequently. `No, but I plan to soon` and `No, and I don't plan to` are not current use. Missing does not mean non-use. |
| AIAcc | Single-select accuracy trust: Highly trust; Somewhat trust; Neither trust nor distrust; Somewhat distrust; Highly distrust. Only the latter two are explicit distrust. Neutral is substantive and not distrust; non-distrust is not synonymous with trust. No unknown/unsure option. |
| AISent | Favorability toward AI tools, a different construct. Its indifferent/unsure labels must not enter AIAcc coding. No sentiment analysis is authorized. |
| WorkExp | **Professional work experience (years)**, rounded to whole years; optional numeric entry with archived validation 1-100. Wording asks zero-year respondents to leave blank. Missing mixes possible zero experience and nonresponse; never impute zero. Not software-development tenure, professional coding years or seniority. Source positions: schema QID14, questionnaire page 6, official WorkExp.yaml. |
| YearsCode | Years coding including education, a separate optional concept; source schema QID13 and questionnaire page 9. Do not use as a substitute for WorkExp or construct the absent YearsCodePro. No YearsCode analysis is part of the default plan. |
| DevType | Single-select current role or role held for most of the past year. Exact labels map using role_mapping.csv; no multi-select splitting. Missing is not Other; unexpected labels require review. |
| Employment | Single-select primary employment status. Employment restriction is a non-default extension only and is not one of the four core sensitivity analyses. |
| AIToolCurrently mostly AI | Semicolon-delimited task tokens from a matrix, current mostly-AI status. Exact `Writing code` token can identify current coding use in the approved sensitivity. |
| AIToolCurrently partially AI | Same export structure, current partially-AI status. Use union of current task tokens without double-counting respondents; flag conflicts. |
| Other AITool status columns | Planned or no-planned task use is not evidence of current task use. Matrix is one status per task, not multi-select professional role. |

Empty strings and literal `NA` are missing before type conversion. Do not replace missing experience or trust with zero. Do not strip substantive neutral answers. The archived flow has no AISelect-based gate for AIAcc; answering accuracy trust alone does not establish current use. AI use/trust questions are optional. Missing answers may reflect nonresponse or not reaching a block, which the public file does not individually distinguish. WorkExp/DevType appear without an employment gate in the archived flow. Source requiredness is not a substitute for checking actual data.

Only necessary fields may be processed locally. Do not print/export raw IDs, row-level profiles or open-text answers. No original, selected-column, derived, de-identified or compressed respondent table may be uploaded or included in the submission repository/ZIP. Use local official download, hashes, code and aggregate outputs for reproducibility. Database license ODbL 1.0 and individual cell-contents license DbCL 1.0 are distinct from instrument/software licensing; preserve source notices. This dictionary contains no project counts, results, prior code or debugging history.
