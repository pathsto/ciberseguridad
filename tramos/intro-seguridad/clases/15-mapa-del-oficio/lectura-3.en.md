---
original: d199cdf7d3c9
---
# An observation someone can use

## Reading someone else's model (10 min)

Your project for this stage is the threat model of an everyday system. You validate it yourself. To find what is missing, it helps to read it as if it were someone else's. You practise first on other people's models and then on your own.

It is read in two reviews. Each one looks at one half, so you do not search for everything at once:

| | What it looks at | Questions |
|---|---|---|
| **Review 1** | The diagram and the threat rows | Does the drawing match how the system works? Does each row talk about something that is in the drawing? Does what it says about the controls match the records? |
| **Review 2** | The tree, the controls and the verification report | Does each state have a record? Can each control be checked? Does the report say what is not known? |

### Four parts

An observation is useful if whoever receives it can do something without asking you anything:

1. **Where.** The code: F3, row 5, branch 2.1.
2. **What I saw.** The fact, without adjectives.
3. **Why it matters.** The record or the rule, and what decision it changes.
4. **What I ask for**, with a label: **Must fix**, **Needs clarifying** or **Suggestion**.

“The part about the controls is weak” says none of that. This one does: “*Row 6.* It says there is a control because everyone was asked to log out. No record shows that people do it, and this way the row looks settled. *Must fix:* change it to ‘Not on record’”.

Talk about the text, not about the person who wrote it. Do not rewrite it yourself: point it out and let them decide. And note at least one thing that is right, with its reason, so that they do not change it by accident.

### If the two reviews disagree

1. **Check whether they are talking about the same thing.** Sometimes one is looking at the drawing and the other at the tree.
2. **If a record settles it, the record wins.** There is no vote, and the more experienced person does not win.
3. **If the information is missing, it stays as an open question**, with a note of who should be asked.
4. **If both hold up, whoever wrote the model decides** and notes why.

### Nobody's data

- To review a model you **do not need** passwords, screenshots, real lists or access to the system. If you are not sure what a screen shows, ask which columns it has.
- If you find a person's data, **do not copy it** into your observation. Say where it is and ask for it to be removed before going on.
- Reading a model does not give permission to test anything (class 4).
- The project gets published. If the system exists, remove anything that would let someone locate it, or use an invented one.

**Fictional case.** A pottery workshop keeps its classes in a spreadsheet. On record: **a.** the teacher and an assistant open it with their own accounts; **b.** it has name, email and time; **c.** there is no record of who can delete rows; **d.** it is copied on Fridays and nobody has recovered anything from that backup. The threat model received these observations:

1. “The diagram is hard to understand.”
2. “Row 3: it says someone can read a student's phone number. The spreadsheet has no phone numbers (b). Must fix: change it to the email or remove it.”
3. “Must fix: I would use another program for the spreadsheet.”
4. “Can you send me a screenshot of the full spreadsheet, so I can see what it shows?”
5. One review asks to remove the row “the spreadsheet is lost”, because there is a backup. The other asks to keep it.

With no help: decide which ones can be used as they are and rewrite the ones that cannot. Settle number 5. Keep the sheet: the check comes back to this case.

## To take away

- A role is recognized by its tasks. A job can combine several, and a framework is cited with its version.
- NICE and ECSF do not match one to one: say what they have in common and what is left out.
- An observation says where, what, why and what it asks for.
- Two reviews do not vote: you look at the record.

> **Sources:** what to look at is adapted from [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), section “Review and Validation”, by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Explaining why, talking about the text and not the person, and using labels, from [How to write code review comments](https://google.github.io/eng-practices/review/reviewer/comments.html); that facts weigh more than opinions and that the agreement is written down, from [The Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html). Both are by Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), and are about reviewing code. Changes: translation, adaptation to threat models, and our own split into two reviews, rules about data and case.
