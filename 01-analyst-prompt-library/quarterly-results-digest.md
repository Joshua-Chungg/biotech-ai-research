# Quarterly results digest

**Use it for:** pulling the numbers that matter out of a small or mid cap biotech's quarterly results release.

**Educational only. Not investment advice.**

## Prompt

```
<results>
[paste the quarterly results press release here]
</results>

I'm building an educational biotech research portfolio. This summary feeds a one
page note on whether [COMPANY]'s cash comfortably covers it to its next major
catalyst ([CATALYST AND DATE]). The reader is a junior biotech analyst.

Using only the [QUARTER] results in <results> tags (quarter ended [DATE]), build a
table with the columns Metric | This quarter | Same quarter last year | Change |
Source sentence. Rows: cash and investments, operating cash flow, product revenue,
R&D, SG&A, stated cash runway.

I'll cite every number, so use only the pasted text. If a figure isn't there,
write "not reported" and don't estimate. Quote runway guidance as stated; don't
calculate it.

Use only the material in the tags. Do not search the web or use any connected
apps or tools.

Example row (made up):
| Product revenue | $52.1m | $41.0m | +27% | "Net product revenue was $52.1 million..." |

Under the table, add 3 bullets on what matters for the cash runway question.
Under 200 words in total. Label it "educational, not investment advice".
```

## Notes

- **The purpose line does the most work.** Telling the model the summary is for a cash runway question tells it which numbers matter.
- **Net loss is not cash burn.** Net loss includes non cash items like share based pay. Operating cash flow is the better measure of burn.
- **Label the quarter exactly.** "Q3 results" can mean the quarter ending in September or the release in November.
