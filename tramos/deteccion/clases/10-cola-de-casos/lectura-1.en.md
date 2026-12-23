---
original: b71abf119e09
---
# Which alerts tell the same story (8 min)

A rule raises an alert every time it sees something. If a program deletes records in three batches, three alerts arrive about a single matter. Whoever deals with them separately looks up the same thing three times, and may not notice that they form one story.

A **case** puts together the alerts that tell the same story, so they can be investigated in one go. That’s why you group first and order afterwards.

## What joins them

In this class, an alert goes into a case if it meets three conditions with **the previous one in that case**:

1. **The same identity**, and it’s known which one.
2. **The same machine.**
3. **Little time between the two.** Here, up to 30 minutes, and exactly 30 counts.

If it fails any of them, it opens a new case. This is a rule of this class, not of a standard. Another organization can use another time limit. What matters is that it’s written down, so that two people build the same cases.

## A worked example

**Fictional case.** A bird observatory has eight alerts from one morning. `salon` is an account used by several people:

| | Time | Identity | Machine | Address | What happened |
| --- | --- | --- | --- | --- | --- |
| B1 | 09:00 | dana | fichas | 10.6.1.8 | Deleted 3 records |
| B2 | 09:04 | salon (shared) | fichas | 10.6.1.8 | One wrong password |
| B3 | 09:20 | dana | fichas | 10.6.1.9 | Deleted 5 records |
| B4 | 09:50 | dana | fichas | 10.6.1.9 | Deleted 2 records |
| B5 | 09:52 | dana | camara | 10.6.1.9 | Changed the settings |
| B6 | 10:30 | dana | fichas | 10.6.1.9 | Deleted 8 records |
| B7 | 10:31 | no data | fichas | no data | A sign-in with no name |
| B8 | 10:33 | no data | fichas | no data | A sign-in with no name |

- **B1, B3 and B4 are one case.** From B1 to B3 there are 20 minutes, and from B3 to B4, exactly 30. Between the first and the last there are 50, and that doesn’t matter: you measure from the previous one.
- **B2 is another.** It has another identity, even though it shares the machine and the address.
- **B5 is another.** The machine changes.
- **B6 is another.** 40 minutes went by since B4.
- **B7 and B8 are two cases.** Both are missing the identity, and two missing values aren’t the same value.

That makes six cases. Each alert is in only one. If it were in two, someone would investigate it twice; if it were in none, nobody would see it.

## Why the address isn’t enough

It’s tempting to group by address alone, because it’s almost always there. It fails in two ways:

- **It puts separate matters together.** B1 and B2 came from `10.6.1.8`, the computer at the entrance. An address points to a machine, and more than one person sits there.
- **It splits one matter.** B1 and B3 are both Dana’s account deleting records. The computer changed, and the address with it.

The address is useful as a clue. It doesn’t replace the identity.

## What the rule doesn’t know

The cases of B1, B5 and B6 belong to the same identity and the same morning. The rule separates them, and it may be worth reading them together. It can also join too much: with `salon`, two different people end up in the same case. That’s why the case says the account is shared. It can also separate too much: B7 and B8 may be the same thing. That mistake is preferred because it shows, since both cases have the same machine and almost the same time. If they were joined, it would look as if something were known that nobody knows.

Grouping doesn’t prove that a single person did it all. It only says where to start looking.

Before the check, cover the list and say the three conditions from memory.

> **Source:** gathering related data recorded by different sources comes from DE.AE-03, R2, in NIST’s [SP 800-61r3](https://doi.org/10.6028/NIST.SP.800-61r3), public domain in the United States. Changes: idea summarized. The rule with three conditions, the time limit and the case are our own.
