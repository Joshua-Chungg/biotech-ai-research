# 01: Analyst prompt library

Reusable prompt templates for biotech equity research, built in Week 2 (prompting) of my AI course.

Every template follows the same structure: **context, task, constraints, output format, example**. Pasted material goes first, inside XML tags, and the question comes last. Every template restricts the model to the material I paste and tells it what to write when something is missing, so it doesn't guess.

**Educational only. Not investment advice.**

## Analyst templates

| Template | Use it for |
|---|---|
| [quarterly-results-digest.md](quarterly-results-digest.md) | Pulling the key numbers out of a quarterly results release |
| [earnings-call-digest.md](earnings-call-digest.md) | Summarising an earnings call: guidance, new information, catalysts, analyst questions |
| [catalyst-extraction.md](catalyst-extraction.md) | Listing upcoming catalysts from a document for a catalyst calendar |
| [press-release-fact-check.md](press-release-fact-check.md) | Checking a summary (mine, an AI's or a journalist's) against the original press release |
| [bull-bear-case.md](bull-bear-case.md) | Setting out both sides of a company, with no buy or sell verdict |
| [self-correction-chain.md](self-correction-chain.md) | A 3 step draft, critique and rewrite chain for any piece of writing |

## Clinical research templates

| Template | Use it for |
|---|---|
| [clinical/cra-query-to-actions.md](clinical/cra-query-to-actions.md) | Turning a monitor's query email into a structured JSON action list |
| [clinical/eligibility-screen-public-record.md](clinical/eligibility-screen-public-record.md) | Checking made up patients against a trial's public ClinicalTrials.gov criteria |

## What I learned building these

- **Examples beat rules.** If an example breaks one of the prompt's rules, the model follows the example. Every example here has to obey every rule.
- **You can't write a good prompt for output you can't judge.** I had to learn the analyst checklist (cash, burn, runway, catalysts) before I could write the results template.
- **Give the model a way out.** "If it isn't there, write 'not reported'" stops it inventing numbers.
- **Turn off tools you didn't ask for.** With Gmail connected, a model searched my inbox instead of using the email I pasted. Prompts that work on pasted material now say "use only the material in the tags".

All examples use made up companies, drugs or patients.
