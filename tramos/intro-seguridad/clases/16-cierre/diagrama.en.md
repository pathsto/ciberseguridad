---
original: 6551de20bdce
---
**Help allowed:** Documentation. You can use your earlier work and the readings from classes 10 to 15. If you work with the prepared system, do not open the reference until you finish.

# Your project: the system and its diagram

## Choose a route and draw (40 min)

The stage project is the threat model of an everyday system: diagram, threats with STRIDE, attack tree and controls, with its verification report. You close it in four parts. This is the first.

**1. Choose (5 min).** Both routes ask for the same thing.

| | **Route A: your system** | **Route B: the prepared system** |
|---|---|---|
| Who it is for | You already have a draft, or a system you know well | You do not have an advanced project |
| Where the records come from | From what you know, what someone who uses it told you and what you tested with permission | From the table on this page |
| What you take care of | That it can be shown: fictional, disposable or transformed (second reading) | Nothing: it is fictional |

A system of the right size has between six and ten pieces. If yours is bigger, choose one part and say what you leave out. **Do not test anything on someone else's system**, nor on your own if it may affect other people. For the model, asking and looking at what you already use is enough.

**The prepared system is for practice and does not count as an approved project,** because its reference is published. If you do not have a system of your own, choose another one later for the project: a fictional one you make up, or a disposable one you set up for practice.

If you have already finished the first three parts of your project, check them with the tables in the references and go on to the report.

If you change routes halfway, you lose nothing: the four parts use the same steps.

**2. Gather the records (10 min).**

- **Route A.** Write between eight and fifteen, numbered. Each one states a single fact and where it came from: I saw it, I was told or it was tested. The missing ones are written as “There is no record of…”.
- **Route B.** Read these twice. The second time, underline who sends what to whom.

**Fictional case: Cordel Azul.** It is a neighborhood stationery shop. It receives packages from a delivery company and hands them over to the neighbors.

| Code | Record |
|---|---|
| R1 | The delivery company enters each package in the Loading program: number, and the name and email of whoever is waiting for it. It logs in with the “deliveries” account, which all its drivers share. |
| R2 | Loading saves the package in the list and adds a six-digit pickup code. It emails the number and the code to whoever is waiting for it. |
| R3 | There is no record of whether the “deliveries” password is changed when a driver leaves the company. |
| R4 | On the Lookup page, with no account, anyone types a package number and sees whether it has arrived and whose name it is under. The numbers are consecutive. |
| R5 | To pick up, the neighbor says the code. The employee types it into the Pickups program, which shows her the number and the name. She hands over the package and marks it “picked up”. Nothing else is asked for. |
| R6 | Pickups opens with the “pickups” account, which the two employees share. For each handover, the day and time are kept. |
| R7 | On Monday it was tested: after three wrong codes in a row, Pickups accepts none for thirty minutes. |
| R8 | On Thursday it was tested: with the “deliveries” account, Pickups does not open. |
| R9 | Every morning, Pickups prints a sheet with the name, number and code of all the pending packages, in case it fails. On Tuesday it failed and six packages were handed over using the sheet. |
| R10 | The sheet stays on the counter all day, in view of anyone shopping. There is no record of what is done with it at closing time. |
| R11 | There is no record of what the employees do if someone says they lost the code. |
| R12 | The packages are in a locked room, and the employees have the key. Over the last two weeks someone looked several times a day: it was closed whenever no employee was fetching a package. |
| R13 | Every night, a program copies the list to a disk in the shop. On Saturday the whole list was recovered from that disk, on another computer. |
| R14 | The shop manages the four programs, the list and the disk, on a computer on the premises. There is no record of where the accounts are stored. |
| R15 | What travels over the internet to Lookup and Loading uses TLS, according to the technician who maintains them. Nobody tested it. |

The owner says: “I'm worried that someone from outside will take a package that isn't theirs”.

**3. Draw (20 min).** First, note how many pieces and how many flows you expect. Then make, by hand:

- the pieces with their code: E, P and D;
- one arrow for each origin → destination pair, with the data it carries;
- the trust boundaries: where who controls and who can use change;
- the open questions, beside it.

Turn it into a table: flow, from → to, data, record and which boundary it crosses.

**4. Check (5 min).** Choose the data that worries you most and follow it to every place where it ends up. Then go through the records: each one has to be in the drawing or beside it.

Write the records, the table, the boundaries and the questions in the result field. On route A, use the version that can be shown, for the records too. Only then open the reference.

**To pick up later:** keep the corrected table. The next part goes through it piece by piece.
