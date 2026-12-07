# Self correction chain (draft, critique, rewrite)

**Use it for:** improving any piece of writing (a LinkedIn post, a summary, a one page note) with 3 separate prompts instead of one.

## The chain

Run each step as its own message, in order.

**Step 1: draft**
```
[your normal prompt for the piece: context, task, constraints, format, example]
```

**Step 2: critique**
```
<draft>
[paste the output of step 1]
</draft>

You're [A DEMANDING READER, e.g. a sceptical biotech recruiter who reads 50 of these
a day]. List the 5 biggest weaknesses of the draft in <draft> tags. Be specific.
Don't rewrite it.
```

**Step 3: rewrite**
```
<draft>
[paste the output of step 1]
</draft>

<critique>
[paste the output of step 2]
</critique>

Rewrite the draft in <draft> tags, fixing every point in <critique> tags.
[WORD LIMIT]. Don't add any facts that aren't in the draft.
```

## Notes

- **Judging is a different job from writing.** A model asked to write and judge in one go goes easy on itself. A separate critique step found an angle a single prompt missed.
- **Check the final version against your source.** In my test, the rewrite added claims I never made. The last line of step 3 is there to stop that, but check anyway.
- **Chain only when a step needs the previous step's output.** Independent tasks, like summarising 3 companies, can run in parallel.
