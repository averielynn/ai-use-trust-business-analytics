# Expected agent intake claims - compare AFTER your own Excel calculation

These are previously computed AI claims to verify, not student results. Do not copy them into the blank evidence form before performing the checks. Matching numbers do not replace saved formulas/steps and actual student evidence.

| Check | Expected AI claim | Existing result file and numbered producer |
| --- | --- | --- |
| Q1 | Source rows: 49,191; distinct source IDs: 49,191; missing source IDs: 0 | results/intake/audit_summary.json; src/01_audit_sources.py |
| Q2 | Professional identity plus the three current-use AISelect options: 21,034 | results/intake/audit_summary.json, provisional_row_flow.csv; src/01_audit_sources.py |
| Q3 | Missing AIAcc within the Q2 pool, without a WorkExp filter: 259 | results/intake/field_missingness_current_professionals.csv; src/01_audit_sources.py |

Do not compare Q3 against the smaller missing-AIAcc count after requiring valid WorkExp; that is a different denominator. This document and all human-check answer/evidence files are excluded from Autonomous incoming inputs. Human verification remains PENDING until the student supplies actual results and evidence. No new survey calculation was performed to create this comparison sheet; values were read from the cited existing intake files.
