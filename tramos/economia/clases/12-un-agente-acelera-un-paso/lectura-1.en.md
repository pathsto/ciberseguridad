---
original: 276434b93079
---
# The step in charge (8 min)

A piece of work passes through several hands. One of them gets a tool and now does in a day what used to take a week. Does a lot more work come out? To know, looking at that step isn’t enough: you have to follow the work to the end.

## A worked case

**Fictional case.** A club prints membership cards. 50 requests come in per day and each one passes through four people, in this order:

| Step | How many it can do per day |
| --- | --- |
| Take the photo | 70 |
| Design | 30 |
| Print | 45 |
| Hand over | 100 |

The **capacity** of a step is the most it can finish in a day. What a step finishes reaches the next one that same day. On the first day there’s no backlog.

It’s solved step by step. What comes out of each one is **the smaller of what it has to do and its capacity**:

1. **Photo:** it gets 50 and can do 70. 50 come out.
2. **Design:** it gets 50 and can do 30. 30 come out and 20 are left waiting.
3. **Print:** it gets 30 and can do 45. 30 come out. It has time to spare.
4. **Hand over:** 30 come out.

The club finishes 30 cards per day. We call what’s waiting in front of a step a **queue**. The slowest step, the one that holds back the whole process, is called a **bottleneck**.

## Speeding up the step that was holding things back

An agent starts designing 200 per day. Agent here means an AI program that does that step on its own. We go through the process again: 50 come out of photos, 50 out of design and 45 out of printing. 45 are handed over.

Design can now do almost seven times what it did before. Finished cards went from 30 to 45: 50% more. The queue moved: it’s no longer at design but at printing, and it grows by 5 per day.

If instead of the agent the club had bought a printer that’s twice as fast, 30 would still come out. The printer gets 30 and could already handle them.

## And if little comes in

Suppose 25 requests come in per day. All four steps can handle 25, so 25 come out, with or without the agent. What sets the limit is how many requests come in. The agent may help with something else, such as each request being dealt with sooner, but not with handing over more.

## The queue, day by day

With the agent, this is how printing looks over the first days:

| Day | Yesterday’s queue | Arrive today | Come out today | Queue left |
| --- | --- | --- | --- | --- |
| 1 | 0 | 50 | 45 | 5 |
| 2 | 5 | 50 | 45 | 10 |
| 3 | 10 | 50 | 45 | 15 |

Every row is checked the same way: **yesterday’s queue plus what arrives today has to equal what comes out today plus the queue left.** On day 3, 10 plus 50 is 60, and 45 plus 15 is 60.

Five per day seems small. But nothing stops it: in 30 days it’s 150 cards, and whoever requests one waits more than three days. A queue that grows every day isn’t fixed by waiting.

> **Source:** the idea that the process with limited capacity reduces the capacity of the whole chain comes from the start of [Bottleneck (production)](https://en.wikipedia.org/wiki/Bottleneck_(production)), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The case, the numbers and the day-by-day calculation are our own.
