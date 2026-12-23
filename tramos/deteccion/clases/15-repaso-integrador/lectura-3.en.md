---
original: 4d89776a256d
---
# What you can put your name to (8 min)

The final note is read by someone who didn’t see the logs. Each sentence has to say what it’s made of:

- **A fact** cites its event: “the list was exported, `base.csv:40`”.
- **A deduction** says where it comes from: “the connection followed the export; since they’re so close, it may be the transfer”.
- **A gap** says what’s missing and for which hours: “it’s not known whether there was another connection between 16 and 20”.

Four places where a sentence says more than its data:

**The account isn’t the person.** “`coral` exported the list” is a fact. “Marina exported the list” is a deduction, and an even weaker one if the account failed ten times and logged in from someone else’s desk.

**A permission counts as a whole.** If the person, the action and the time match but the machine doesn’t, it doesn’t cover what happened. A permission that looks very similar is a question for whoever asked for it, not an explanation.

**A connection doesn’t show what travelled.** The network log says from where, to where and how many bytes. That it left right after an export matters, and it doesn’t prove the content.

**Two clocks aren’t always enough to put things in order.** First you correct each time with the known error of its clock: if it runs fast, you subtract. Then you compare. If the events come from **different clocks** and the distance is less than or equal to the sum of the margins, the order is **doubtful**. With the same clock, two different times are ordered correctly even if they’re close, as long as nobody adjusted it in between: they share the error.

## The decision

**Escalating** means taking the case to someone with more authority or more people to handle it. It isn’t decided by how serious it sounds. It’s decided with a criterion written **before** the case, and you say which one was met. NIST’s guide puts it the same way: an incident is declared when the events meet defined criteria.

A case can be escalated with gaps in it. Waiting to know everything is a decision too, and sometimes the worst one.

## To decide without help

**Fictional case.** An aquarium requires a written permission to download the donor list. Its criterion: escalate if someone downloads it without a permission that covers it. Your notes:

```text
10:02:10  puerta-1   account coral logs in, no failures         ingresos:31
10:05:00  servidor   account coral downloads “donantes”         base:18
10:05:06  puerta-1   connection to fotos.example, 9000 bytes    flujos:77
Permission 12: Marina (account coral), download “donantes”, from servidor, 14 to 16 that day.
Clocks: puerta-1 runs 2 seconds slow, margin 1. servidor runs 3 fast, margin 2.
flujos signals on puerta-1: the ones for 11, 12 and 13 are missing.
```

Write the corrected time of the three events, whether the order between the last two is sure, one sentence of each kind (fact, deduction and gap) and whether you escalate. The answer is at the end of the practice solution.

## To take away

- What wasn’t checked at the start shows up as a false sentence at the end.
- For each event on the timeline: which rule should have raised an alert, and did it?
- The failing test is written before the fix, and then they all get run.
- You put your name to a decision with what is known, what is deduced and what is missing.

> **Source:** the criterion defined beforehand comes from DE.AE-08, in NIST’s [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) guide, public domain in the United States. Changes: paraphrase. The rest, and the cases, are our own.
