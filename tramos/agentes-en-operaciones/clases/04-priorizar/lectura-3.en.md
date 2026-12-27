---
original: 955a3d5dbe70
---
# Reviewing what was lowered by drawing lots

To compare with your notes from reading 2: the first claim is checked and is about T-7. The second is rejected, because data is missing from 10:30 to 11:00. One is enough for T-7 to stay in the queue, with the reason “it isn’t known: data from boletería is missing”.

## Why a sample

If five were lowered in the shift, you look at all five. In a month there may be 300, and looking at them all takes away the time the agent had saved. You can look at a part, chosen **by drawing lots**: that way, each lowered alert has the same chance of coming up. The first 30, or the ones the agent chooses, are no good, because the mistake may be precisely in the others.

The sample is for finding out that the agent lowers wrongly. It isn’t for finding all the ones it lowered wrongly.

## The calculation, on a small scale

There are 5 lowered alerts and 1 is wrong. You draw 2, without repeating. What’s the probability of **not** seeing the wrong one?

- On the first draw, 4 of the 5 are right: 4/5.
- If a right one came up, 4 are left and 3 are right: 3/4.
- Both things: 4/5 × 3/4 = 12/20 = **60%**.

More than half the time you’d look at two, both would be right, and there’d be a wrong one.

## The same calculation, on a large scale

Now 300 lowered alerts, 6 of them wrong. The first fraction is 294/300, the second 293/299, and so on until the sample is complete:

| Sample | No wrong one shows up | At least one shows up | At 5 minutes each |
| --- | --- | --- | --- |
| 30 | 53% | 47% | 2 h 30 min |
| 60 | 26% | 74% | 5 h |
| 100 | 9% | 91% | 8 h 20 min |
| 150 | 1.5% | 98.5% | 12 h 30 min |

With 30, zero wrong ones in the sample is what happens most often, and there are six. That’s why “we reviewed 30 and they were fine” says little.

The 6 is an assumption: nobody knows how many there are. It’s chosen beforehand, by asking **“how many wrongly lowered ones do I want to notice?”**. If it were only one in 300, with 100 you wouldn’t see it 67% of the time. The calculation also assumes that whoever reviews recognizes a wrong one when they see it.

## What you accept

Choosing the size means choosing two numbers, and writing them down: how many hours are spent and what risk of not finding out is accepted. “100 a month: 8 hours and 20 minutes, and if 6 were wrong, 9 times out of 100 I don’t find out” is a plan. “We review some” isn’t.

The plan also says what to do with the result:

- **None showed up:** you write down the size and what it doesn’t rule out. You don’t write “there are none”.
- **One showed up:** you deal with that one, you look at the ones lowered for the same reason and the agent stops lowering for that reason until you know what happened. In a sample of 100, you see two out of six wrong ones on average: most likely some are still missing.
- **What doesn’t wait for the draw:** a serious alert lowered by mistake can’t wait until the end of the month. You can look every day at what was lowered on the most important machines and draw lots among the rest.

## To decide without help

Fictional case. At the cable car company 80 alerts were lowered in a month. They want to find out if 2 were wrongly lowered. With 40, none shows up 25% of the time; with 55, 9%. Write down:

- **a)** What size do you choose if they accept not finding out 1 time in 10?
- **b)** They draw 55 and all 55 are fine. What do they write?
- **c)** Someone suggests that the agent choose the 55 “most doubtful” ones. What’s lost?

## To take away

- The permission comes from who finds out about the mistake, not from how often the agent is right.
- Raising needs an event that exists and has a limit. Lowering needs everything to be checked. Closing is for a person.
- An alert can be wrongly lowered with true facts too. That’s why it stays on a list.
- At the end there are the same alerts, once each, and each request has its reason.
- Zero wrong ones in a sample doesn’t mean zero wrong ones.

> **Source:** reviewing from time to time the quality of what was dismissed, from “Triage quality” in [Building a Security Operations Centre](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/incidents), by the UK’s National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary; the page doesn’t say how many to review. The draw, the calculations and the case are our own.
