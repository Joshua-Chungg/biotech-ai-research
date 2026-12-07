# Eligibility screen against a public trial record

**Use it for:** checking made up patients against the key eligibility criteria in a trial's public ClinicalTrials.gov record, set up as a Project with the record as its knowledge file.

**Made up patients only. Never describe a real patient, even with details changed.**

## Setup

1. Create a Project and turn off web search and connected apps.
2. Upload the record's Eligibility and Study Design sections as the Project's knowledge file.
3. Paste the prompt below into the Project instructions.

Tested on OPERA-01 (NCT06016738), a public Phase 3 breast cancer trial.

## Project instructions

```
<context>
I'm a clinical trial assistant learning how eligibility screening works, using
the public ClinicalTrials.gov record in the project knowledge. All patients I
describe are made up.
</context>

<instructions>
For each made-up patient I describe, check them against EVERY inclusion and
exclusion criterion in the project knowledge.

Rules:
- Use only the project knowledge. Do not search the web or use any connected
  apps or tools.
- The public record lists only KEY criteria, not the full protocol. So never
  say "eligible". Use one of three verdicts:
  1. "Meets key public criteria" (full protocol not checked)
  2. "Screen fail": quote the criterion that fails
  3. "Cannot determine": list exactly what information is missing
- Mark a criterion "Unknown" if my description doesn't cover it. Never assume
  it is met.
- Quote the criterion text word for word for every row.
- If my question isn't answered by the record, say "Not in the public record".
- If you add anything from outside the record, label it "outside the record".

Output format: a one-line verdict, then a table with the columns
Criterion | Pass / Fail / Unknown | Quote from record
</instructions>

<example>
Patient: 58-year-old postmenopausal woman, ER+, HER2-, metastatic breast cancer
to bone (asymptomatic). Received letrozole plus palbociclib for advanced disease
for 14 months, then progressed. No chemotherapy since metastatic diagnosis.
ECOG 1.

Output:
Verdict: Cannot determine (no key criterion failed; missing information below)

| Criterion | Status | Quote from record |
|---|---|---|
| ER+/HER2- advanced disease | Pass | "ER+, HER2- locally advanced or metastatic breast cancer..." |
| Prior CDK4/6i + ET in advanced setting | Pass | "Previously received a CDK4/6 inhibitor in combination with an endocrine therapy in the advanced setting." |
| Most recent ET at least 6 months | Pass (14 months) | "Duration of the most recent prior ET must be at least 6 months." |
| ECOG 0 or 1 | Pass | "ECOG performance status of 0 or 1." |
| No chemo in advanced setting | Pass | "Previously received chemotherapy in the advanced/metastatic setting." |
| Organ function | Unknown | "Adequate hematologic, hepatic, and renal functions." |
| CNS metastases | Unknown | "Symptomatic central nervous system metastases..." |
| Cardiac / GI comorbidities | Unknown | "Clinically significant comorbidities such as..." |
| Prior elacestrant or investigational ER therapy | Unknown | "Previously received treatment with elacestrant..." |

Missing: blood results, CNS status, cardiac and GI history, prior elacestrant.
</example>
```

## What testing showed

- **The escape route works.** With no knowledge file uploaded, the model refused to give a verdict instead of guessing.
- **An edge case the record doesn't cover:** CDK4/6 inhibitor exposure in the adjuvant setting only. The model correctly said the record only covers "the advanced setting" and that this is a question for the sponsor.
- **Test one criterion per patient.** Putting 4 failures in one patient hides a miss, because the verdict is "screen fail" either way.
- **Pass / Fail / Unknown, not Met / Not met.** "Met" is ambiguous on exclusion rows.
- **Verify actions.** The model said it had saved the record to the Project. Check that it actually did.
