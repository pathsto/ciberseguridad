---
original: 0cbe7c8f69a0
---
# An average that never happens to anyone (8 min)

“We lose 12,000 per year to incidents.” It sounds exact. Whoever reads it imagines that about 12,000 goes every year, a little more or a little less. It may never have happened.

## A worked case

**Fictional case.** At a community radio station, in each half-year there’s a 20% probability that an incident takes it off the air. There’s at most one per half-year, and having one doesn’t change the probability of the next. When it happens, it costs 10,000 or 50,000, with the same probability.

The average comes from a short calculation: 2 half-years times 0.20 times 30,000, which is the average cost. It gives **12,000 per year**.

Now let’s share out a thousand years like that one, according to the probabilities:

| What happened in the year | Loss | Years out of a thousand |
| --- | --- | --- |
| No incident | 0 | 640 |
| One cheap | 10,000 | 160 |
| Two cheap | 20,000 | 10 |
| One expensive | 50,000 | 160 |
| One of each | 60,000 | 20 |
| Two expensive | 100,000 | 10 |

The 640 comes from 0.80 times 0.80: no incident in either half-year. The losses of the thousand years add up to 12 million, 12,000 per year. The average is worked out correctly, and **no row loses 12,000**.

A table like this one, with each possible loss and how often it happens, is called a **distribution**. The average is just one figure from it.

## Four numbers to read it

1. **Average:** 12,000. It’s what’s lost per year if you spread it over many years.
2. **Median:** 0. It’s the loss of the year in the middle, with the thousand sorted from smallest to largest. The first 640 lose nothing.
3. **95th percentile:** 50,000. It’s the loss of the year in place 950. At most, 50 of the thousand lost more.
4. **Probability of going over an amount:** 19 out of every 100 years lose more than 30,000. It comes from adding 160, 20 and 10.

All four are true at once. Each one answers a different question.

## Which one to look at

- To work out how much goes over many years, or across many similar sites, the **average** works.
- To describe what an ordinary year is like, the **median**.
- To know whether the organisation can take a bad year, the **probability of going over** what it can pay.

The 95th percentile gives an idea of a bad year. It isn’t the worst: at the radio station, 30 years out of every thousand lose 60,000 or 100,000.

If the station has 30,000 for emergencies, “12,000 per year” makes it look like more than enough. In 19 out of every 100 years it isn’t enough.

> **Source:** the case, the numbers and the explanations are our own.
