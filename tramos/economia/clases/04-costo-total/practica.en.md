---
original: 2e9db0bff356
---
**Help allowed:** no help. Use a spreadsheet, paper and this class’s readings. In part 1 you open two pages. Write each prediction before checking it.

# Thirty-six months (143 min)

**Fictional case.** A beekeepers’ cooperative keeps its passwords in a spreadsheet that everyone copies. It wants to move to a password manager and has two options. You have to say which one costs less and how far your answer holds.

You can stop at the end of part 4 and carry on another day. Save the sheet, the fact sheet and your predictions.

## The fact sheet

| | Free software, on a rented server | Hired service |
| --- | --- | --- |
| Installing, once | 80 hours: 60 to get it running and 20 to learn to administer it | 20 hours: 8 to set it up and 12 to learn to administer it |
| Paid per month | 40 for the server | 180 for the first 12 months; from month 13, 260 |
| Maintaining, per month | 14 hours | 3 hours |
| Retiring it, once | 10 hours | 40 hours |

1. Each hour of work is worth 18 pesos.
2. The amounts are in January pesos. So are the 260: they’re what it will cost from month 13, stated in January pesos.
3. It’s installed before month 1 and retired after the last one. The fee or the server is paid only for the months of use.
4. Both options do the same work and, for this exercise, protect equally well. In a real case that would have to be checked separately.
5. The 25 people who will use it need one hour of explanation, with either one.
6. There are no other costs.

## 1. A list and three definitions (22 min)

**The list.** Open [Total cost of ownership](https://en.wikipedia.org/wiki/Total_cost_of_ownership), on Wikipedia, and read the opening and “Computer and software industries”. The page warns that it needs more citations: use it as a reminder, not as proof.

1. Write down five items from the list that wouldn’t appear on a pricing page.
2. Which of those five are in the fact sheet and which aren’t? Choose one that’s missing and write down who you’d ask about it.

**The definitions.** Open [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026) and search the page for “Capital costs:”. Read the three definitions that appear together: capital costs, operating costs and maintenance costs. They’re about social costs, the ones that fall on anyone. Here we use the same division for what the cooperative pays.

3. Write each definition in your own words, in one line.
4. Classify these three rows of the free software: the 60 hours to get it running, the 40 for the server and the 14 hours per month.
5. Place the five moments from reading 1 in those definitions. Which one doesn’t fit any of the three?

**If a page doesn’t open,** write that down and carry on with this. From the list: data migration, information technology personnel, backups, audits, insurance, training, downtime, replacement or decommissioning. From the definitions: capital costs, the ones at the start; operating costs, the ones for keeping it running; maintenance costs, the ones needed so that it keeps working and bringing benefits.

## 2. Before the calculation (6 min)

Without calculating, write down:

1. which option you think costs less over 36 months and which over 12;
2. how many hours of maintenance per month the free software would have to need for your 36-month answer to flip.

Don’t change it afterwards.

## 3. The sheet (28 min)

First, the figures you’ll change later on. They appear only once, at the top:

| | A | B |
| --- | --- | --- |
| 1 | Months in the first year | 12 |
| 2 | Months after the first year | 24 |
| 3 | Value of an hour | 18 |
| 4 | Maintenance hours per month, free software | 14 |

Further down, build a table for each option, **with one row per item**. For the free software: getting it running, learning, server, maintenance, retiring it and total. For the service: setting it up, learning, first-year fee, fee from month 13, maintenance, leaving and total. Next to each total, two more columns: currency and date of the price.

These are two of the formulas:

```text
Getting it running:             =60*B3
Free software maintenance:      =B4*B3*(B1+B2)
```

Write the others. Wherever you need a figure from the top, use its cell and not the number. For the total, adding the cells with `+` is enough.

Leave out the explanation for the 25 people, and note on the sheet why you can.

**Check each total by another route,** on paper: what’s paid once, plus what’s repeated. For the service, separate the first 12 months from the 24 that follow. If it doesn’t match the sheet, compare row by row. The most common slips are forgetting to multiply by the value of an hour or charging the 260 from month 1.

## 4. What shows and what doesn’t (12 min)

1. Which option costs less over 36 months, and by how much? Compare with your prediction.
2. For each option, how much of the total arrives on an outside invoice and how much is the cooperative’s own hours?
3. Someone compares only the invoices. Which one would they choose, and how much would they think they’re saving?
4. To ask for the money and the hours for the chosen option, what has to be added back in?

**To pick it up again:** save the sheet with the 36 months and write down the two totals. You’ll carry on with the same sheet.

## 5. Twelve months (15 min)

1. Predict which rows change and which stay the same.
2. Put 0 in B2. Write down the two totals and the difference.
3. Divide each 36-month total by three. Why isn’t it the same?
4. From month 13, how much does each option cost per month? What happens to the difference as the period gets longer?
5. If everything stayed the same after month 36, from which month of use would the other option cost less?

## 6. The switching value (22 min)

Put 24 back in B2.

1. On paper, work out with how many monthly hours of maintenance the free software would cost the same as the service.
2. **Check it:** write that calculation in B4, as a formula and without rounding. The two totals have to be equal. If they aren’t, check whether you took only the maintenance out of the free software and left everything else in.
3. Repeat both steps for 12 months.
4. Go back to 36 months and 14 hours. Look for another switching value: what fee from month 13 would make the two options tie?
5. Complete the sentence: “Over 36 months … is better as long as…”. Then write down what you’d measure before signing, and how.

## 7. Two prices, two dates (13 min)

The cooperative also wants to buy some security keys, small devices that confirm who is signing in to an account. They’re paid for once, both offers include the same and there are no other costs. The purchase is made in August.

- **Offer X:** 1,000 pesos. It’s a quote from March.
- **Offer Y:** 1,100 pesos. It’s a quote from August.

An invented price index stands at 100 in March and 125 in August.

1. Convert offer X to August pesos.
2. What’s wrong with the sentence “X is 100 pesos cheaper”?
3. Is your calculation enough to choose Y? Say what you’d do before buying.
4. Go back to line 2 of the fact sheet. If the contract said “180 pesos per month, fixed, with no adjustment” and there were inflation, would the twelve payments cost more or less than 2,160 January pesos?

## 8. The photo archive, without guidance (25 min)

**Fictional case.** A town’s photo archive is going to store copies of its images for 24 months. After that, everything goes to the regional library, which already has its own system. Each hour of work is worth 20 pesos, all the amounts are in May pesos and there are no other costs.

- **Service A:** 90 pesos per month. Installing it takes 10 hours and maintaining it, 2 per month. To take the photos away it charges 1,200 pesos, and the transfer takes 20 hours.
- **Service B:** 130 pesos per month. Installing it takes 25 hours and maintaining it, 1 per month. There’s no charge for taking the photos away, and the transfer takes 5 hours.

With either one, someone has to check once a month that the copies can be opened. That takes an hour, on top of the maintenance.

Someone wrote:

> “A is cheaper per month and takes less than half the time to install. A is better. We can talk about leaving in two years.”

Decide and answer with your calculations. Include the sentence “… is better as long as…” with a switching value, the check of that value and one thing you’d ask before signing.

Before opening the solution, note which number in your calculation you’re least sure about.
