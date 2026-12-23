---
original: 9a5cf3f0a83f
---
# Divide by what got done

## Three numbers that look the same

With an agent's spending you can do three divisions:

| Number | What is divided | What it answers |
| --- | --- | --- |
| Cost per call | Spending on the model ÷ calls | Whether the calls are cheap |
| Cost per attempt | Spending ÷ tasks started | How much is spent each time you try |
| **Cost per completed task** | **All the spending ÷ completed tasks** | **How much each useful result costs** |

A design can win on the first and lose on the last. It happens to one that makes cheap calls but needs a lot of them or fails often.

## What goes on top

**The ones that failed.** A task that wasn't completed also cost money. If you leave it out, the design that fails the most looks like the cheapest.

**The time of whoever reviews.** Someone looks at how each task ended up. Those minutes cost money, even if they don't appear on the model's bill. To add them, you have to put a price on the minute.

## What goes at the bottom

Only the **completed** ones: those that left what was asked for done. You decide by looking at the result, for example the database. It isn't enough for the agent to have answered “done”, because a model can write something false with confidence.

## A case to complete

Fictional case. A plant nursery tried an agent with 20 orders. It completed 15. The model spent 90 credits in total. Reviewing all 20 took 30 minutes, and a minute costs 4 credits. Fill in the gaps on paper:

1. Review: 30 × 4 = 120 credits.
2. Total spending: 90 + 120 = ______ credits.
3. Cost per completed task: ______ ÷ ______ = 14 credits.

In step 3, also write down why you don't divide by 20.

## Looking at both numbers together

The article “AI Agents That Matter” shows the problem from the other side: looking only at how many tasks are completed. Retrying many times can raise accuracy, and also spending, with no limit in sight. That's why it asks for both numbers to be shown together. In one of its tests, agents with very similar accuracy had costs that differed by almost a hundred times.

It's a paper from 2024, with models from that time and programming problems. It's useful for the idea, not for knowing what an agent costs today. In that section it counts what the model spends, not the minutes of whoever reviews: we add those ourselves.

Before the check, cover the page and write down what goes on top and what goes at the bottom in the cost per completed task.

> **Source:** that accuracy alone isn't enough to compare agents, and that with similar accuracy the cost can vary by almost two orders of magnitude, is in §2 of [AI Agents That Matter](https://arxiv.org/abs/2407.01502), by Sayash Kapoor and others (2024), in English, with no open licence. It's linked and told in our own words. The cost per completed task with minutes of review, the table and the case are our own.
