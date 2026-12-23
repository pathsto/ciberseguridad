---
original: 3933dfef7d84
---
**Help allowed:** None. Use the third reading and the rule about records from classes 10 to 12.

# The El Banco Largo model

## Two reviews of someone else's project (45 min)

**Fictional case.** El Banco Largo is a neighborhood tool library: it lends drills, ladders and sanders. Nahir wrote its threat model and asks you to review it before publishing it.

**Everything is made up, including the project.** It has **seven flaws planted on purpose**: four in what Review 1 looks at and three in what Review 2 looks at. You will do both. Nothing is tested on any system.

### What is on record

| Code | Record |
|---|---|
| B1 | People request a tool through the page, with their name and phone number. They have no account. |
| B2 | The page's program saves the request in the loan list. |
| B3 | The volunteers and the coordinator log in to Front Desk, another program, each with their own username and password; nothing else is asked of them. They see the full list and mark handovers and returns. The coordinator also changes dates. |
| B4 | The page shows which tools are on loan and until when. It does not show who has them. |
| B5 | The day before the return, Front Desk sends the phone number and the name of the tool to a messaging company, which notifies the person. |
| B6 | On Monday it was tested with a volunteer account: the program did not allow the return date to be changed. |
| B7 | Every night, a program copies the list to a disk that stays on the premises. Nobody has recovered a loan from it. |
| B8 | There is no record of whether a volunteer's account is closed when they leave. |

### Nahir's project

**1. Diagram.** Pieces: E1 Public; E2 Volunteers and coordinator; P1 Page; P2 Front Desk; P3 Nightly backup; D1 Loans; D2 Disk on the premises.

| Flow | From → to | Data |
|---|---|---|
| F1 | E1 → P1 | Name, phone number, tool |
| F2 | P1 → E1 | Tools on loan and until when |
| F3 | P1 → D1 | The full request |
| F4 | D1 → P1 | Tools on loan and until when |
| F5 | E2 → P2 | Username and password; handovers, returns and dates |
| F6 | P2 → E2 | Full loan list |
| F7 | P2 → D1 | Handovers, returns and dates |
| F8 | D1 → P2 | Full loan list |
| F9 | D1 → P3 | Full loan list |
| F10 | P3 → D2 | Full loan list |

Trust boundaries: between the public and the page (F1, F2) and between the people and Front Desk (F5, F6). *Scope: where the accounts are stored was not looked into.*

**2. Threats.**

| No. | Place | Category | What could happen | Is a control on record? | What is left to ask |
|---|---|---|---|---|---|
| 1 | E2 | Spoofing | Someone uses a volunteer's password and logs in to Front Desk | Not on record | Does anyone lend their password or use it elsewhere? |
| 2 | D1 | Tampering | Someone without permission changes a loan's return date | Not on record | Which accounts can change it? |
| 3 | F2 | Information disclosure | Anyone sees on the page the name and phone number of whoever has a tool | Not on record | Can it be hidden? |
| 4 | D1 | Denial of service | The loan list is lost and nobody knows who has what | Yes: there is a backup every night (B7) | Nothing |
| 5 | E1 | Spoofing | Someone requests a tool with another person's name and phone number | Not on record | Is anything checked at handover? |
| 6 | E2 | Repudiation | A person denies having marked a return and nobody can show who did it | Not on record | Is it noted which account marked it? |
| 7 | P2 | Elevation of privilege | Someone who is no longer a volunteer logs in with their account and sees the list | Not on record (B8) | Who closes the accounts? |

**3. Attack tree.** Root: *get, without permission, the phone numbers of the people who have tools on loan*.

| Node | Type | State and record |
|---|---|---|
| **Root** | OR | Not on record |
| **1** Get into Front Desk | AND | Not on record |
| 1.1 Have the username and password of an open account | leaf | Not on record |
| 1.2 A username and password being enough | leaf | Possible (B3) |
| **2** Read the backup | AND | Cut |
| 2.1 Get to the disk on the premises | leaf | Not on record |
| 2.2 The disk being readable without a password | leaf | Cut: there has never been a problem with the disk |

**4. Proposed controls.**

| | Control | How it is checked |
|---|---|---|
| C1 | Require a physical key, as well as the password, to log in to Front Desk | Try to log in without the key: it must not work |
| C2 | Remind the volunteers not to lend their password | It was already said at the November meeting |
| C3 | Close the account of every volunteer who leaves | Try to log in with that account: it must not work |

C1 would go first, because branch 1 is the only one that is not cut.

**5. Verification report.** I compared each row with the records, with nobody's help. I tested nothing on the system. The tree does not show that every branch is there. To make it clear what the list stores, I copy a real loan: *Elvira Q., 555-0147, angle grinder, until Friday*.

### Your work

**1. First, what cannot wait (3 min).** Look for any data about a person. If there is some, it is your first observation.

**2. Review 1 (18 min).** Diagram and threats. Look for four flaws. Read each record and follow the data through the flows; then, each row against its record.

**3. Review 2 (14 min).** Tree, controls and report. There are three flaws and you already have one. Go through each state and each “how it is checked”.

**4. Write (10 min).** All seven, with their four parts: where, what you saw, why it matters and what you ask for, with its label. Add one thing that is right and its reason. Note what changes in “C1 would go first”.

Proposing a new threat is a good idea and goes separately: it does not count among the seven.

If some are still missing after one pass, count the records you have not used: each B should appear somewhere in the project. If you found more than seven, check which ones have a record or a rule behind them; the rest are suggestions.

Write your observations in the results field before opening the reference.

**To pick up later:** keep the project and your observations. In the next part you will be on the other side.
