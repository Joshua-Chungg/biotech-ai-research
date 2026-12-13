# Readout summary: tebentafusp phase 3 (IMCgp100-202)
Educational, not investment advice.

## Problem
Company press releases are the first numbers investors see, but they come out before the data has been
fully cleaned and checked. I wanted to check whether they match the peer reviewed paper.

## What I built
- A reusable readout summary prompt ([prompt library](../01-analyst-prompt-library/readout_summary.md))
- A summary of the tebentafusp phase 3 paper (Nathan et al., NEJM 2021) ([summary.md](summary.md))
- A verification checklist: 15 rows traced to their page in the paper ([verification_checklist.md](verification_checklist.md))
- A press release check: the 23 Nov 2020 release vs the paper ([press_release_check.md](press_release_check.md))
- Market questions, marked as reasoned, not sourced ([market_questions.md](market_questions.md))

## How it works
Sources: the paper, the PubMed abstract (PMID 34551229) and the company press release (BioSpace copy,
as the company site was inaccessible). My rule: a number is only verified when every number in the row
matches the source exactly.

## What I learned
- The press release and paper disagreed on 4 of 6 numbers: 95% CI, P value, 1 year OS and control arm
  split. The paper is the version to cite because it is the peer reviewed, fully analysed version.
- I nearly missed two numbers because the sentence was split across a page break.
- Sometimes the number is not wrong, the precision is: "0.0001" and "<0.0001" mean different things.

## What I'd do next
- Run the same process on a readout from Olema.
