---
original: 1ec5d4ddf988
---
**Help allowed:** no help. Use paper, a calculator, a spreadsheet if you like and this class’s readings. In part 1 you open a page and you can use a dictionary. Write each prediction before doing the calculation.

# Three hundred requests per month (138 min)

**Fictional case.** At a chain of hardware shops, every time someone needs to get into a program or a folder they make a request. The systems team reads it, decides and gives the access. That’s 300 requests per month, and they want to automate them. You have to compare options, find what would flip the decision and say what you’d find out first.

You can stop at the end of part 4 and carry on another day. Save the fact sheet, your spreadsheet and your predictions.

## The fact sheet

| Figure | Estimate |
| --- | --- |
| Requests per month | 300 |
| Minutes per request, today | 12 |
| Hours to build the automation | 160 |
| Hours of maintenance per month | 10 |
| Minutes to review each automated request | 4 |
| Automated requests that go wrong | 6% |
| Minutes to correct each one that goes wrong | 45 |

1. Every automated request is reviewed. The ones that go wrong are caught in that review, before the access is given, and take 45 minutes **on top of** the 4.
2. Whatever is chosen is used for **12 months** and then replaced. The months are counted from when it starts working. What happens before that is the same in every option.
3. The company accepts a change if in those 12 months it recovers the hours invested.
4. All the hours belong to the same team, which has other jobs waiting. An hour saved is worth the same as an hour invested.
5. The numbers are made up.

## 1. What the source says (20 min)

Open [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#business-as-usual). It’s a guide for British public spending: we take the method, not its rules. Words that help: *proposal*, what’s being assessed; *appraisal*, comparing options before deciding; *benchmark*, the point of comparison; *forecast error*, the difference between what was estimated and what happened; *preferred option*, the one that’s ahead.

Read three sections: “Business as usual”, [“Optimism bias”](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#optimism-bias) and [“Sensitivity analysis and switching values”](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#sensitivity-analysis-and-switching-values). Answer in your own words:

1. Why does it say that business as usual isn’t the same as doing nothing?
2. Which three things usually turn out different from what was expected, and which way?
3. Where does the percentage for correcting have to come from? What’s used if there’s no data of your own?
4. Which two questions does it give as examples of a switching value? Say them without using NPSV, which is a way of naming an option’s total balance in money.

**If the page doesn’t open,** write that down and use this summary. Business as usual is what’s expected if current arrangements continue and the proposal isn’t carried out. It isn’t doing nothing: people will go on acting to achieve what they’re after, and that has costs, benefits and risks. Costs are usually higher than expected, benefits lower and times longer. The correction comes from the organisation’s own past errors; if there’s no data, there are general values in another guide. A switching value is the one a figure would have to take for the option to stop being worth it. Examples: when it falls below another option and when its balance becomes negative.

## 2. Carry on as now or automate (18 min)

1. Without calculating, predict: how many of today’s hours disappear with the automation?
2. Work out how many hours per month carrying on as now costs.
3. Work out how many it would cost with the automation: reviewing, correcting and maintaining. Leave the three numbers in view.
4. Work out the net monthly saving, how many months it takes to recover what was invested and the balance at 12 months.

Then build the sheet. Put the names in column A and these values and formulas in B:

```text
B1   300                              Requests per month
B2   12                               Minutes per request, today
B3   160                              Hours to build
B4   10                               Maintenance per month
B5   4                                Minutes to review
B6   6                                Percentage that goes wrong
B7   45                               Minutes to correct
B8   12                               Months of use
B9   =B1*B2/60                        Carrying on as now, hours per month
B10  =(B1*B5+B1*B6/100*B7)/60+B4      Automating, hours per month
B11  =B9-B10                          Net monthly saving
B12  =B3/B11                          Months to recover
B13  =B11*B8-B3                       Balance over the months of use
```

The percentage goes in as 6, not as 6%: the formula already divides it by 100. If B11 gives zero or a negative number, there’s no saving and B12 means nothing.

**Check the sheet** with other numbers before trusting it: 100 requests, 6 minutes today, 18 hours to build, 1 of maintenance, 3 minutes to review, 10 as the percentage, 12 minutes to correct and 12 months. It has to give a saving of 2 hours, 9 months and a balance of 6. If it doesn’t, go over B10. Then go back to the figures on the fact sheet and compare with what you did by hand.

If you’re working without a spreadsheet, do the same calculations on paper.

## 3. Building takes longer (10 min)

The team’s three earlier jobs were estimated at 100, 40 and 70 hours. They took 130, 52 and 91.

1. What percentage over did each one go?
2. Predict whether, corrected like that, the automation still meets rule 3.
3. Correct the 160 hours and work out the months and the balance again.

## 4. One figure at a time (28 min)

Put 160 back. In this part you change a single figure and leave the others as on the fact sheet.

**The percentage that goes wrong.**

1. Predict: up to what percentage is it recovered in 12 months? From which one is it never recovered?
2. Find the first. One way: how much do you have to save per month to recover 160 in 12 months? Of today’s 60 hours, how many are then left for correcting? How many requests is that? What share of 300?
3. Find the second in the same way, with a saving of zero.
4. **Check both in the sheet.** Write the calculation in B6, not the rounded number: for example, if you got 20 requests, `=20/300*100`. The first has to give exactly 12 months and the second, a saving of zero. With the second, B12 divides by zero and may show an error: that’s expected; look at B11. If a number that’s almost zero appears, it’s because of rounding.

**The others.** Find the value that gives exactly 12 months for each one and check it in the sheet:

| Figure | Fact sheet | 12-month threshold |
| --- | --- | --- |
| Hours to build | 160 | |
| Maintenance per month | 10 | |
| Minutes to review | 4 | |
| Minutes per request, today | 12 | |

5. Is there any number of hours to build that means it’s never recovered, even if the program were used forever? Why?
6. Now put in the corrected hours from part 3. What’s the threshold for requests that go wrong at 12 months? Compare it with the 6% on the fact sheet.

**To pick up again:** put 160 and 6 back. Save the sheet and the thresholds.

## 5. Asking for fewer approvals (22 min)

Someone looked at what gets requested. Of the 300 requests, 75 are for three things that all the staff use: the calendar, the manuals and the room booking. In the last six months none was turned down. They propose giving those three things to each person when they start work and removing them when they leave, with no request. Nothing is automated.

- Preparing it takes **30 hours**.
- Checking once a month that the three lists are up to date takes **3 hours**.
- Those 75 also take 12 minutes each: they were timed separately.
- The other 225 stay as they are today. Of those, **31** were turned down in six months. There are requests to see salaries and customer data.

1. Predict which of the three options leaves the best balance at 12 months.
2. Work out this option’s hours per month, its net saving, how many months it takes to recover and its balance.
3. Complete the table with the estimates on the fact sheet:

| | Carry on as now | Automate | Ask for fewer approvals |
| --- | --- | --- | --- |
| Hours invested | 0 | 160 | 30 |
| Hours per month | | | |
| Net monthly saving | — | | |
| Months to recover | — | | |
| Total over 12 months | | | |
| Balance | — | | |

**Check it:** the total for carrying on as now minus the total for each option has to give its balance. If it doesn’t, you counted something twice or left out what was invested.

4. Correct the 30 hours too, with the percentage from part 3. Does the order change?
5. Someone asks for both: first remove the 75 requests and then automate the 225 that are left, with the same 160 hours to build and 10 of maintenance. How much would the automation save per month now? Is it recovered in 12 months?
6. Another person says: “If removing 75 approvals saves that much, let’s remove all 300”. Answer them with a fact from the list and with something that the calculation in hours doesn’t show.

## 6. What’s worth finding out (18 min)

So far one option is ahead. Which figure could change that? For automating to beat it, its balance has to go above the one for asking for fewer approvals.

1. Find the percentage of requests going wrong at which the two options leave the same balance. Use the 160 and the 30 hours on the fact sheet. Check it in the sheet.
2. Compare your thresholds with this table. The last column is already worked out for the other figures:

| Automation figure | Reasonable range | Where it comes from | Ties with asking for fewer at |
| --- | --- | --- | --- |
| Hours to build | 160 to 208 | The three earlier jobs | 84 |
| Maintenance per month | 9 to 12 | A similar program they already use | 3.7 |
| Minutes to review | 3.5 to 4.5 | Timed | 2.7 |
| Minutes to correct | 40 to 50 | Timed | 23.9 |
| Minutes per request, today | 11.5 to 12.5 | Timed over 100 requests | 13.7 |
| Requests that go wrong | 2% to 15% | See below | (your result) |

The 6% comes from a test on paper: they wrote down the program’s rules and applied them to 50 old requests, chosen because they were clear. Three went wrong. In two other automations by the team, the percentage was 2 and 15.

3. For each figure, write down whether its range crosses the 12-month threshold, the tie, both or neither. You didn’t work out the minutes to correct in part 4: their 12-month threshold is 55.6.
4. If you could find out **just one** before deciding, which would it be? Justify it with the table.
5. What’s weak about the test with the 50 requests? Propose a better one, without building anything and without giving any access. Before doing it, write down what you’d do with each result.
6. In the best case, 2% going wrong, how much more would automating leave than asking for fewer approvals? How many hours would you spend on finding it out?

## 7. The updates, no guide (22 min)

**Fictional case.** A catering company has 40 computers. One person installs the security updates by hand: 15 minutes per computer per month. They’re offered a tool with no licence fee that installs them by itself.

- Getting it working takes 45 hours.
- Maintaining it takes 2 hours per month, however many computers there are.
- Each month it fails on 5% of the computers, and fixing each one takes 60 minutes.
- Either way, they all end up up to date within the same month.
- 30 of the 40 computers have already been sold. At the end of month 5 they’re replaced by others that update themselves and need no work. The date is signed. The other 10 stay the same.
- The comparison is over 12 months. That person’s hours have another use.
- The tool would start working on the first day of month 1. The 45 hours are counted separately.

Someone wrote:

> “Today it’s 10 hours per month and with the tool it would be 4. The 45 hours are recovered in seven and a half months, so over the year we gain 27. Doing nothing, on the other hand, costs us 120 hours. Let’s do it”.

Decide whether it’s worth it. Answer with your calculations which part of the note is true and which isn’t. Write down one figure that would make you decide the opposite, from what value, and check that with that value the balance is zero.

Before opening the solution, write down which part of your calculation leaves you with the most doubts.
