# CRA query email to action list

**Use it for:** turning a monitor's (CRA's) query email into a structured JSON action list with owner, deadline and priority.

**All emails, trials, sponsors and subject IDs here are made up. Never paste real trial or patient information into an AI tool.**

## Prompt

```
<email>
[paste the email here]
</email>

<context>
I'm a clinical trial assistant. I want to turn CRA emails into an action list.
This email was received on [DAY DATE]. Use that to work out relative dates like
"next Thursday".
</context>

<instructions>
Read the email in <email> tags. Each time you find an action, add it to the list.
- Owner must be one of: "Josh", "Investigator", "Pharmacy", "Other".
- Priority: "high" = safety data, IMP, or anything due before the monitoring visit.
  Otherwise "low".
- Dates in YYYY-MM-DD format. If there is no deadline, use null. Do not invent one.
- If a deadline is vague ("ASAP", "ideally"), set "needs_confirmation": true and
  give the reason.
- Do not make anything up. Review the list against the email before answering.
- Use only the email in <email> tags. Do not search or use any connected apps
  or tools.
- Output only a JSON list. No other text.
</instructions>

<example>
Email: "Hi Josh, the ECG for subject 2003-011 at visit 3 is missing from the ISF,
please file it before Friday 12 Dec. Also can Dr Khan re-sign the CV page when he
can? Thanks"
Output:
[
  {"trial": null, "details": "Subject 2003-011 V3", "action": "File missing ECG in ISF", "owner": "Josh", "deadline": "2026-12-12", "priority": "low", "needs_confirmation": false, "reason": null},
  {"trial": null, "details": "Dr Khan CV", "action": "Re-sign CV page", "owner": "Investigator", "deadline": null, "priority": "low", "needs_confirmation": true, "reason": "no deadline given"}
]
</example>
```

## Notes

- **Owners are roles, not names,** so the prompt works for any email. My first draft's example used a name that wasn't in the allowed list, which teaches the model that owners can be anything.
- **"Wait for confirmation" doesn't work.** A model answers once and stops. A `needs_confirmation` field flags the question instead.
- **JSON keys are case sensitive.** "Priority" and "priority" are different keys to code that reads the output.
- **Turn off connected apps.** With Gmail connected, the model searched my inbox instead of reading the pasted email.
