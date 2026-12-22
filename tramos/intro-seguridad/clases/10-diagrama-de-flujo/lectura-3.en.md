---
original: e5f3feb0ef1f
---
# A drawing that can be checked

## The toy library (8 min)

A neat diagram can be wrong. Before using it, put it through three checks:

1. **Ins and outs.** Look at each process and each data store. Where does what it holds come from? Who uses it?
2. **One piece of data, end to end.** Choose one and follow it arrow by arrow to every place where it ends.
3. **One record per arrow.** Each flow has to rest on something someone said, showed or wrote. If that is missing, it goes on a list of **open questions** next to the drawing. You do not draw what you assume.

A process can be too big. If it contains tasks with different permissions, split it: with a single piece, the boundary between those tasks cannot be drawn.

**Fictional case.** The El Trompo toy library lends games. This is what is known:

- On the page, anyone can see the games and their pickup times.
- The treasurer logs in to the same page with her password and records who has paid the fee. The next day, the payment appears in the fee list.
- A member types her number and the page tells her whether she owes the fee.

And this is the diagram a volunteer made:

| Piece | Name |
|---|---|
| E1, E2 | Member, Treasurer |
| P1 | Toy library page |
| D1, D2 | Games and times, Fees |

| Flow | From → to | Data |
|---|---|---|
| F1 | E1 → P1 | Member number |
| F2 | P1 → E1 | Games, times and whether she owes the fee |
| F3 | D1 → P1 | Games and times |
| F4 | D2 → P1 | Fee status |
| F5 | E2 → P1 | Password and payments received |

Draw it and put it through the three checks, without help. Mark what you would add, what you would split and what you would leave as a question. For each mark, write down what you are relying on. Two gaps look alike but are not solved the same way. Keep your sheet: the check comes back to this case.

## Takeaways

- Name the data that travels. Screens and buttons tell a different story.
- Put a boundary where who controls a piece, or who may use it, changes.
- The boundary shows where to ask. Whether there is a control has to be proved separately.
- What is not on record goes on the list of questions, not in the drawing.

> **Sources:** adapted from [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), section “System Modeling”, by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, the three checks and the case. Link only: Microsoft Learn, [Process](https://learn.microsoft.com/en-us/training/modules/tm-create-a-threat-model-using-foundational-data-flow-diagram-elements/2-process-the-task-element), on processes with several tasks.
