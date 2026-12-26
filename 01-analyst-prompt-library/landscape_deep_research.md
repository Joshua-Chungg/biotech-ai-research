# Landscape deep research prompt

Use with a deep research mode, in a chat with memory off. Educational, not investment advice.

## Template

```
Today is [DATE]. Act as a biotech research analyst building an
educational landscape review (not investment advice) of [DRUG CLASS]
in [INDICATION].

Scope
1. Approved drugs: [REGULATORS] approvals only.
2. For each: indication split by genetic subgroup and line of therapy,
   approval date and regulator. Include any label expansions.
3. Pivotal trial for each approval: trial name, NCT number, phase, n,
   [PRIMARY EFFICACY ENDPOINTS], and key safety.
4. Pipeline: drugs still in clinical development, with sponsor, phase,
   setting (monotherapy or combination) and NCT number.

Sources, highest to lowest
regulator label or approval > peer reviewed paper or conference abstract
> trial registry > company press release > reviews and news >
blogs, forums, AI summaries.
Efficacy and safety numbers must come from the top two tiers only.
If sources conflict, use the higher tier and note the conflict.

Rules
Every claim gets a citation: source name, source type, publication
date, and a PMID, DOI or URL.
Confidence per row: High (regulator or primary source, directly
states it), Medium (lower tier or indirect), Low (could not confirm).
If you cannot find something, write "source not found". Do not
estimate or fill gaps.
Use only web sources. Do not use any connected apps.

Output
Table 1: approvals. Table 2: pivotal data. Table 3: pipeline.
Then 5 bullet points on how the competitors differ, each cited.
Then a list of every claim you could not verify.
```

## What changed from my first version (6.5/10)
- Added an output format (tables), so the result can be checked row by row
- Named the regulators, genetic subgroups, lines of therapy and endpoints instead of leaving them open
- Defined the confidence scale and added a rule for conflicting sources
- Asked for PMID, DOI or URL so every citation can be checked

## First run (menin inhibitors in acute leukaemia)
The report followed the tables, but added uncited reasoning in "Key Findings" and "Recommendations",
and sections I did not ask for. Lesson: reasoned is not sourced, and extra sections are where weaker
sourcing hides.
