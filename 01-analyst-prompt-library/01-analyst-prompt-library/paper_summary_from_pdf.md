# Paper summary from an attached PDF

Attach the PDF first, then paste the prompt under it, in a fresh chat with memory off.

## Template

```
You are a biotech analyst writing an educational summary (not investment
advice) of the attached paper: [PAPER]. Use only the attached PDF. No web
search, no connected apps, no prior knowledge.

For each item below, first give a quote of under 15 words or the section
and paragraph, with its page number, then write your one line summary.
If the paper does not state it, write "not stated in paper".

Items: design (phase, randomisation ratio, blinding, comparator);
population (key eligibility incl. biomarker selection, n per arm);
primary endpoint and result (intention to treat, both arms, hazard
ratio with 95% CI and P value); secondary endpoints and results;
safety (most common adverse events, discontinuations, deaths);
limitations (from the Discussion only).

Keep background or historical statistics out of results. If a number
comes from the introduction, label it "background".

Output: one table with columns Item | Quote or location | Page | Summary.
Then list anything you could not find.
```

## What changed from my first version (5/10)
- Attach the PDF. Without it the model has to find the paper itself and may fill gaps from memory
- Kept my own "not found" rule instead of dropping it
- Added an output format, the background rule and the quote first rule
- Asked for short quotes or locations, because models may refuse long verbatim quotes on copyright grounds

## Run on the tebentafusp phase 3 paper (NEJM 2021)
8 of 8 rows matched the paper. The model kept the historical survival figure as background and flagged a
59% vs 58% inconsistency inside the paper. PFS medians were read from a figure, so treat those as approximate.
