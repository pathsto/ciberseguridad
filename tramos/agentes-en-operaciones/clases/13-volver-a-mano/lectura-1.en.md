---
original: 74937d1c745c
---
# Which signal to watch, and who sees it

## The agent won’t warn you

An agent can work well for months and start getting things wrong one Tuesday, because something it reads has changed: a field with another name, a date the other way round, a new scale. It gives no error. It keeps answering, in the same tone and with the same confidence.

That’s why it’s no use waiting for the agent to say something is wrong. You need a signal that **doesn’t come from it**.

## The blind sample

The signal we’ll use is this:

1. Each week some alerts are **drawn at random** from all the ones the agent handled.
2. A person resolves them **without seeing what the agent answered**.
3. You count in how many the two answers are **different**.

Both conditions matter. If you pick the ones that look odd, whatever fails while looking normal is left out. And if the person sees the answer first, you no longer know what they’d have decided on their own.

A different answer **doesn’t prove** the agent was wrong: the person may have been. That’s why you go back to the records of each one. What you watch for is the count moving away from the usual.

## A worked case

Fictional case. At a racetrack, an agent sorts some 200 alerts a week. Each week a person resolves 30, drawn at random, without seeing the answers.

| Week | Confidence the agent states | Different out of 30 |
| --- | --- | --- |
| 1 | 0.93 | 1 |
| 2 | 0.94 | 2 |
| 3 | 0.94 | **9** |

- **The confidence didn’t change.** Looking only at that column, week 3 is the same as the others.
- **The different ones went from 1 or 2 to 9.** Those nine have to be opened.
- On opening them, eight were from the same source: the entrance barriers. Since Thursday they’d been sending the time in another format.

The confidence an agent states is one more answer of its own. If it misread the data, it can be very sure of a wrong conclusion.

## What the sample doesn’t see

- **It comes late.** The count comes out at the close of the week. What the agent decided in the meantime is already done.
- **It misses small things.** If the source that changed brings 2 in every 100 alerts, there may be none among 30.
- **It doesn’t give the cause.** It shows that something changed. What it was is looked for afterwards, in the different ones and in the change log.

Before the check, cover the page and say what the two conditions of the sample are and what breaks if each one is missing.

> **Source:** that it’s worth watching what an agent does for signs that the data have changed, in “Monitoring and auditing”, and evaluating continuously to decide when to widen or cut back its autonomy, in “Progressive deployment”, adapted from [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), by the Australian Signals Directorate and other agencies, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The blind sample, the case and the numbers are our own.
