---
original: 61728604e900
---
# Odd, compared with what? (8 min)

In the cloud you pay for what you use. Every machine that is on, every stored file and every request to a model leaves a cost line. The provider builds that list to charge you. It is also useful for something else: if something nobody expected shows up, **something changed**.

The FinOps Foundation, which brings together people who manage cloud spending, uses the word **anomaly** for a cost that differs from the usual or the expected. Almost always, a higher one. The definition says nothing about attacks. An odd cost can be a mistake, new work nobody mentioned, or someone using what isn't theirs.

In this class, an odd cost is **a question**. The answer comes from somewhere else.

## The usual, in one number

To say “it went beyond” you need to say beyond what. Here we use the **median** of the previous seven days: you sort the seven costs from lowest to highest and take the middle one, the fourth.

**Fictional case.** A kite factory has some machines in the cloud. The prices in the whole class are invented and are in **credits**. This is what they cost over seven days:

> 12, 11, 12, 35, 12, 13, 11

Today they cost 19. Is that odd?

1. **Sort:** 11, 11, 12, **12**, 12, 13, 35.
2. **Take the fourth:** the median is 12.
3. **Choose a margin.** No two days are alike. Here we alert if it is above the median **by more than 6 credits**.
4. **Compare:** 12 + 6 = 18. Today it was 19. **It alerts.**

And with the average? The seven add up to 106, and divided by 7 that gives a little over 15. With the same margin, the ceiling would be 21 and today's 19 would go by in silence. The day of 35 pushed the average up. It didn't move the median: a single odd day doesn't change which one ends up in the middle.

## The margin is a decision

- **Very small:** it alerts every day, and within a month nobody reads it.
- **Very large:** it alerts late or never.

Six credits works for the numbers in this class, where a quiet service moves by two or three. It isn't a general rule. To choose yours, look at how much a cost moves in weeks when nothing happened.

## The alert gets used to it

Now the most misleading part. The factory turns on one more machine, and from Monday it costs 24 a day instead of 12. Nobody turns it off.

| Day | Cost | The previous seven have | Median | Does it alert? |
| --- | --- | --- | --- | --- |
| Monday | 24 | 7 days of 12 | 12 | Yes |
| Tuesday | 24 | 6 of 12 and 1 of 24 | 12 | Yes |
| Wednesday | 24 | 5 of 12 and 2 of 24 | 12 | Yes |
| Thursday | 24 | 4 of 12 and 3 of 24 | 12 | Yes |
| Friday | 24 | 3 of 12 and 4 of 24 | **24** | **No** |

On Friday the alert goes quiet. Nothing was fixed: the machine is still on. The high days are now the majority in the reference week, and **the odd became the usual**. That is why an alert isn't closed when it stops sounding. It is closed when someone knows what it was.

Before the check, cover the table and explain out loud why it goes quiet exactly on the fifth day.

> **Sources:** what an anomaly is, and that current usage is compared with past usage, adapted from “Definition” in [Anomaly Management](https://www.finops.org/framework/capabilities/anomaly-management/), by the FinOps Foundation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and our own examples. The seven-day median, the fixed margin and the numbers are a simple rule, chosen for this class. The factory is invented.
