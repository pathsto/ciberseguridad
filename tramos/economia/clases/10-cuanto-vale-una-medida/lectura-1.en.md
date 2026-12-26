---
original: 8cb754db720e
---
# What it avoids and what it still leaves (8 min)

A security measure is offered for what it avoids. But once you’ve paid for it, part of the risk is still there, and that part costs money too. To compare it with another measure you need both numbers.

## How much is lost on average

**Fictional case.** At a rowing club, each month there’s a 2% probability of an incident that stops the systems from working. When it happens, it costs 10,000 pesos on average.

1. **Incidents per year.** 12 months times 2% is 0.24: roughly one every four years.
2. **Average loss per year.** 0.24 times 10,000 is 2,400 pesos.

Hardly any year loses 2,400. Most lose nothing and a few lose much more. The average is useful for comparing expenses that repeat over many years. What it doesn’t show is in the third reading.

## What a measure is worth

The club is offered a measure costing 480 pesos a year that halves the **frequency**: how many incidents there are.

- **What it avoids:** 1,200 a year, half of 2,400. On average, that’s the most it’s worth paying for it.
- **What it still leaves:** the other 1,200.

| | Cost of the measure | Average loss left | Total for the average year |
| --- | --- | --- | --- |
| Do nothing | 0 | 2,400 | **2,400** |
| With the measure | 480 | 1,200 | **1,680** |

The club spends 720 less in an average year. You can also get there the other way: it avoids 1,200 and costs 480, which leaves 720. It’s the same calculation written in two ways. Use one or the other: adding the 1,200 avoided to the 720 counts the same thing twice.

## Reducing the frequency or reducing the size

Another measure could leave the same number of incidents and make each one cost half. The calculation is 0.24 times 5,000: that also leaves 1,200.

In the average, the two do the same. In the life of the club, they don’t. With the first there are more quiet years. With the second, there are as many incidents as before, but smaller ones.

## How much it has to reduce to pay for itself

“It halves the frequency” is an estimate, and it’s almost always made by whoever is selling. It’s worth knowing how far off it can be before the measure stops being worth it.

The measure costs 480 and the whole risk, 2,400. 480 divided by 2,400 is **20%**. If it reduces the frequency by exactly 20%, it avoids 480 and the total goes back to 2,400: having it or not makes no difference. If it reduces it by less, going by the average it isn’t worth it.

That 20% is a **threshold value**: the number at which the decision flips.

> **Source:** the idea of putting what’s gained next to the cost is in “Cost”, in the chapter [Embracing Risk](https://sre.google/sre-book/embracing-risk/) of *Site Reliability Engineering*, by Marc Alvidrez and Mark Roth, Google, [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/): link only. Multiplying each value by its probability and adding up is in “Expressing uncertainty in quantitative terms”, in [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#expressing-uncertainty-in-quantitative-terms), by HM Treasury, [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: explained in our own words. The case and the numbers are our own.
