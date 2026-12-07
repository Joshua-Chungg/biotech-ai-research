# Earnings call digest

**Use it for:** summarising an earnings call transcript, with every point attributed to whoever said it.

**Educational only. Not investment advice.**

## Prompt

```
<transcript>
[paste the earnings call transcript here]
</transcript>

Context: I'm building an educational biotech research portfolio. The reader is
a junior analyst with 5 minutes.

Task: Summarise [COMPANY]'s [QUARTER] earnings call in <transcript> tags,
covering: guidance changes, new information not in the press release,
catalysts and dates, and what analysts pushed on in Q&A.

Constraints:
- Use only the <transcript>, because I'll quote it.
- If something isn't there, write "not mentioned on the call". Don't guess.
- Name the speaker for every point: CEO, CFO, or analyst name and bank.
- Use only the material in the tags. Do not search the web or use any
  connected apps or tools.
- Label the output "educational, not investment advice".

Format: one row per point, under 250 words.
| Section | Point | Speaker | Quote |

Example row (made up):
| Guidance | Cash runway extended to "into 2028" (was "into H2 2027") | CFO | "we now expect our cash to fund operations into 2028" |
```

## Notes

- **The value of a call is what isn't in the press release:** changed wording, dodged questions, and what analysts keep asking about.
- **One row per point**, not one column per section. It keeps the table readable and lets every point carry its own speaker and quote.
- If the company only has a webcast and no transcript, use the prepared remarks or the results release, and say so in the output.
