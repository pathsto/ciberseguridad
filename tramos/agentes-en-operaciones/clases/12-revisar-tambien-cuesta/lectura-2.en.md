---
original: 73788a69e286
---
# Two limits and a count that balances

To compare with your calculation from reading 1: 4 + 9 ÷ 3 = 7 minutes.

## How far it holds

The numbers of a trial change: one day reviewing takes longer, another day more alerts arrive. So, besides knowing whether they all fit today, it helps to know **how far each number can move before they don’t fit**. There are two limits.

Still the lantern case: a 300-minute shift, 60 alerts, 10 minutes by hand, 3 for reviewing and one in four to redo.

**1. How long reviewing can take.** For the 60 to fit, each one has 300 ÷ 60 = 5 minutes. Redoing takes 2.5 of those five. That leaves 5 − 2.5 = **2.5 minutes** for reviewing. Today it takes 3, and that’s why they don’t fit.

**2. How many alerts can arrive.** At 5.5 minutes each, **54** fit.

| Limit | Calculation | Today | Is it met? |
| --- | --- | --- | --- |
| Minutes of review | shift ÷ arrive − by hand ÷ one in how many | 3, and the maximum is 2.5 | No |
| Alerts per shift | shift ÷ minutes per alert | 60, and the maximum is 54 | No |

Both say the same thing in two ways: if one isn’t met, neither is the other. They’re useful for different things. The first speaks to whoever reviews. The second warns which day it won’t be enough.

The first limit doesn’t say “review in 2.5 minutes”. It says that, if reviewing well takes 3, this shift isn’t enough for 60. If the limit comes out at zero or less, no way of reviewing is enough.

## The average doesn’t work on any day

If 54 fit and 50 arrive on average, there seems to be room to spare. But one day 40 arrive and another day 60. On the 40 day there’s time left over, and that time isn’t kept for the next one. On the 60 day, 6 are left waiting. That’s why the limit is compared with **each day**, above all the busiest ones.

What was left waiting is handled on the days with room to spare. If 54 fit and 50 arrive, you catch up on 4 per day. A queue of 40 takes ten days to empty.

## The count that has to balance

On a busy day something is left out, and it has to be visible. At the end of each shift:

**waiting + came in = handled + closed without looking + left**

- **Handled:** someone reviewed the proposal or solved it by hand.
- **Closed without looking:** they were taken out of the queue and nobody saw them. They’re noted separately. If they’re added to the handled ones, the count balances and lies.
- **Left:** they’re still in the queue, and they’re the ones **waiting** at the start of the next day.

So the count has two parts: the one for each day, and the one between a day and the one before. If it doesn’t balance, there are too many or too few alerts. It doesn’t say which or why: you look for that. And if it balances, it doesn’t prove the handled ones were handled well either.

## One to complete

Fictional case. At an awning factory, the shift has 240 minutes and 60 alerts arrive. By hand they take 8 minutes. With the agent, reviewing takes 2 and one in eight is redone. Yesterday, when 100 arrived, this was the count:

| Waiting | Came in | Handled | Closed without looking | Left |
| --- | --- | --- | --- | --- |
| 5 | 100 | 80 | 0 | 20 |

Complete in your notes: “Each alert takes… minutes. … fit per shift. With 60 per day, reviewing can take up to…. Yesterday’s count gives… on one side and… on the other, so…”.

> **Source:** the cases and the calculations are our own.
