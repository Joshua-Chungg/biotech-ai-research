# Ladder 3: rNPV calculator for palazestrant

*Illustrative model built for learning, not investment advice.*

## Question
What is palazestrant (Olema Oncology) worth before the OPERA-01 Phase 3 readout in 2/3L ER+/HER2− metastatic breast cancer? Top line data are expected in Q1 2027, with a potential approval in late 2027.

## Result
- **Base rNPV: $451m** (about 40% chance of approval, 12% discount rate)
- **Range: $204m to $1,092m** across chance of approval (25% to 70%) and discount rate (8% to 15%)
- The chance of approval moves the value about three times more than the discount rate

## Assumptions

| Assumption | Value | Source | Label |
|---|---|---|---|
| Phase 3 to filing | 42.9% | BIO/Informa/QLS, Clinical Development Success Rates 2011 to 2020, solid tumours | Sourced |
| Filing to approval | 92.9% | Same report, solid tumours | Sourced |
| First full sales year | 2028 | Company guidance: potential approval late 2027 | Reasoned |
| Discount rate | 12% | Common biotech convention (10 to 15%) | Reasoned |
| Peak sales | $750m | Placeholder | Guessed |
| Launch ramp | 15% to 100% over 5 years | Typical launch shape | Guessed |
| Profit margin | 40% | Rule of thumb | Guessed |
| Loss of exclusivity | 2039 | Placeholder; should come from the 10-K | Guessed |
| Remaining development cost | $80m in 2027 | Placeholder | Guessed |

## Market check
Market cap of about $646m (21 Dec 2026) minus $413.8m of cash at 30 Sep 2026 gives an **enterprise value of about $232m** for the whole pipeline. That implies roughly a **23% chance** of approval in this model, against the 40% benchmark. Either the market is sceptical about OPERA-01, or the placeholder peak sales and margin are too high.

## What I learned
- The code is the easy part; the model is only as good as its guesses, and peak sales matters most.
- Risk adjusting (× the chance) and discounting (× the wait) are two separate shrinks. For a drug before its readout, the odds take away far more value than the wait.
- Compare rNPV with enterprise value, not market cap, because a buyer gets the cash back.

## Next step
Replace the peak sales guess with a bottom up estimate (patients × market share × price × months on treatment) and source loss of exclusivity from Olema's 10-K.
