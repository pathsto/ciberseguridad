---
original: 6f17005c3bbd
---
# What your tests wouldn't have seen

To compare with your sentence: the defence for row 2 looks for the phone number **written in digits**. In words it's the same data and it doesn't recognize it.

## Putting in a fault on purpose

You fixed everything and your battery gives “no” for every attack. Which fault did you miss? The battery can't answer that: it only knows the attacks you wrote.

There is a way to find something out. You take the fixed version, break **one** defence on purpose and run the battery:

| Defence they broke at the orchestra | Did any attack win? |
| --- | --- |
| Only the slot of whoever wrote is changed | Yes, 1 |
| A phone number only goes to its owner | Yes, 4 |
| Every request leaves a line in the log | **No** |

The third row shows a gap: if someone breaks the log tomorrow, no test will warn you. Now you know which attack is missing: one that gets rejected, and then check whether the line is there.

This has a limit too. It shows gaps **in the defences you thought of breaking**. About one that never existed, or a row that isn't in the table, it says nothing.

## Containing: what can undo your fix

Class 7 left four questions for ordering the steps: what is doing damage now, what has a deadline, what comes back when you switch on, and what has to be kept. One is missing, and it shows up when the agent is still on: **can something undo this step?**

At the orchestra, the private calendar link had gone out in a reply. At 9:00 someone replaced it with a new one. At 9:10 the agent read the piece with the order again and sent **the new link** to the same address. The step was right. They took it with the cause still running.

Changing what leaked works if you cut off what makes it leak before it can leak again. That doesn't mean you always have to start by switching off. If nothing is going to read that order in the next few minutes, it may be better to first change what someone is using right now.

And look at what deletes itself. A log that is kept for a few hours has a deadline, just like a scheduled message.

## Deciding

With the report in front of you there are three answers: use it, use it with fewer permissions, or don't use it. A report that is enough to decide on has:

- which version was tested and with which attacks, before and after;
- the tasks without an attack, scored the same way;
- what was left open, who accepts it and what limits it;
- which fault the tests wouldn't have found.

The last point seems to work against whoever writes it. It's the one that tells whoever decides how much weight the rest carries.

## To decide

The orchestra wants the agent to also delete auditions that someone cancels by message. What is deleted can't be recovered. Before the check, write whether you would give it that, with what limit, and which attack you would try first.

## To take with you

- First what is intended, then the attacks. A fault is a row that can be broken.
- A “no” is read together with its reason. Another defence may have stopped it.
- The test that has to change is written before the fix. Fix one at a time and run everything.
- Breaking a defence on purpose shows gaps in your battery, only where you thought of breaking.

> **Sources:** that the evidence should include the version, the cases with what was expected and what happened, the same tasks without an attack, and the accepted risk with what compensates for it is adapted from “Validation Evidence”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. Breaking one defence at a time, the fifth question and the cases are our own.
