---
original: 3bc58cf0efb8
---
# Reference: the threats

## To check any list

| Question | If the answer is no |
|---|---|
| Does each row have a code that is in the diagram? | A piece is missing, or the row is about another system |
| Does the data it names pass through that place? | Look for it in the flow. If a record says it is not there, remove the row and note which record |
| Does it state a single fact? | Split it in two |
| Does the category come from what is lost? | Go back to the sentence, not to how serious it sounds |
| Do each “Yes” and each “Partly” have a record? | Change it to “Not on record” |
| Does each “Not on record” have a question someone could answer? | Write it, and who to ask |
| Does every row say what could be lost, without giving steps to achieve it? | Take out the steps |
| Did you say which places you did not go through? | Add it |

**How many.** Six to eight is a measure for this project. Six rows that can be followed are worth more than twenty that cannot. The example has nine, to give you more to compare with. A missing category is not a problem, if you noted that you asked the question.

## The full example: Cordel Azul

**Fictional case.** Your rows may be different.

| No. | Place | Category | What could happen | Is a control on record? | What is left to ask |
|---|---|---|---|---|---|
| 1 | E1 | Spoofing | Someone who left the company logs in with “deliveries” and enters a package that does not exist | Not on record (R3) | Who changes that password and when? |
| 2 | E2 | Spoofing | Someone says another person's code and picks up their package | None on record. It is on record that nothing else is asked for (R5) | How does the person waiting for it find out? |
| 3 | E3 | Repudiation | An employee denies having marked a handover and nobody can show who it was | Partly (R6): day and time are kept, and the account is shared | Can each of them have her own account? |
| 4 | F6 | Information disclosure | Anyone types consecutive numbers and sees who is waiting for a package | None on record. It is on record that the page shows the name (R4) | Does it need to be shown? |
| 5 | F8 | Information disclosure | Someone shopping reads other people's names and codes on the sheet | None on record. It is on record that it is in plain view (R10) | Where could it be kept? |
| 6 | D1 | Tampering | Someone without permission marks as picked up a package that is still in the shop | Partly (R8): “deliveries” does not open Pickups | What else can write to the list? |
| 7 | P3 | Elevation of privilege | The “deliveries” account sees the pending packages with their codes | Yes (R8), tested on Thursday | Is the test repeated when the program changes? |
| 8 | D1 | Denial of service | The list is lost and nobody knows whose package is whose | Partly (R13): it was recovered from the disk. The disk is on the same premises | Is there another copy outside? |
| 9 | P3 | Denial of service | Pickups fails and nothing can be handed over | Partly (R9): on Tuesday packages were handed over using the sheet. There is no record of whether those handovers were marked afterwards | Who enters them when it comes back? |

There is one “Yes”, four “Partly” and four “Not on record”.

**Not gone through:** Tampering and Denial of service on F1 to F5; P4 and D2, except for row 8. It goes in the report.

### What made you hesitate

- **The sheet is in two rows, with opposite signs.** In 9 it helps: it makes handovers possible when the program fails. In 5 it is the problem: it shows the codes. Removing it solves one and breaks the other. The control has to work for both.
- **Row 2 and row 5.** Reading a code is one thing; using it is another. They are two different facts with two different controls.
- **R15 and row 5.** TLS does not touch it: the sheet does not travel over the internet. If you noted “someone reads F1 on the way”, that is another row, with a “Yes” that was said and not tested.
- **Row 1.** The account being shared is not Spoofing: the drivers use it with permission. It is when someone who no longer works there uses it.
- **One row's control can create another row.** Because of R7, someone says three wrong codes and nobody can pick up for thirty minutes: P3, Denial of service. If you noted it, it is valid.
- **No row accuses anyone.** The records do not say that a package has gone missing.
