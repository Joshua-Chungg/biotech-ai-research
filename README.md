# biotech-ai-research

Educational equity research on listed oncology biotechs, built step by step while learning to use AI properly (8 week course, Nov 2026 to Jan 2027).

**Educational only. Nothing here is investment advice.**

## About

I work in oncology clinical research and hold an MSc in Oncology (UCL, Distinction). This repo shows how I use AI tools for biotech research: what they do well, where they fail, and how I verify their output against primary sources.

## Conflict of interest policy

I work site side on oncology clinical trials, so I hold non public, site level knowledge. To make sure none of it is used here:

- **Public data only:** trial registries, published abstracts and papers, company press releases, regulatory filings, annual reports and results materials.
- **No GI oncology.** I do not cover companies, drugs or indications in gastrointestinal oncology.
- **No trial sponsors.** I do not cover any company that sponsors a trial I work on, or any of its direct competitors in those indications.
- **No confidential documents** (protocols, investigator brochures, site data) are ever used, pasted into AI tools, or referenced.
- I apply the same rules to my personal trading.
- Every note is labelled "educational, not investment advice".

## Coverage shortlist

See [`00-coverage-shortlist/`](00-coverage-shortlist/). Each company passed the conflict check above before being added.

## Projects

| Step | Folder | What it shows | Status |
|---|---|---|---|
| 0 | `00-coverage-shortlist/` | Shortlist of 3 to 5 listed oncology biotechs, with conflict check | In progress |
| 1 | `01-analyst-prompt-library/` | 13 reusable analyst prompts with example outputs | Done |
| 2 | `02-readout-summary/` | A trial readout summary with every number traced to source | Done |
| 3 | `03-rnpv-palazestrant/` | Risk adjusted NPV notebook with a sensitivity table | Done |
| 4 | `04-pipeline-table/` | Competitor pipeline table pulled from the ClinicalTrials.gov API | Planned |
| 5 | `05-cited-document-qa/` | Q&A bot over company filings that cites every answer, with an eval | Planned |
| 6 | `06-catalyst-tracker-agent/` | Scheduled agent that drafts a one page catalyst update | Planned |
| 7 | `07-initiation-note/` | Capstone initiation note on one company | Planned |

Also: `journal/` (weekly learning notes), `computational/` (Python, maths and computing foundations) and [`dividend-calculator/`](dividend-calculator/) (a one page dividend growth calculator).

## Skills

AI tools (Claude, ChatGPT, Gemini), prompt design, verifying AI output against primary sources, Python, pandas, NumPy, APIs, retrieval (RAG), evals, agents. Updated as the course goes.
