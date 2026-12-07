# Bull and bear case

**Use it for:** setting out both sides of a company from its own documents, without asking the model for a verdict.

**Educational only. Not investment advice.**

## Prompt

```
<sources>
[paste the company's latest results release and investor presentation]
</sources>

Context: I'm building an educational biotech research portfolio and [COMPANY] is
on my coverage shortlist. This feeds the bull and bear section of an initiation
note. The reader is a junior biotech analyst.

Task: Using only the documents in <sources> tags, set out the bull case and the
bear case for [COMPANY] across five dimensions: product sales growth, pipeline,
cash runway, valuation versus revenue, and key risks.

Constraints: Don't give a buy or sell verdict or a price target, because I'm
practising forming my own view. Tag every point as "sourced" (with the sentence
it came from) or "reasoning" (your inference). If the documents don't cover
something, say "not in sources" and don't fill the gap. Use only the material in
the tags. Do not search the web or use any connected apps or tools.

Format: A table with columns Dimension | Bull | Bear | Evidence. Then 3 questions
I'd need answered before forming a view. Under 300 words.

Example row (made up):
| Cash runway | Funded into 2028 per guidance | Spend rising faster than sales | sourced: "cash...sufficient to fund operations into 2028" |
```

## Notes

- **"Is this a good stock?" is the wrong task.** It has no single answer, so the model invents a verdict. Asking for both sides on dimensions I choose gives me the evidence to form my own view.
- **Sourced vs reasoning** separates what the documents say from what the model infers.
