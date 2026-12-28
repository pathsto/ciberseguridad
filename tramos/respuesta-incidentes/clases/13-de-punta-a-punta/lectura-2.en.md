---
original: f3672590d15f
---
# What was known at that time (8 min)

In an incident you decide with half of the information. Then the other half arrives, and it is easy to say “it was obvious”. It wasn't. That is why each decision has to be written down with **what was known at that time**.

## Three lines that support a decision

- **What was known**, and where it came from.
- **What wasn't known** yet.
- **Why this and not something else:** what it stops, what it costs and whether it can be undone.

**Fictional case.** At a barber's shop, at 8:15 UTC, Celeste sees in the record that Julio's account changed appointments at 3:00 from an outside address. At 8:20 Celeste decides and notes:

```text
2,2027-03-09T08:20:00Z,2027-03-09T08:21:00Z,celeste,decision,Suspend the account julio,"It was used in the early hours from outside. It isn't known whether it was Julio. It can be undone in a minute",panel record,
```

At 10:00, Julio says that their phone was stolen on Sunday. Someone else used the account. Was it wrong to suspend it? No: with what there was at 8:20, it was a cheap, reversible measure against something still going on. And Celeste didn't write that it had been Julio.

## Result and decision are two things

| The decision… | …turned out well | …turned out badly |
| --- | --- | --- |
| **rested on something** | What you aim for | It happens. It is corrected, and you note what changed it |
| **rested on nothing** | Luck. It doesn't repeat itself | What has to be avoided |

The misleading box is the one for luck. Someone says “it was through the old key” without looking at anything, and is right. Next time they will say it just as confidently, and they may be wrong.

## Correcting is part of the job

With the first message you declare anyway: waiting to know everything means letting it go on. What changes with each new piece of information is the level, the hypothesis or the next step. That goes in **a new entry**, with the number of the one it corrects. The old one isn't touched: it explains what was done while it held.

A hypothesis is withdrawn too. If in the morning you wrote “it may be the update” and in the afternoon you saw that it doesn't touch that data, note it. Otherwise, someone will look there again.

## The test of the log: carrying on another day

A good log is useful to someone who wasn't there. There is a cheap way to test it: stop, and when you come back **read only that**. You have to be able to answer:

1. What is known, and where can it be checked?
2. What has been stopped, and what is still working?
3. Which file is being looked at, and what is its hash?
4. Which questions were left open?
5. What has a deadline?

If to answer you have to open something else, or remember, an entry is missing. In the practice you will test it with your own.

## To complete

**Fictional case.** The barber's shop, the same day. Complete on your sheet what is missing from the last row, and compare with the end of the practice solution.

| Time | What was decided | What was known | What wasn't known |
| --- | --- | --- | --- |
| 8:20 | Suspend `julio` | It was used at 3:00 from outside | Who used it |
| 9:00 | Not to restore yet | Four appointments changed | Whether there were changes on other days |
| 10:05 | Close the sessions of Julio's phone | … | … |

> **Source:** that the facts and actions of the response are recorded, and that the integrity of that record has to be looked after, from RS.AN-06; that the status of an incident is tracked and validated to recognize when the strategy needs to change, from RS.MA-04, in NIST's [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), public domain in the United States. Changes: paraphrase. The grid, the five questions and the barber's shop are our own.
