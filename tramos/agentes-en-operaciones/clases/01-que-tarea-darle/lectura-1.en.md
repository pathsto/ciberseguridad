---
original: 838d8667e41c
---
# Three questions before handing over the work

## Being well written says nothing

An **agent** is a program where a language model chooses the steps: it asks to read something, looks at what came back and uses that to decide what to ask for next. It answers in tidy, confident sentences. It writes them the same way when it’s right and when it’s wrong, so the tone doesn’t tell you which of the two happened.

That’s why, before giving it a task, it helps to look at the task and not at the answer. Three questions:

| Question | What you write down | What doesn’t count |
| --- | --- | --- |
| **What does it cost to check?** | The minutes it takes to do by hand and the minutes it takes to check it came out right | “You can see it straight away” |
| **Who would notice a mistake?** | Someone who would realize **even if nobody sits down to check**, and why | “Whoever reviews it” |
| **Can it be undone?** | How you go back, and whether any damage is left along the way | “It hardly ever fails” |

The second is the one people skip most. A mistake can be of two kinds: something that’s there and is wrong, or something that’s **missing**. What’s wrong can be looked at. What’s missing doesn’t appear in the result, and has to be looked for somewhere else.

## A worked case

Fictional case. A puppet theater has two security tasks and wants to give them to a model.

**A. Say which computer a suspicious file was opened on.** Looking for it by hand in the logs takes 30 minutes.

- *Checking:* 2 minutes. The answer cites a line of the log; you open it and read it.
- *Who would notice:* whoever uses that computer. They’re asked to leave it, they say they weren’t in that day, and the search starts again.
- *Undoing:* the name is corrected in the case note. Nobody touched anything.

**B. Go through 500 emails and say which were deceptive.** By hand it takes four hours.

- *Checking the ones it flagged:* 5 minutes. You open them and see.
- *Who would notice:* if it flagged one too many, the person who was expecting that email. If it missed one, **nobody**: the list doesn’t say what it left out.
- *Undoing:* adding a line is easy. First someone has to know it’s missing.

Looking only at the minutes, B seems better: five against four hours. But those five minutes check what’s on the list. To know whether something is missing you’d have to read all 500, and then nothing has been saved.

Task A is a good one for a model. B, as it stands, isn’t. Not because the model is bad at it, which the case doesn’t say, but because nobody would find out.

Before the check, cover the page and say the three questions, with what doesn’t count for each.

> **Source:** thinking about what could go wrong, and how it would affect the work, before deploying an agent, adapted from “Approach adoption very carefully” in [Thinking carefully before adopting agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-06/Thinking-carefully-before-adopting-agentic-AI.pdf), by the UK’s National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: translation and summary. The three questions, the table and the case are our own.
