# Week 1: Foundations of AI and LLMs

16 to 28 Nov 2026 (one week pause for interview prep)

## Key ideas, in my own words

> Fill these in yourself. One or two lines each. The prompts are reminders, not answers.

- **AI vs ML:** (what makes something AI but not ML? give your exclusion criteria example)
- **What a weight is:**
- **Next token prediction:** (what the model does at every step)
- **Tokens:** (what my tokenizer test showed: patient 1 token, pembrolizumab 5, medical text 1.62 tokens per word vs about 1.3 for everyday English)
- **Context window:** (the locum analogy)
- **Hallucination, cutoff, sycophancy:** (one line each, plus where each comes from)
- **Model tiers:** (frontier, balanced, small; why free tier comparisons mislead)
- **Brain vs plumbing:** (my scheduled task failure was plumbing, not the model)

## Bits to bytes (my repeated slip)

| Bits per weight | Bytes per weight | 7B model | 70B model |
|---|---|---|---|
| 16 | 2 | 14 GB | 140 GB |
| 8 | 1 | 7 GB | 70 GB |
| 4 | 0.5 | 3.5 GB | 35 GB |

Rule: divide bits by 8 to get bytes, then multiply by the number of weights.

## Experiments

| Day | Test | Result |
|---|---|---|
| 2 | Tokenizer on drug names | Rare names split into many tokens. Look alike drugs (pembrolizumab, nivolumab) can be swapped fluently. Always check drug and number pairings. |
| 3 | Long document recall (ICH E6(R3), Opus 5.5, incognito) | No slip on a page 1 or mid document detail. Risk is very long chats and small models. Restate anything critical. |
| 4 | Catch the AI out (5 questions, web search on) | All correct, held firm on "are you sure?". Search is grounding, not proof. |
| 5 | Same rNPV prompt in Claude, ChatGPT, Gemini | All DOIs real, but each had a subtler flaw: memory steered toward a conflicted area, a later corrected secondary source, a correction notice cited instead of the paper. Open every citation. |

## Best prompt I wrote this week

(paste it here)

## Reflection (3 lines)

1. What worked:
2. What failed:
3. Which shortlisted company I would most want to cover, and why:
