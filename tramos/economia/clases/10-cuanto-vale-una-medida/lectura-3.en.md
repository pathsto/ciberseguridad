---
original: 7d02c0c028e0
---
# The very bad year (10 min)

Two risks for the same organization, in one year:

- in one there’s a 10% probability of losing 10,000;
- in the other, a 1% probability of losing 100,000.

The average of both is 1,000. For someone who closes if they lose more than 50,000, they aren’t the same: only the second can close them down. The Green Book calls those rare and very costly results *tail risks*, and warns that a range or a percentile (the value that a given share of cases doesn’t go over) often doesn’t show them well.

That’s why another number goes next to the average total: **the probability of losing more than an amount** that matters.

## Comparing it with draws

When a year can have several incidents of different sizes, that probability is found by simulating. The computer draws, month by month, whether there’s an incident and how much it costs. This is repeated for a thousand years, and you count how many went over the amount. To compare measures:

- **The same draws for all of them.** If each has its own, you don’t know whether it won for being better or by luck.
- **The average, by hand.** A few very expensive years move it, and a thousand draws can change the order.
- **Repeat.** If the same measure gives 3% one time and 4% another, a difference of 0.3 points from its rival doesn’t say which is better. In that case they aren’t ranked.

And if it never happened in a thousand years, that doesn’t mean it can’t happen either.

## Insurance changes who pays

Insurance doesn’t avoid incidents. It changes who pays for part of them. Four words:

- **Premium:** what’s paid every year, whether or not there are incidents.
- **Excess** or *deductible*: the part of each incident that the organization always pays.
- **Limit:** the most the insurance pays.
- **Exclusion:** a situation in which it doesn’t pay.

With an excess of 10,000 and a limit of 50,000 per incident:

| Loss | The insurance pays | The organization pays |
| --- | --- | --- |
| 8,000 | 0 | 8,000 |
| 45,000 | 35,000 | 10,000 |
| 90,000 | 50,000 | **40,000** |

In the last row, the insurance reaches its limit and the rest goes back to the organization.

If the premium is higher than what the insurance pays out on average, the average year ends up costing more. It can still be worth it for someone who can’t stand the very bad year. But that protection is worth something **only if it pays**: you have to read what the policy excludes and what it asks you to keep in order.

## A case to decide

**Fictional case.** A printing shop has at most one incident a year. The probability is 5% and it always costs 80,000. It’s looking at three options and will choose only one:

| | Cost per year | What it does |
| --- | --- | --- |
| A, a measure | 1,000 | Halves the probability |
| B, an insurance policy | 3,500 | Excess of 20,000 and limit of 100,000 |
| C, another insurance policy | 2,000 | Excess of 10,000 and limit of 30,000 |

Both policies pay if the printing shop does what they ask, and it does.

Which would you choose if the printing shop closes when it pays more than 40,000 for incidents in a year? And if it can pay 80,000 without trouble? Do the calculations and write down your reasons. They go in the check.

## To take away

- A measure is worth what it avoids. Compare cost plus loss left.
- Two measures together avoid less than the sum: the second acts on what the first one left.
- The average doesn’t show the very bad year: look for the probability of going over the amount that matters.
- Insurance changes who pays, up to its limit and if the policy’s terms are met.

> **Source:** rare and very costly results are in “Expressing uncertainty in quantitative terms”, in [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#expressing-uncertainty-in-quantitative-terms), by HM Treasury. Exclusions are in [Understanding cyber insurance policies](https://www.ncsc.gov.uk/collection/cyber-insurance-what-you-need-to-know/understanding-cyber-insurance-policies), by the NCSC, the United Kingdom’s cyber security centre. Both under the [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summarised. The cases, the numbers and the precautions for comparing draws are our own.
