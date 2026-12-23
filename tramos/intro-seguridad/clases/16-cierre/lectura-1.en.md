---
original: 14c5e425f6e1
---
# When is it finished?

## Following a thread (10 min)

This class closes the stage. You will go back over what you found hardest, finish your threat model and rehearse the oral. It takes about six hours. It is best spread over six sessions, on different days:

| Session | How far | Time |
|---|---|---|
| 1 | The opening question, the review and the three readings with their checks | 1 h 2 |
| 2 | What you found hardest | 49 min |
| 3 | Your project's diagram and threats | 1 h 17 |
| 4 | The tree, the controls and the report | 1 h 8 |
| 5 | The oral rehearsal and the planted error | 1 h 10 |
| 6 | The new cases and the submission | 31 min |

If you have already finished part of the project, sessions 3 and 4 will be shorter.

Completing the class does not pass the stage. The challenges, the project review and the oral are separate. A challenge is a problem with no steps or hints, which shows whether you have mastered a unit (three to five classes in a row). Nobody can pass the stage yet: only one challenge has been published, on classes 1 to 3, and those for the other units have not been published yet.

A threat model can always grow. That is why “I can't think of anything else” does not tell you whether it is finished. Counting rows does not either. In this stage we use another rule: **it is finished when someone else can follow each answer back to a record, and what is not known is written down**. Finished does not mean that every threat is there. Nobody can promise that.

**Worked example · fictional case.** A building has a barbecue area. The neighbors book it on a page, with their name and apartment, and the caretaker reads the bookings on his cell phone. Let's take one piece of the model and follow a thread:

| Step | What the model says | What I check |
|---|---|---|
| Diagram | F2: from the page to the neighbor. Dates taken, with name and apartment | On record: the page shows that, with no account |
| Threat | Row 3, F2, Information disclosure: anyone can see which night each neighbor will not be at home | It talks about data that is in F2 |
| Tree | Root: finding out, without permission, which nights an apartment is empty. Branch 1: reading it on the page. Possible | The root names the same harm as the row |
| Control | The page shows only “taken” | It touches branch 1 and row 3 |
| Test | Look at the page with no account: no name appears. Book a test date: it works | One test on each side |
| Report | “There is no record of who else receives the caretaker's list” | What is missing is stated |

The thread does not break. Each step names the one before it.

### Five checks for any model

1. **From the system to the drawing.** Each arrow comes from a record. Each record appears in the drawing or beside it, as a question.
2. **From the drawing to the rows.** Each row has the code of a place and talks about data or a service that is there. If a threat harms nothing in the diagram, something is missing from the drawing or the row assumes something.
3. **From the rows to the tree.** The root is a harm that is already on the list. The states move up by the AND and OR rules.
4. **From the tree to the controls.** Each control says which row or leaf it changes, and how it is tested on both sides.
5. **From everything to the report.** It says what was checked, what someone told you and nobody tested, what is not known and what the work does not show.

**Complete a reason.** The barbecue area model also proposes “changing the lock on the roof terrace”. Finish this sentence on your sheet: “Before discussing whether it is a good idea, I ask which row or leaf it changes, because…”.

> **Sources:** the underlying question, “Did we do a good enough job?”, is the fourth one in the [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That the diagram should reflect the system and that measures should be testable is adapted from [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), section “Review and Validation”, by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, plus our own rule for saying “finished”, five checks and case.
