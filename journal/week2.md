# Week 2: Prompting

30 Nov to 7 Dec 2026. Weekly quiz: 13 / 15.

## Key ideas

- **The 5 parts of a prompt:** context, task, constraints, output format, example. The long document goes first so the AI reads it, then the question.
- **Examples beat rules:** if my example breaks my own rule, the model follows the example. My examples broke my rules three times this week before I fixed it.
- **XML tags and structured output:** tags create clear boundaries so the AI can find each part of the prompt, and they separate my instructions from the material. JSON is for when the output goes into code; a table is for people.
- **Profile vs Project instructions:** rules for every chat go in the profile; rules for one trial go in that trial's Project.
- **Chain of thought vs prompt chaining:** chain of thought is showing the working in one answer. Chaining is several prompts where each output feeds the next. Independent tasks run in parallel; anything that needs earlier results is chained.
- **Meta prompting:** when I'm not sure what I want, I get the AI to interview me one question at a time, so each answer shapes the next question.

## Python

- **Dictionaries (read vs write):** `mcaps["SNDX"]` reads the value; `mcaps["SNDX"] = 0.95` changes it. This took me all week to get right.
- **Loops, running totals, sorting:** a running total needs `total = 0` before the loop, or I get a `NameError`. ISO dates sort correctly as text because the year comes first.

## Things that went wrong, and what I do now

- With Gmail connected, a model searched my inbox instead of using the email I pasted. Now every prompt says: use only the material in the tags, no connected apps.
- A model said it had saved a file to my Project. I check actions now, not just facts.
- Testing 4 criteria in one made up patient hid any miss. Now it's one test per criterion.
- The self correction chain's rewrite added claims I never made. I check the final version against my source.

## Reflection

- What worked: 
- What was hard: 
- Best prompt I wrote this week: 
