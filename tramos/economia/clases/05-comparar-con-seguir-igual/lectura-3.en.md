---
original: cde69559cee2
---
# The figure that flips the decision (8 min)

You already have a calculation, and it says it’s worth it. It’s made of estimates, and some of them will be wrong. You don’t need to know them all exactly: you need to know **how far off each one can be before the decision changes**.

## The threshold value

The **threshold value** of a figure (*switching value*) is the number at which the decision flips. You find it like this:

1. **Say which decision you’re looking at.** For example: “We do it if it’s recovered in 12 months”.
2. **Leave a single figure without a number** and the rest as they are.
3. **Find the value** that leaves the calculation right on the edge.
4. **Check it:** put it into the sheet. If it doesn’t give the exact edge, you solved it wrongly or rounded it.

There can be more than one edge. One is “it isn’t recovered in time”. Another, further away, is “it’s never recovered”: that happens when the monthly saving gets to zero.

Moving the figures to see how much the result changes is called **sensitivity analysis**.

## A case to decide

**Fictional case.** A museum gets 100 visit requests per month and each one takes 9 minutes: 15 hours. It wants to automate them and use the program for 12 months.

- Building it takes 36 hours. It’s a fixed job: it can’t take more.
- Maintaining it, 3 hours per month.
- 10% of the requests go wrong and take 30 minutes to correct: 5 hours per month.

It saves 15 minus 3 minus 5: 7 hours per month. It’s recovered in just over 5 months.

To recover 36 hours in 12 months, saving 3 per month is enough. The thresholds come from there. Next to them is the **reasonable range**: between which values the figure may really be, given what’s known today.

| Figure | Estimate | 12-month threshold | Reasonable range | Where the range comes from |
| --- | --- | --- | --- | --- |
| Requests that go wrong | 10% | 18% | 8% to 12% | 200 old requests, tested |
| Maintenance per month | 3 hours | 7 hours | 2 to 9 hours | Nobody has maintained anything like it |
| Requests per month | 100 | 60 | 95 to 105 | The records for a year |

Which figure would you find out before deciding? Write it on your sheet, with your reason. It goes in the check.

Look at the two columns together. It isn’t enough for a figure to weigh a lot in the calculation, or for it to be poorly known. It’s worth finding out the figure whose range **crosses** the threshold: there, knowing it can change what you do. If no range crosses it, the decision holds and you can go ahead.

## What this doesn’t show

**Two changes together.** With 12% going wrong it’s recovered, and with 6 hours of maintenance too. With both at once, the saving drops to 15 minus 6 minus 6: 3 hours. It’s right on the edge. Moving one figure at a time doesn’t warn you about that, so try a bad version of everything as well.

**An option nobody put forward.** Before automating a step, ask whether it’s needed. Maybe the museum asks for a form for visits it never turns down.

**What isn’t in hours.** If a step prevents harm, removing it saves time and takes away that protection. The calculation in hours doesn’t say so: you have to write it next to it.

## To take with you

- Carrying on as now also costs, and it can change by itself. It’s the point of comparison.
- Correct your estimates with what happened before, in every option.
- You check a threshold value by putting it into the sheet.
- Find out first the figure whose range crosses its threshold.

> **Source:** switching values and the recommendation to test what’s uncertain come from “Sensitivity analysis and switching values”, in [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#sensitivity-analysis-and-switching-values), by HM Treasury, [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). That moving one figure at a time doesn’t show changes together is in “One-at-a-time (OAT)”, in [Sensitivity analysis](https://en.wikipedia.org/wiki/Sensitivity_analysis), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary in our own words. The museum, the numbers and the rule of comparing range and threshold are our own.
