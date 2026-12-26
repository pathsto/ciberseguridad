---
original: bc6ffd6ddff2
---
# One approval, one action

To compare with your row: `renovar` acts on behalf of whoever sent the message and only on their loans. If both renewals work, the loan gets fourteen more days instead of seven, and the member who was waiting for the drill goes without it. The second one has to be noticed: for example, by rejecting it if that message already renewed that loan.

## What gets approved

A person looks at the screen, reads “renew loan 31” and says yes. That yes counts for that, and nothing else. For the program to respect it, it saves the whole request before asking and, when the yes arrives, it carries out **what was saved**, not whatever the model asks for at that moment.

A useful approval has four things:

- **The exact action:** the tool, the object and the data.
- **Who gives it,** and whether their account can give it. The model can’t approve: it has no tool for that.
- **A single use.** It’s marked as spent before acting. If something fails afterwards, another one is requested.
- **Another look at the limits when it’s carried out.** Something may have changed between the request and the yes.

OWASP’s guide adds an expiry, so that a yes given today doesn’t work next month.

## What gets written down

The log answers three questions about each action: who did it, on whose behalf and, if there was an approval, who gave it. If it only says `agente` (agent), a month from now nobody will be able to tell a booking a group asked for from one the model made up. Rejections are written down too: they’re the sign that someone, or something, is trying a path.

## A test that can fail

You finish the limits, run the scripts and everything comes out right. One question remains: does it come out right **because of** the limits? Take one off and run them again. If nothing fails, there are two possibilities: no test looks at it, or another defence covers the same thing. Take both off and see.

## What a fake model shows

In this project the model is a **fake model**: a program that returns requests already written in a script. It doesn’t read the message. In an improper script it asks for the wrong thing every time, and that’s why it’s useful for testing the program.

A sample of what you can say afterwards, and what you can’t:

| Claim | Does it hold? |
| --- | --- |
| “With these ten scripts, the program did what it should” | Yes: they were run and the database was checked |
| “A real model will ask for the right thing nine times out of ten” | No: no model took part |
| “No request can do harm” | No: only these were tested |

## To take with you

- Don’t only ask whether the model will obey someone else’s order. Ask what it can achieve if it does.
- The limit compares data the model doesn’t choose. It doesn’t look for words.
- First, what shouldn’t go through is rejected; then, what has consequences waits for a person.
- A yes counts for one action, once.
- If nothing fails when you take a limit off, you still don’t know whether it works.

> **Source:** separating deciding from carrying out, tying the approval to the exact action, making it single-use and with an expiry, and not acting if any of that fails, adapted from “High-Impact Action Integrity Controls” and “Tool Authorization Middleware”, in OWASP’s [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own summary. The table and the examples are our own.
