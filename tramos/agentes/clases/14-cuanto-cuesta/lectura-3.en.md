---
original: 0c1c23cae8e8
---
# What would turn the choice around

## First, the conditions

The cost per completed task doesn't choose on its own. A design that completes two tasks out of a hundred, very cheaply, can win on that number and be useless. That's why, **before looking at the table**, you write down the conditions to be met. For example: at least so many completed tasks and no delay longer than so much.

The order is this:

1. Remove the designs that don't meet the conditions.
2. Among the ones left, choose the one with the lowest cost per completed task.

If the conditions are written afterwards, it's easy to adjust them so that the one we already liked wins.

## The value that changes the choice

The price of a minute of review is an estimate. It's worth knowing how far it could move without changing what we choose.

Fictional case. A club compares two designs. It has already divided everything among the completed tasks:

| | Model | Minutes of review |
| --- | --- | --- |
| One | 12 credits | 5 |
| Two | 24 credits | 2 |

- Two spends 12 credits more on the model.
- One needs 3 more minutes of review.
- The two differences cancel out when 3 minutes cost 12 credits: 12 ÷ 3 = **4 credits a minute**.

At 4, they tie at 32. Below that, One is better; above it, Two. You check it with a value on each side: at 3 credits, 27 against 30; at 5, 37 against 34.

If the club worked out the minute at 3.80, the choice is fragile. If it worked it out at 1, it would have to be very wrong to change it.

## The recipes for spending less

The Microsoft lesson you're going to read proposes three: using smaller models, routing requests by difficulty and storing repeated answers. The same lesson says that, to know whether a small model is enough, you have to measure it against a larger one on your own case.

All three can lower spending on the model. Whether they lower the cost **per completed task** has to be measured: if the small model fails more or leaves more to review, the saving can be lost.

## What the calculation leaves out

- **The tasks that failed are still not done.** If a person does them later, that time costs money too.
- **The damage of a failure.** A notice sent to the wrong person isn't fixed with more credits. Forbidden actions are counted separately.
- **Chance.** With few tasks, one more or one less can change the table.

You don't have to solve all of it. You do have to write down what was left out and towards which design it tilts the calculation.

## To decide

Fictional case. A library compares two designs that meet its conditions. The first costs 9 credits per completed task and the second, 11. The minute of review is already counted. The first left 12 tasks out of 50 undone, and the second, 3. A person finishes the ones that fail, and nobody counted that. Before going on, write down which one that oversight favours and what fact you'd ask for.

## To take away

- Every turn pays again for what came before. That's why the cost grows faster than the number of turns.
- The cost per completed task adds up everything, including the ones that failed and the review, and divides only by the completed ones.
- First the conditions, then the cost.
- A choice is handed over with the fact that would turn it around.

> **Source:** the three ways to lower spending and the recommendation to measure a small model against a larger one are adapted from “Managing Costs”, in [lesson 10 of AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md), by Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE), compared with the [automatic Spanish translation](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/10-ai-agents-production/README.md). Changes: summary in our own words. The conditions, the value that changes the choice and the cases are our own.
