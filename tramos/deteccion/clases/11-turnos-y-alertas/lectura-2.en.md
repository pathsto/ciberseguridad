---
original: 9d7a7c28a6be
---
# Five destinations for a rule (9 min)

To lower the load you decide **by rule**, not by alert: the rule is what will go off again tomorrow. Each one has five possible destinations.

| Decision | When | What it costs |
| --- | --- | --- |
| **Interrupt** | There is something to do right now, and waiting makes it worse | Attention, at any hour |
| **Look at it in working hours** | There is something to do, and it can wait until someone is working | Delay, which a weekend stretches |
| **Group** | One cause goes off several times in the shift | The following ones stay quiet: if the problem gets worse, you won’t find out that way |
| **Fix** | The rule measures badly: an old threshold, something allowed it doesn’t know about | Whatever falls on the silent side |
| **Retire** | There is nothing to do, or another rule already sees it | Everything only that rule could see |

These are this class’s. Elsewhere they get combined: fixing a rule and also grouping what is left.

## A solved case

**Fictional case.** These are two of the radio station’s rules, with everything they raised in the month:

| Rule | Alerts | Cases | Closed without doing anything | What they were |
| --- | --- | --- | --- | --- |
| Transmitter not responding | 24 | 3 | 21 | Three power cuts. It goes off every 10 minutes until it’s back |
| Slow nightly backup | 26 | 2 | 25 | It takes 40 minutes and the threshold is 30. One night it took 170, because the disk was failing |

**Transmitter not responding.** Someone has to get up: without a transmitter there is no radio. The first alert of each cut is useful and the other 21 say the same thing. **Group:** 3 interruptions are left, one per cut.

**Slow backup.** Grouping removes nothing, because it goes off once a night. The problem is the threshold, which was set when there were fewer recordings. **Fix**, raising it to 90 minutes: the usual 40 stay quiet and the 170 goes off. Why not retire it? Because it was closed 25 times without doing anything, and the other time it was a broken disk.

## “Without doing anything” doesn’t mean “it was no use”

An alert can be closed without doing anything for very different reasons:

- there was nothing to do;
- there was, and someone did it earlier;
- there was, and whoever was on shift didn’t get to look at it.

The spreadsheet stores the same thing for all three. That’s why, before silencing a rule, you look for **what each case turned out to be**, not only how it was closed.

A rule never going off isn’t enough either. The guidance from the UK’s National Cyber Security Centre (NCSC) says so explicitly: a detection not having fired doesn’t make it invalid. It may be waiting for something rare and serious.

## Every decision is signed and expires

The same guidance recommends regularly reviewing the rules that go off most, and being open to removing some, cautiously. It also asks for exceptions to be tightly bounded in scope and time, because one that nobody reviews stays forever.

That’s where the three pieces of data in each decision come from:

1. **Reason.** What was seen and what stops being seen. “It was annoying” won’t do: it tells nobody when it would stop being true.
2. **Person responsible.** Someone with a name, who makes the change and reviews it.
3. **Review date.** A specific day.

Another chapter of Google’s book has a good use for that date. If the cause has been found and can be fixed in a reasonable time, it suggests silencing the alert **until the day it should be fixed**. Whoever is on shift gets some rest, and whoever is fixing it has a deadline.

## To complete

Three more of the station’s rules. The first one is solved. Complete the others on paper:

| Rule and what happened in the month | Decision | Reason |
| --- | --- | --- |
| “Certificate about to expire”: it went off 20 nights in a row for the same certificate, and there are 15 days left | Look at it in working hours | It has to be renewed, and at 3 in the morning nothing changes |
| “A closed account signed in”: it never went off, and no other rule watches for that | … | … |
| “One wrong password”: 60 alerts in the month, all from people in a hurry. Another rule alerts if someone fails ten times in a row | … | … |

You’ll be able to compare at the start of the next reading.

> **Source:** reviewing the rules that go off most, removing cautiously, bounding exceptions and that a detection that hasn’t fired isn’t invalid for that reason, adapted from [Detection practices](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices), by the National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary.
>
> **Look only:** grouping alerts with the same cause, in [Being On-Call](https://sre.google/sre-book/being-on-call/); silencing an alert until the date of the fix, in [Dealing with Interrupts](https://sre.google/sre-book/dealing-with-interrupts/), “Actually analyze tickets”. In English, paraphrased. The table with the five decisions and the radio station are our own.
