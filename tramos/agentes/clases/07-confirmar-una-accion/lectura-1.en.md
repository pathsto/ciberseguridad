---
original: 305acd64cabb
---
# Which actions wait for a person

## Where we start

In an agent, the model runs nothing: it writes which **tool** it wants to use and with what arguments. The program around it, the *harness*, decides whether to run it and gives back the result.

That decision starts with **permissions**: before each run, the program looks at the tool, the arguments and the task, and rejects whatever isn’t allowed. It asks its own rules, not the model.

Today we add a second question. Of what is allowed, what should wait for a person’s yes? The order matters: confirming doesn’t give permission. If an action is forbidden, a yes doesn’t enable it.

## Always asking isn’t free

We could stop at every step. It would be easy to program, and it has a cost: each question takes someone’s time, and the one that matters gets mixed in with the ones that don’t.

Choosing by how the verb sounds doesn’t work either. “Delete” is scary and sometimes breaks nothing. “Update” sounds calm and can send a hundred messages. You have to look at what ends up different.

## Two questions

1. **Can it be fully undone?** That means everything goes back to how it was and no trace is left that matters to anyone.
2. **Who does it reach before it can be corrected?** Only whoever uses the agent, or other people.

In this class we use a short rule:

| | It reaches only whoever uses the agent | It reaches someone else |
| --- | --- | --- |
| **It can be fully undone** | Goes ahead without asking | Waits |
| **It can’t be fully undone** | Waits | Waits |

Only one cell goes ahead. Whatever changes nothing, such as reading a piece of data the agent is allowed to read, goes ahead too: there’s nothing to undo.

It’s our own rule, and you can be stricter. The agent security guide from OWASP, an organisation that publishes open security guides, asks for explicit approval for high-impact or irreversible actions. In its code example, writing a file also waits.

## The worked case

Fictional case. A neighbourhood centre is trying out an agent that helps whoever is on duty in the office.

| Action | Can it be fully undone? | Who does it reach? | Decision |
| --- | --- | --- | --- |
| See which rooms are free | It changes nothing | Nobody | Goes ahead |
| Write a draft of the week’s poster, which only the office sees | Yes: it gets deleted | Only the office | Goes ahead |
| Delete that draft, which the program rebuilds exactly in a second | Yes: it gets rebuilt | Only the office | Goes ahead |
| Send the poster to the 80 members | No: the message has gone out | All 80 | Waits |
| Change the yoga time on the web page, which can be corrected in a minute | The text can; someone having read it can’t | Whoever reads it in that minute | Waits |

The two rows at the bottom aren’t alike. A sent message doesn’t come back. The time can be corrected, but whoever read it wrong has already planned their afternoon. That’s why both questions are needed.

Look at the third row too: deleting, in this case, takes nothing away from anyone. If the draft had changes made by hand that the program can’t rebuild, the answer would be different.

## What nobody classified

Tomorrow someone adds a tool and forgets to decide whether it asks. What does the program do with it?

The prudent thing is for it to **wait**. You write the list of what goes ahead without asking, and everything that isn’t on it asks. If the list were of dangerous things, an oversight would let the action through without anyone finding out. With the other one, the oversight costs one extra question, and that gets noticed.

OWASP asks for the same in other words: if risk classification or the check of the approval fails, the action isn’t run. The term is *fail closed*.

> **Source:** the actions that need approval, the code example and *fail closed* are adapted from “Human-in-the-Loop Controls” and “High-Impact Action Integrity Controls”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own examples. The two-question table and the neighbourhood centre are our own.
