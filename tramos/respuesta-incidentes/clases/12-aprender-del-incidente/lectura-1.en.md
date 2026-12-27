---
original: 5826e83e843b
---
# Five times and four waits (8 min)

The incident is over and the timeline is done. A **post-incident review** uses it to choose what to change. Before proposing anything, it helps to see where the time went.

You look for five moments in the timeline. You have to say what each one is in **this** case, because the figures change depending on how they are defined:

| Moment | What it is |
| --- | --- |
| **Start** | The first time an outsider was able to do something |
| **Detection** | The first time someone in the organization knew something was wrong |
| **Declaration** | When someone said “this is an incident” and someone led it |
| **Containment** | When the damage could no longer grow |
| **Return** | When work started again |

Between the five there are four waits.

## A worked case

**Fictional case.** A cheese maker sells online. Someone changed the bank account that buyers see. Times are in UTC.

| Moment | Time | What happened |
| --- | --- | --- |
| Start | 3 May, 8:00 | The page shows another account |
| Detection | 5 May, 18:30 | A buyer asks why it changed |
| Declaration | 5 May, 19:00 | Berta declares it and leads it |
| Containment | 5 May, 19:10 | Berta turns payments off |
| Return | 6 May, 9:10 | Payments are back, with the right account |

You subtract in parts. From the 3rd at 8:00 to the 5th at 8:00 there are 2 days. From 8:00 to 18:30, 10 and a half hours.

| Wait | How long | What was going on meanwhile |
| --- | --- | --- |
| From start to detection | 2 d 10 h 30 min | Every sale went to the other account |
| From detection to declaration | 30 min | The same |
| From declaration to containment | 10 min | The same |
| From containment to return | 14 h | Nobody could pay, and no more money was lost |

## What a wait tells you, and what it doesn't

**The longest isn't always the one that cost most.** At the cheese maker it was: almost all the money left in those two and a half days. The 14-hour wait is much longer than the 10-minute one and it is another kind of cost. That is why the table has the third column.

**A wait tells you where to look, not whose fault it is.** “Thirty minutes until it was declared” explains nothing yet. A phone number, a person or a criterion may have been missing. You look for that in the rows.

**If you don't know when it started, you say so.** Often the log doesn't go back that far. The first trace left isn't the start: it is the oldest thing that was kept. Then the first wait is written “**at least** this long”.

Before the check, cover the table and say the five moments in order.

> **Source:** that the review asks whether something could have prevented or detected it earlier, and which information was missing or lost, from “Post incident review and close down” in [Plan: Your cyber incident response processes](https://www.ncsc.gov.uk/collection/incident-management/cyber-incident-response-processes), by the UK's National Cyber Security Centre, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrase. The five moments as defined here, the four waits and the cheese maker are our own.
