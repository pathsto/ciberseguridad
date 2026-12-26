---
original: 5e396765a363
---
# A reference solution

Your sentences may be different. The numbers in parts 3, 6 and 8 have to match. The ones that come from draws don’t: next to them is the range they can fall in.

## 1. The sources

1. A central estimate and a range around it.
2. Rare results with extreme costs. It says that intervals and the P90 often don’t reflect them well.
3. From multiplying the service’s income, a million, by how much availability goes up, 0.09%. If it cost 1,200, I wouldn’t do it: it costs 300 more than it gives.
4. The average loss per year that the measure avoids. It’s the most it’s worth paying for it, looking only at the average.

## 2. and 3. The average, by hand

12 times 3% is 0.36 incidents a year. Times 20,000, **7,200** pesos.

| | Cost | Loss left | Loss avoided | Total |
| --- | --- | --- | --- | --- |
| Nothing | 0 | 7,200 | 0 | 7,200 |
| Frequency | 3,000 | 0.18 × 20,000 = 3,600 | 3,600 | 6,600 |
| Each loss | 2,500 | 0.36 × 10,000 = 3,600 | 3,600 | **6,100** |
| Both | 5,500 | 0.18 × 10,000 = 1,800 | 5,400 | 7,300 |

The order is each loss, frequency, nothing, both. Both together coming last is often a surprise.

**3.** Separately they avoid 3,600 and 3,600, which add up to 7,200: the whole risk. Together they avoid 5,400. One possible sentence: “The second can only shrink the incidents that the first one let through”.

**4.** It avoids 1,800 and costs 3,000. Going by the average, it isn’t worth it. The other way round, the same happens: with the first in place, the second avoids 1,800 and costs 2,500.

**5.** By **41.7%**: 3,000 divided by 7,200. Check: it avoids 3,000, 4,200 is left, and 4,200 plus 3,000 is 7,200. With 41% it falls short. The fact sheet promises 50%, so there’s little margin.

## 4. The draws

**1.** 0.97 to the power of 12 is 0.694: 69.4%.

**2.** This is run 5 of the program, and the range that 99 out of every 100 runs fell in when it was repeated 1,500 times with other seeds:

| | Without losses | Over 30,000 | Over 60,000 |
| --- | --- | --- | --- |
| Nothing | 71.3% (65 to 74) | 6.2% (5.2 to 9.3) | 3.2% (2.2 to 5.2) |
| Frequency | 84.0% (80 to 87) | 3.4% (2.1 to 5.2) | 2.0% (0.9 to 3.0) |
| Each loss | 71.3% (65 to 74) | 3.2% (2.2 to 5.2) | 0.1% (0 to 0.6) |
| Both | 84.0% (80 to 87) | 2.0% (0.9 to 3.0) | 0.0% (0 to 0.3) |

If one of yours is just outside, it may be luck. If several are, go over the formulas.

**3.** The each-loss one. It doesn’t avoid incidents: it shrinks them. In the sheet, half of zero is zero and half of something isn’t zero.

**4. and 5.** With the program’s output, in “over 30,000”:

| | Lowest | Highest | Moves on its own |
| --- | --- | --- | --- |
| Nothing | 6.0 | 7.6 | 1.6 |
| Frequency | 2.7 | 3.7 | 1.0 |
| Each loss | 3.1 | 3.5 | 0.4 |
| Both | 1.3 | 2.0 | 0.7 |

- Nothing and frequency: they differ by 2.8, more than 1.6. They’re ranked.
- **Frequency and each loss: they differ by 0.2, less than 1.0. They aren’t ranked.**
- Each loss and both: they differ by 1.2, more than 0.7. They’re ranked.

With your draws the result for a pair may change. What counts is that you applied the rule. The pair of frequency and each loss almost always stays unranked: the exact calculation gives 3.59% and 3.62%.

**6.** Each loss gives between 0.1 and 0.4; both, between 0.0 and 0.1. They differ by 0.1 and the first moves by 0.3: the draw isn’t enough to say by how much one is ahead. There’s something you can say without draws: with both in place, each year’s loss is equal to or lower than with the second on its own, so both together never leave more bad years.

**7.** No. In run 5, nothing gives 6,442 and frequency, 3,615 plus 3,000, 6,615: they’re the other way round from the calculation. In those 1,500 repetitions, the order of the four options matched the one from part 3 in fewer than half. Use the one from the calculation, because it doesn’t depend on luck. If it always matched in your five runs, that can happen too.

**Something to look at.** “Over 30,000” with each loss halved always gives the same as “over 60,000” when doing nothing. It’s no coincidence: half of a loss goes over 30,000 exactly when the full loss goes over 60,000.

## 5. What it leaves out

1. A situation that falls outside the policy. If the loss comes from there, the insurance doesn’t pay.
2. For example, money handed over because of a deception, failures of essential services, attacks linked to states or income lost during the waiting period.
3. It can help to communicate what’s being done. It doesn’t cover what the company loses in value.

## 6. The insurance

**2.**

| Amount | The cooperative pays | The insurance pays |
| --- | --- | --- |
| 2,000, 3,000, 4,000, 5,000, 6,000, 8,000, 12,000 and 20,000 | all of it | 0 |
| 40,000 | 20,000 | 20,000 |
| 100,000 | 20,000 | 80,000 |
| **Average of the ten** | **10,000** | **10,000** |

**3.** That leaves 0.36 times 10,000, 3,600. With the premium, the total is **8,100**: 900 more than doing nothing. The insurance gives back another 3,600 on average, for a premium of 4,500. The two 3,600s are equal because of the numbers on this fact sheet, not because of a rule.

**1. and 4.** The total doesn’t go down. The share of very bad years does: in run 5, 0.6% over 30,000 (between 0.2 and 1.7) and 0.0% over 60,000 (0 to 0.1). The years without losses are the same as when doing nothing: insurance doesn’t avoid incidents.

**5.** Four: three leave exactly 60,000, which isn’t more than 60,000. It can happen, because each month can have one, but the exact probability is 0.003%, about 3 years in every 100,000. The draw giving zero doesn’t make it impossible.

**6.** 7,200 plus 4,500, **11,700**. The share of years over 60,000 goes back to the one for doing nothing, close to 3.6%. It’s the worst of all: the premium is paid and nothing is received.

**7.** 70,000: the excess of 20,000 and the 50,000 that goes over the limit. In this policy the limit changes nothing, because the most expensive incident needs exactly 80,000.

**8.** For example, customer data that has already been copied, the time those people lost or the customers who don’t come back. Money doesn’t undo any of them.

## 7. The two decisions

The middle column is the exact probability. Your table has the one from the draw.

| | Total | Over 60,000 | What it depends on |
| --- | --- | --- | --- |
| Nothing | 7,200 | 3.6% | Luck |
| Frequency | 6,600 | 1.8% | Avoiding at least 41.7% of incidents |
| Each loss | **6,100** | 0.2% | Reducing each loss by 40% or more |
| Both | 7,300 | 0.05% | Both of them working, also together |
| Insurance | 8,100 | 0.003% | Always having the updates in place |

**The condition.** 100,000 minus 60,000 is 40,000: **40%**. With half, an incident of 100,000 comes down to 50,000. With exactly 40% it comes down to 60,000, and the probability of going over that amount is 1.0%. With 39%, to 61,000, and it jumps to 3.5%. Between those two, the total for the average year rises by only 72.

**The first cooperative: the second measure, on its own.** It has the lowest total, 6,100, and the cooperative can pay for the bad year. I’d change it if the backups and the plan reduced each loss by less than 43.1%: at that point the total goes over the 6,600 of the frequency measure, which becomes the cheapest. The calculation: with a total of 6,600 and a cost of 2,500, 4,100 of loss is left; 3,100 has to be avoided, and 3,100 divided by 7,200 is 43.1%. Below 34.7%, 2,500 divided by 7,200, it would cost more even than doing nothing.

**The second: there’s more than one good answer.** Doing nothing and the frequency measure on its own are out: they mean closing in 3.6% and 1.8% of years, and they cost more than the other measure. After that, it depends on how much is paid to lower what’s left:

- **The second measure on its own.** It brings closing down to 0.2% and it’s the cheapest. The plan has to be rehearsed, and you have to measure whether it really reduces each loss by more than 40%.
- **Both.** 1,200 more a year to go from 0.2 to 0.05%. It still depends on that 40%.
- **The insurance.** 2,000 more a year for closing to be almost impossible, if it pays. Someone has to check the updates every month.

An answer is good if it looks at the probability of closing, says how much more it costs and names what it depends on. “It’s the cheapest” or “it’s the safest” isn’t enough. If you suggested putting the insurance and the second measure together, that’s valid too: the total is 9,520, because the premium is added and less is left to pay.

## 8. The production company

**The measure is best.** The average for an incident is 30,000 and, when doing nothing, 6,000 a year is lost.

| | Loss left | Total | Probability of closing |
| --- | --- | --- | --- |
| Nothing | 6,000 | 6,000 | 5% |
| Measure | 3,000 | **4,500** | **2.5%** |
| Insurance | 4,250 | 7,750 | 5% |

With the insurance, the company pays 5,000, 10,000, 10,000 and **60,000**: the 90,000 one goes over the excess by 80,000 and the insurance pays up to 30,000. The average is 21,250, and 20% of that, 4,250.

**What’s true in the note.** The measure is cheaper and lets incidents through. The insurance costs 2,000 more a year and pays part of the big ones. **What isn’t.** With it the company closes too: 60,000 is more than 50,000, so the probability is the same as when doing nothing.

**Which figure would change it.** The limit: from **40,000** per incident. The 90,000 one would leave exactly 50,000, which isn’t more than 50,000. With that limit the total would be 7,250 and you’d have to decide whether not closing is worth 2,750 more a year than the measure. Lowering the excess isn’t enough: with a limit of 30,000, at least 60,000 is always left from the 90,000 incident.

At the cooperative the limit didn’t matter. Here it’s the only thing that matters. Before comparing premiums, put the most expensive incident into the policy and look at how much is left on your side.

## Where the numbers on this page come from

Run 5 is the output of the program in the practice, on macOS with Python 3.14.3. The ranges come from running it with another 1,500 seeds. The exact probabilities were worked out separately, by adding up every combination of twelve months.
