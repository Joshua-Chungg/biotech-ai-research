# Catalyst extraction

**Use it for:** listing every upcoming catalyst in a press release, results release or investor presentation, for a catalyst calendar.

**Educational only. Not investment advice.**

## Prompt

```
<document>
[paste a press release, results release or investor presentation]
</document>

Context: I'm building an educational biotech research portfolio. I keep a catalyst
calendar for my coverage list.

Task: List every UPCOMING catalyst for [COMPANY] mentioned in the <document>.

Constraints:
- A catalyst is a future event that could move the share price: a trial readout,
  a regulatory decision, a conference presentation, or a product launch.
- Quote the timing exactly as the company states it. Don't convert it
  (for example, never turn "first half of 2027" into "Q1 2027").
- If no timing is given at all, write "Not specified". Don't make up a date.
- Ignore events that have already happened.
- Use only the material in the tags. Do not search the web or use any
  connected apps or tools.
- Label the output "educational, not investment advice".

Format:
| Event | Type | Timing (as stated) | Source quote |

Example row (made up):
| Phase 3 topline data for XR-101 | Trial readout | "first half of 2027" | "We expect topline data from the Phase 3 trial in the first half of 2027." |
```

## Notes

- **Quote timing, don't convert it.** Turning "first half of 2027" into "Q1 2027" invents precision the company never gave.
- **No "impact" column.** Asking the model to predict share price moves is speculation. A source quote column makes every date traceable instead.
- **Company guidance beats the trial registry.** Registry dates are estimates that often go unupdated. Date each source in the calendar.
