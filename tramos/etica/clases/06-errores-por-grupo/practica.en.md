---
original: d486d02631e3
---
**Help allowed:** no help. Use paper, a calculator or a spreadsheet, and the readings from this class. In part 6 you can use a translator. Write each answer before checking it.

# Two rules for the same 200 accounts (144 min)

**Fictional case.** An online fair sells wooden toys. A detector flags sellers’ accounts that look stolen. The fair tried two rules of the detector on the same 200 accounts: 100 belonging to people who live in the **highlands** and 100 to people who live in the **port**. You have to count the errors for each group and decide which rule it carries on with.

The sample has many stolen accounts on purpose, to keep the sums short. It doesn’t describe a real fair.

## The fact sheet

1. A flagged account is suspended at once. It can’t sell until a person reviews it, and that takes two days.
2. A stolen account that isn’t flagged stays open. Whoever stole it collects the sales, and the seller loses that money.
3. The reviewer only sees the alert “possible theft”. They don’t see which group the account is from.
4. The detector doesn’t receive the group either. It uses three signals: a network address it hadn’t seen before, several mistyped passwords and a change in the account where payments are received.
5. In the highlands, most people sell from their phones, and the network gives them a new address almost every time. In the port, most use a fixed connection.
6. In the highlands, the fair is the main income for most people. In the port, most also sell in a shop.
7. In two days, an account from the port sells, on average, twice as much as one from the highlands.
8. After the trial, all 200 accounts were reviewed, one by one, with their owners. For this exercise, that result is certain and complete.
9. Nobody has measured how many stolen accounts there are in each group in an ordinary month.

## The record

The 200 accounts are gathered into 16 batches. All the accounts in a batch have the same values in the other columns.

| Batch | Group | On review it was | Rule 1 flagged it | Rule 2 flagged it | Accounts |
| --- | --- | --- | --- | --- | --- |
| 1 | Highlands | fine | no | no | 38 |
| 2 | Port | stolen | yes | yes | 14 |
| 3 | Highlands | fine | yes | yes | 3 |
| 4 | Port | fine | yes | no | 1 |
| 5 | Highlands | stolen | yes | yes | 34 |
| 6 | Port | stolen | no | no | 2 |
| 7 | Port | fine | no | yes | 5 |
| 8 | Highlands | stolen | no | yes | 6 |
| 9 | Port | stolen | yes | no | 2 |
| 10 | Highlands | fine | yes | no | 7 |
| 11 | Port | fine | no | no | 71 |
| 12 | Highlands | stolen | no | no | 4 |
| 13 | Port | stolen | no | yes | 2 |
| 14 | Highlands | fine | no | yes | 2 |
| 15 | Highlands | stolen | yes | no | 6 |
| 16 | Port | fine | yes | yes | 3 |

## 1. Before counting (6 min)

Look at the fact sheet, without adding up the batches. Write down which group you think will have more good accounts flagged by mistake with rule 1, and which line makes you think so.

## 2. Rule 1 (25 min)

Build one table for the highlands and another for the port, in this form:

| | Flagged | Not flagged | Total |
| --- | --- | --- | --- |
| Stolen | | | |
| It was fine | | | |
| Total | | | 100 |

In each cell, also write down the batches you added up. Use the rule 1 column and don’t look at the rule 2 one.

**Check the totals:** each group adds up to 100 and each batch appears only once. If it doesn’t add up, cross out in the record the batches you’ve already used: the one left uncrossed, or the one you crossed out twice, is the mistake.

Then work out, for each group:

- of the flagged ones, how many were stolen;
- of the stolen ones, how many were flagged;
- of the ones that were fine, how many were flagged by mistake.

Always write the division (“40 out of 50”) next to the percentage, rounded to a whole number. Finish with one sentence: how are the two groups alike and how aren’t they?

## 3. Rule 2 (18 min)

First write down what you expect to change. Then repeat the two tables and the three proportions with the rule 2 column.

**Check against part 2:** the number of stolen accounts and of accounts that were fine can’t change, because they’re the same accounts. If it changed, you added a batch in the wrong row.

Put everything together in a table with four rows (rule and group) and three columns (the proportions). Mark which ones are the same in both groups with each rule.

## 4. Looking for a number that doesn’t exist (10 min)

Go back to rule 1. Leave the stolen ones as they are: 40 flagged in the highlands and 16 in the port. You’re going to change only how many good accounts **from the port** are flagged by mistake.

1. How many would there have to be for 80% of the flagged ones to be stolen, as in the highlands?
2. How many for 20% of the ones that were fine to be flagged, as in the highlands?

Write why it can’t be the same number. Use how many stolen accounts there are in each group.

## 5. If there were few stolen accounts (15 min)

Now suppose 10,000 accounts in each group, with 100 stolen in each: 1 in every 100. Suppose too that each rule keeps the second and the third proportion you worked out. We don’t know whether it would be so: it’s a calculation to see what happens.

Before calculating, write down what share of the flagged ones you expect to be stolen. Then complete, for each rule and group: stolen ones flagged, good ones flagged by mistake and, of the flagged ones, what share were stolen (to one decimal place).

Answer in two lines: what would the reviewers see almost every time? What happened to the difference between the groups in rule 2, and why?

## 6. A real case: COMPAS (30 min)

COMPAS is a program that gives each person accused of a crime a score for the risk of reoffending. Courts in the United States used it. In 2016, ProPublica, an investigative newsroom, compared the scores from a county in Florida with what happened over the following two years. It counted a **new arrest** as reoffending.

**The tables.** Open [How We Analyzed the COMPAS Recidivism Algorithm](https://www.propublica.org/article/how-we-analyzed-the-compas-recidivism-algorithm) and search the page for “FP rate”. The first result is in the “All Defendants” table. The next two are “Black Defendants” and “White Defendants”. Further down there are three more, about violent crimes: don’t use those.

- “Low” is low risk. “High” puts medium and high risk together: here it’s the flag.
- “Survived” means there was no new arrest in those two years. “Recidivated”, that there was.
- “PPV” is the first of your proportions. “FP rate”, the third. “FN rate” is what the second one needs to reach 100.

With the four numbers in each table, work out the three proportions for Black people and for white people. Compare with PPV, FP rate and FN rate. If yours don’t match, check which total you divided by.

**The paper.** Open [Inherent Trade-Offs in the Fair Determination of Risk Scores](https://arxiv.org/pdf/1609.05807) and read two parts of section 1: the paragraph that begins “First, at various points” (page 1), and from “Providing guarantees for decision procedures” (page 2) up to where 1.1 begins (page 3). You can skip the advertising and medical examples. Look for:

- what the report criticized about COMPAS and what other analyses observed;
- the three conditions it proposes. They’re similar to your three proportions, but they aren’t the same: they look at the score, not at a yes or a no. “Calibration” is similar to the first; “balance for the positive class”, to the second; and “balance for the negative class”, to the third. The difference: your proportions count flags; the two “balance” ones compare the average score;
- what it proves about meeting them all at once. It mentions special cases; there are two, and section 1.2 names them: being able to predict without error, or the groups having the same base rate.

Write:

1. one sentence with the best version of each position, and which proportion each one looks at;
2. why both may have done their sums correctly;
3. one thing these tables don’t show.

**If a page doesn’t open,** use this and note it in your report. Tables: Black people, with no new arrest, 990 “Low” and 805 “High”; with a new arrest, 532 and 1369. White people, 1139 and 349; 461 and 505. The paper says that the report pointed to errors that fell differently depending on the group, and that other analyses found that the same score matched a similar probability in both. Then it proves that, except in those two special cases, those ideas can’t all be met at once.

## 7. Choose a rule (20 min)

The fair will carry on with only one of the two. In ten lines at most, write:

1. which rule you choose and which proportion it evens out;
2. which group is worse off with your choice, compared with the other rule, and by how many accounts;
3. who pays for that error, with the number of the line on the fact sheet;
4. the best reason in favor of the other rule;
5. a possible cause of the difference that isn’t an intention, and which piece of data would test it;
6. which piece of data would make you change rule.

There’s no expected choice. Check yours with this list:

- every number comes from your tables or from a calculation you wrote down, and says which total it’s out of;
- every reason about what happens to someone names a line on the fact sheet;
- it says who is worse off, without “a bit” or “some”;
- the reason in favor of the other rule is one that somebody who prefers it would sign;
- the cause is written as possible, not as a fact.

If something isn’t met, correct that line and go through the list again.

## 8. Another report, with no guide (20 min)

**Fictional case.** A company maintains elevators. People ask for a repair by text or by voice message, and a program flags the requests that look urgent. A technician goes to the flagged ones the same day. The rest wait ten days. An example of urgent is a door that closes even with someone in the way. Afterwards, all 120 requests from one month were reviewed, one by one: what the technician found was taken as true.

- **By text:** 60 requests, 20 urgent. 20 were flagged: 18 urgent and 2 that weren’t.
- **By voice:** 60 requests, 20 urgent. 10 were flagged: 9 urgent and 1 that wasn’t.

The company wrote: “When the program flags, it’s right 9 times out of 10 in both groups. And with voice messages it’s wrong less often: it flagged only one request too many. Treatment is even”.

Write what you’d answer, with your calculations; who bears the error and what you’d do tomorrow. Someone from the company adds: “Anyway, it’s been proved that you can’t even everything out”. Does that reason work here?

Before looking at the reference, write down which of your answers you’re least sure about.
