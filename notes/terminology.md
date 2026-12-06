# Active study terminology

User-authorized title:

**AI Use and Trust Among Professional Developers: Differences by Professional Work Experience and Role**

| Construct | Required label | Interpretation rule |
| --- | --- | --- |
| WorkExp | **Professional work experience (years)** | All professional work, not necessarily software development. Do not equate professional-developer identity with every prior job. |
| Professional-developer identity | Professional developer (self-reported) | MainBranch exact professional-identity option, not role label or years-based seniority. |
| AI use | Current use of AI tools in the development process | Three current-use AISelect options; exclude plan-only use. Broader than code generation. |
| Accuracy outcome | Explicit distrust of AI output accuracy | Somewhat distrust + Highly distrust, among valid accuracy responses. Neutral is not distrust; non-distrust is not synonymous with trust. |
| Job role | Role (single-select, 2025) | Current role or the role held for most of the past year. No multi-membership role counting. |
| YearsCode | Total coding experience, including education (years) | Separate questionnaire concept, not a proxy for YearsCodePro. No analysis is approved for it. |

Forbidden WorkExp interpretations: software-development years, professional coding tenure, developer seniority, or Junior/Mid-level/Senior. Do not infer the absent YearsCodePro from age, YearsCode, education or other variables.

Candidate bands `<5`, `5 to <10`, `10+` remain unapproved. For observed valid integer WorkExp, these mean `1-4`, `5-9`, `10-100`; missing must never be treated as zero. Check band availability before approval. No charts exist yet; this table specifies future labels rather than claiming existing charts were corrected.

Source positions: `data/raw/schema.csv`, QID14/WorkExp; `data/raw/survey.pdf`, page 6; question-bank source archive member ending `questions/education-career/WorkExp.yaml`. YearsCode: schema QID13, PDF page 9. Exact evidence is in `results/intake/scope_revision_audit.json`.

This observational survey cannot establish effects of software-development tenure, error-recognition skill, feature-driven retention or payment. Any eventual pattern may also involve age, role, task and organizational environment. No direction is assumed.
