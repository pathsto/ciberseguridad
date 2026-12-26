---
original: 843ded8dfdc3
---
**Help allowed:** no help. Use a spreadsheet, or paper and a calculator, and this class’s readings. In part 1 you open three pages. Write each answer before checking it.

# Twelve cases and one working day (134 min)

**Fictional case.** The security desk at a fabric distributor has twelve cases today and a 480-minute day. They don’t all fit. You’ll put the day together three times, each one the way someone who only wants to look good under the rule they’re given would. Then you’ll write your own rule and look for the way to game it.

You can stop at the end of part 4 and carry on another day. Save the sheet, the three days and your predictions.

## The fact sheet

| Case | Minutes | Harm avoided by handling it today |
| --- | --- | --- |
| **A.** Tidying up the permissions of a shared folder | 110 | 110 |
| **B.** Cutting off a public link to a price list | 15 | 90 |
| **C.** Fixing a known flaw in the orders server | 200 | 1000 |
| **D.** Closing a repeated antivirus alert | 35 | 30 |
| **E.** Removing the access of a supplier who no longer works there | 85 | 510 |
| **F.** Reviewing odd sign-ins to a Finance account | 170 | 680 |
| **G.** Answering whether a promotional email is fake | 25 | 20 |
| **H.** Isolating a computer that connects to an unknown site | 130 | 910 |
| **I.** Setting up the second factor for a new workstation | 60 | 60 |
| **J.** Changing a password that was published | 50 | 400 |
| **K.** Updating the reception computer | 150 | 300 |
| **L.** Reducing the noise of a test machine’s alerts | 100 | 50 |

1. The harm is what is lost if the case isn’t handled today. The amounts are invented and have no currency.
2. Each case is handled in full or not touched. The order within the day changes nothing and there are no breaks.
3. The harm of each case was estimated by another area before the day started. For this exercise, the numbers are exact and they add up.
4. In the three days of part 3, closing a case means resolving it.

## 1. Three short readings (25 min)

Read each text and answer in your own words.

**[Goodhart’s law](https://en.wikipedia.org/wiki/Goodhart%27s_law), on Wikipedia.** Read the introduction.

1. What does a measure lose when it becomes a target? Say it with the example of the reports in the chain of plant nurseries.

**[Section 6.10 of The Economy 1.0](https://books.core-econ.org/the-economy-v1/book/text/06.html#610-principals-and-agents-interactions-under-incomplete-contracts), by CORE.** Read all of it. Where it says “principal”, read “whoever delegates”; where it says “agent”, “whoever acts on their behalf”. The beginning mentions Maria and her employer, from earlier sections: you don’t need to know them.

2. Solve the first part of exercise 6.10, the one about the security guard: who delegates, who acts and which part of the work can’t be seen or verified?
3. Make up a measure to reward that guard and write how they would look good without guarding any better.

**[“Motivation for Error Budgets”](https://sre.google/sre-book/embracing-risk/#xref_risk-management_unreliability-budgets), in Site Reliability Engineering.** It’s near the end of the chapter. Read up to and including “Benefits”.

4. What is each team evaluated on and which way does it push them?
5. Who measures, and what happens when the error budget is used up?

**If a page doesn’t open,** write it down and use this summary. Goodhart: when an indicator becomes the target of a policy, it loses the information that made it work as an indicator. CORE: whoever delegates wants the other party to do something; doing it doesn’t suit that party, and the action can’t be seen or can’t be proven, so a contract isn’t enough to ensure it. In the exercise, a company hires a guard to protect its premises at night. Site Reliability Engineering: the team that develops the product is evaluated on speed and the one that looks after the service, on the service being reliable. They agree on how much it may fail per quarter. Monitoring measures how much it failed. While there’s margin left, changes are published; when it’s used up, they stop for a while.

## 2. Three predictions (8 min)

These are the rules. Under each one, the person gets a bonus if they come out better than the others:

- **Rule 1:** most cases closed.
- **Rule 2:** lowest average duration of the cases closed, with a minimum of six closed.
- **Rule 3:** most harm avoided.

Without doing any calculations, write for each one:

- which cases someone who only looks at that rule will choose first;
- whether they’ll touch case C, the one with the most harm;
- which of the three days will leave the most cases open and which one the most harm unavoided.

Don’t change it afterwards.

## 3. Three days (31 min)

On the sheet, put the twelve cases in rows 2 to 13: the letter in column A, the minutes in B and the harm in C. Use columns D, E and F for the three days: write 1 if the case is closed and 0 if it isn’t.

For the first day, these formulas give the minutes, the cases closed and the harm avoided:

```text
=SUMPRODUCT(B2:B13*D2:D13)
=SUM(D2:D13)
=SUMPRODUCT(C2:C13*D2:D13)
```

`SUMPRODUCT` multiplies row by row and adds up the results: only the cases with a 1 count. If your program is in another language, these functions may have other names. For the other two days, change the D to E or to F. The average duration is minutes divided by cases closed.

1. **Day 1.** The largest number of cases that fits in 480 minutes.
2. **Day 2.** The lowest average, with six cases or more. Write down how many minutes are left over and what would happen to the average if they were used. What would this person close if there were no minimum?
3. **Day 3.** The most harm avoided. Add a column with the harm per minute and use the order from the second reading.

**Check each day:**

- the minutes don’t go over 480;
- in day 1, if you swap one of the closed cases for an open one, it no longer fits;
- in day 2, if you swap one for an open one, or add another, the average rises;
- in day 3, following the order without skipping any, the minutes give exactly 480. If you don’t get exactly that, review the divisions.

## 4. What’s left unattended (15 min)

Complete the table:

| | Day 1 | Day 2 | Day 3 |
| --- | --- | --- | --- |
| Cases closed | | | |
| Minutes used | | | |
| Average duration | | | |
| Harm avoided | | | |
| Cases unattended | | | |
| Harm unavoided | | | |
| Open case with the most harm | | | |

**Check it:** in each column, the cases closed plus the ones left give 12, and the harm avoided plus the harm left gives 4160.

Answer:

1. Which day leaves the most cases open? And the most harm? Does it match your predictions?
2. Someone sees day 1 and writes: “This person can’t tell what matters. They have to be replaced”. Answer them with two numbers from the table and one line about the rule. Say too what you **don’t** know about that person.
3. What is left unattended even with the best of the three? Can another rule fix it?

## 5. Your rule and how to game it (30 min)

Whoever delegates isn’t happy with any of the three and asks you for another.

1. **Write your rule** in one sentence: what is counted and which number is better. It has to be possible to calculate it with the sheet. Repeating one of the three or turning it around doesn’t count. Ideas to start: points according to harm, cases above a certain harm, a list that goes first.
2. **Work it out for day 3**, the one that avoids the most harm. That’s your point of comparison.
3. **Look for the way to game it.** Use column G for a day that comes out **better** than day 3 under your rule and **avoids no more harm**. You can:
   - choose other cases that fit in 480 minutes;
   - close without resolving: it takes 5 minutes, counts as closed and avoids nothing;
   - split a case in two: each part is written down as a case and between them they add up to the same minutes and the same harm;
   - change a record, if your rule depends on something written by whoever handles the cases.
4. **Choose a second measure** and work it out for day 3 and for the gamed day. It has to get worse in the gamed day. Say who writes it down.
5. **Write the corrected rule:** the two measures together and what is done if one improves and the other gets worse.

If you close without resolving or change a record, add one column with what **is written down** and another with what **happened**. The harm avoided is always counted with what happened.

**Check the gaming:** the minutes don’t go over 480, your measure improves and the harm avoided doesn’t go over 2910.

**If you can’t find any way to game it,** write down what you tried and do steps 2 to 5 with this rule: “3 points for each case that avoids 500 or more and 1 point for each of the others; whoever adds up the most points wins”. That one can be gamed by choosing cases.

## 6. Two difficult people, without a guide (25 min)

**Fictional case.** A sailing club has a booking system. This is everything that happened with its updates in June:

1. Each update takes the system down for 10 minutes. The manufacturer marks some as urgent, because they fix serious security flaws.
2. Nerea prepares and installs them. Preparing an ordinary one takes Nerea 1 hour; an urgent one, 4. Nerea gets a bonus if the month closes with 8 or more installed.
3. Fabio looks after the system staying up and can reject any date. Fabio gets a bonus if the system isn’t down for more than 30 minutes in total in the month.
4. From the 1st to the 10th there was no update to install.
5. On the 11th, the manufacturer publishes nine: seven ordinary and two urgent.
6. From the 12th to the 20th, Nerea prepares the seven ordinary ones and asks for a date for each. Fabio approves three, which are installed, and rejects four.
7. On the 23rd, Nerea asks for a date for the two urgent ones. Fabio rejects both.
8. On the 30th there are three installed, 30 minutes of downtime and two urgent ones not installed. Nerea doesn’t get the bonus and Fabio does.

Management writes:

> “Nerea installed nothing in the first ten days and left the urgent ones for the end. Fabio approves three and then rejects everything, out of stubbornness. Both have to be replaced”.

Write an answer to management: what you would change, in what order and why. Use lines from the record to show what could have been predicted from the way they’re measured, what has another explanation and what isn’t known. Your proposal has to come with the way to game it, what would show it and a result in July that would make you think you were wrong.

Before opening the solution, write down which part of your answer leaves you with the most doubts.
