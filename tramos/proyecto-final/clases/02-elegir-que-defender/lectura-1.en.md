---
original: 0ad3523e1cb9
---
# From a fear to a scenario

## Four questions

**Threat modeling** means thinking, with the drawing of the system in front of you, about what can go wrong and what to do about it. It’s organised around four questions:

1. What are we working on?
2. What can go wrong?
3. What are we going to do about it?
4. Was it enough?

You’ve already answered the first: it’s the inventory, the diagram and the access table from phase 1. This phase answers the second and the third, and leaves the fourth ready.

## A fear can’t be compared

“We get hacked” doesn’t say what would happen or to whom. You can’t choose anything with that. A **scenario** tells a short story and has four parts:

| Part | Question |
| --- | --- |
| Cause | What makes it possible today? |
| What happens | Which event would be seen? |
| To whom | Who is harmed? |
| Evidence | Where did you see that it’s possible today? |

The evidence is what separates a scenario from a film. It doesn’t prove that it happened. It proves that the door is open.

## A worked case

Fictional case, the toy library from phase 1. It lends board games. A program reads the emails that arrive and writes requests in a spreadsheet. An outside company sends the reminders. The last copy of the spreadsheet is five weeks old.

| | R1 | R2 |
| --- | --- | --- |
| Cause | The program writes down whatever the email says, without looking at who sends it | The backup stopped being made and nobody gets a warning |
| What happens | An email records the return of a game that didn’t come back | Someone deletes a sheet by accident and there’s nowhere to recover it from |
| To whom | The next person waiting for it | The toy library and those who have games |
| Evidence | The program’s code, where it reads the email | The date of the last file in `copias/` |

Look at three decisions:

1. **R2 has no attacker.** Mistakes, breakdowns and things forgotten do harm too. If all your scenarios have a villain, you haven’t looked everywhere.
2. **R1 doesn’t say whether the email was deliberate.** It could be a trick or a mistyped number. The cause is the same, and so is the fix.
3. **Who is harmed isn’t always the organization.** In R1 the one who loses out is someone who doesn’t use the system that day.

## Where to look

Go back to your three papers from phase 1:

- **The rows with an asterisk** in the access table: someone can do more than their task needs.
- **The arrows that cross a boundary** in the diagram: something chosen by another person comes in. If an agent reads it, assume that at some point it will take that text as an order.
- **What isn’t known:** sometimes the cause is that nobody is looking.

There’s no need to write everything that comes to mind. You need scenarios that differ from each other: if two have the same cause and the same harm, they’re one.

> **Source:** the four questions and the idea that each threat gets a response, adapted from “Addressing Each Question” in [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, translation, the four parts of the scenario and the example.
