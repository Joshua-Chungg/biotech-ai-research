# Press release fact check

**Use it for:** checking every claim in a summary (my own, an AI's or a journalist's) against the company's original press release.

## Prompt

```
<press_release>
[paste the company's press release]
</press_release>

<summary>
[paste the summary to check]
</summary>

Context: I verify every fact before it goes into my research.

Task: Check every factual claim in the <summary> against the <press_release>.

Constraints:
- Give each claim one verdict:
  "Full match": same fact, same number (rounding to 1 decimal place is fine)
  "Partial match": right direction, but the number, wording, period or units differ
  "Not a match": the press release says something different
- Check numbers for the right period (quarter vs year), comparison (vs last
  quarter vs last year) and units ($m vs $bn).
- If the press release doesn't mention a claim, write "Not mentioned in press
  release, unable to verify". Don't guess.
- Quote the press release word for word.
- Use only the material in the tags. Do not search the web or use any
  connected apps or tools.

Format:
| Claim | Verdict | Exact quote from press release | Note |

Example row (made up):
| Revenue went down by 6% | Partial match | "revenue decreased 5.7%" | Rounded beyond 1 decimal place |
```

## Notes

- **This is source data verification for research.** In clinical trials, nothing counts until it matches the source document. The same rule applies to AI summaries.
- **The most common real errors** are the wrong period, the wrong comparison and the wrong units, not invented numbers.
- **"Not mentioned" is not "Not a match".** A claim the source doesn't cover can't be verified either way.
