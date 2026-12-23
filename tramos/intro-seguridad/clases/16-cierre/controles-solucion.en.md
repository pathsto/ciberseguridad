---
original: 3bc84015d4e1
---
# Reference: the tree and the controls

## To check any tree and its controls

| Question | If the answer is no |
|---|---|
| Is the root a harm that is on your list? | The row is missing or you changed the goal |
| Does each branch reach the root? | It is another goal or a step that is not enough |
| Do the states move up correctly? AND: cut if one child is. OR: cut only if all of them are | Move them up again |
| Does each “cut” have a record, and not “it never happened”? | Change it to “not on record” |
| Does each control name a row or a leaf? | It is a loose good habit: remove it or find what it changes |
| Does each control have its two tests? | Write the missing one. If it detects, the first is that the warning arrives |
| Is there anything for finding out, besides preventing? | Note that the box is empty |
| Is what goes first compared with another option? | It is not a priority yet |
| Does it say what state the root is in with the control in place and tested? | Add it. “Not on record” is a valid answer |

## The full example: Cordel Azul

**Fictional case.** The root comes from what the owner said and from row 2.

```mermaid
flowchart LR
  accTitle: Attack tree of Cordel Azul
  accDescr: The root, someone from outside takes a package that is not theirs, is an OR with three branches. Branch 1 is an AND between having the code, which is an OR with three leaves, and the condition that saying the code is enough. Branch 2 is an AND with two leaves. Branch 3 is a leaf. The states are in the table that follows.
  R["Someone from outside<br/>takes a package that<br/>is not theirs · OR"] --> A["1 Picking it up with<br/>its code · AND"]
  R --> B["2 Picking it up with<br/>no code · AND"]
  R --> C["3 Getting into the<br/>package room"]
  A --> A1["1.1 Having the<br/>code · OR"]
  A --> A2["1.2 Saying the code<br/>is enough"]
  A1 --> A11["1.1.1 Reading it on<br/>the sheet"]
  A1 --> A12["1.1.2 Reading it in the<br/>email of who awaits it"]
  A1 --> A13["1.1.3 Guessing it<br/>by trying"]
  B --> B1["2.1 Knowing whose<br/>name it is under"]
  B --> B2["2.2 Getting it handed<br/>over with no code"]
```

| Node | Type | State and record |
|---|---|---|
| **Root** | OR | **Possible**, through branch 1. It takes being on the premises |
| **1** Picking it up with its code | AND | Possible: both children are |
| 1.1 Having the code | OR | Possible, through 1.1.1 |
| 1.1.1 Reading it on the sheet | leaf | Possible (R9, R10) |
| 1.1.2 Reading it in the email of who awaits it | leaf | Not on record |
| 1.1.3 Guessing it by trying | leaf | Cut while Pickups is in use (R7): after three wrong codes there is a thirty-minute wait. The code of any pending package works, so the more there are, the easier it is to hit one. On days when the sheet is used, no limit is on record |
| 1.2 Saying the code is enough | leaf | Possible (R5) |
| **2** Picking it up with no code | AND | Not on record |
| 2.1 Knowing whose name it is under | leaf | Possible (R4) |
| 2.2 Getting it handed over with no code | leaf | Not on record (R11) |
| **3** Getting into the package room | leaf | Cut (R12), for someone from outside |

**What the root leaves out.** It says “someone from outside”. The employees have the key because of their task. A package going missing from the inside is another tree. If you added it as a branch and changed the root, that is valid.

### The controls

There are six, so that you can compare. Three or four are enough for you.

| | Control | What it changes | Moment | Attempt that fails, or warning that arrives | Keeps working |
|---|---|---|---|---|---|
| M1 | The sheet goes in a locked drawer, on the employees' side, and is torn up at closing time | 1.1.1, row 5 | Prevent | For two weeks, the owner looks several times a day from the customers' side: the sheet cannot be seen. At closing time, none is left whole | With Pickups stopped on purpose and a test package, the handover is done using the sheet |
| M2 | No code, no handover. Whoever lost it looks for it in their email | 2.2 | Prevent | Someone the owner knows asks for a test package without the code: they do not get it | With the code, they do |
| M3 | Lookup says whether the package arrived, without the name | 2.1, row 4 | Prevent | Look up the test package: no name appears | It says whether it arrived |
| M4 | When “picked up” is marked, an email goes to whoever was waiting for it | Row 2 | Detect | When the test package is handed over, the email arrives | The handover is still marked |
| M5 | Change the “deliveries” password today and every time a driver leaves | Row 1 | Prevent | The previous password does not open Loading | With the new one, a package is entered |
| M6 | Another copy of the list outside the premises, once a week | Row 8 | Respond | With the shop's disk disconnected, a test package is recovered from the outside copy | The nightly backup still runs |

In M6, the first test is not an attempt that fails: it shows that the response works without what would be lost. That is valid too for a control that responds.

**M4 changes the diagram.** It adds a flow, P3 → E2, which crosses L1 and L2. Pickups also has to receive the email address. Ask the questions again there.

**What falls together.** Also asking for the name, besides the code, looks like a second defense. But the sheet shows both: whoever reads it has everything. M1 and M2 share no cause. M4 and 1.1.2 do: if someone reads another person's email, they can see the warning too.

**What goes first.** “I choose M1 before M3. The sheet is the only path that is fully on record: anyone shopping can see it, it has all the day's codes and nothing covers it. It can be fixed today, with a drawer. M3 touches a branch that still depends on a question. I would change my mind if I were told that the employees hand over without a code: then M2 would go alongside it. What is still unresolved is who can read another person's email, and what the shop does if someone complains.”

**What state the root is in.** With M1 in place and tested, 1.1.1 is cut. 1.1 goes to “Not on record”, because of the email. So do branch 1 and the root. That is not “safe”. With M2 tested, branch 2 is cut. What is still to be found out is who can read the email (1.1.2) and how many codes can be tried on days when the sheet is used (1.1.3).

**What is still empty.** Responding to a package that has already been taken: what is said to whoever complains, what is looked at and who decides. It is a good seventh proposal.

### Other answers

- **1.1.3 as “Not on record”** is valid too, if you said that Monday's test does not cover handovers with the sheet or that many codes are valid at once. The root does not change: it is already possible through 1.1.1.
- **Removing the sheet** cuts 1.1.1 and leaves row 9 with nothing. It is valid if you propose another way of handing over when the program fails.
- **A sheet with no names or codes** does not work for what was done on Tuesday: there has to be something to compare.
- **Starting with M2** can be defended: it costs little and closes a whole branch. You have to say that the path that is fully on record today stays open in the meantime.
- **M3 does not cut 2.1 completely.** The name can be found out another way, for example because the person mentioned it. The leaf goes to “Not on record”.
