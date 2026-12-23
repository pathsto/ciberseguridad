---
original: aeca75cf72b1
---
# Four controls at the language school

The practice adds up to 130 minutes in six parts. You can stop at the end of any of them: “To pick up later” says what to save. If you do it over two days, the best place to stop is after part 2.

**Help allowed: documentation** in part 1: the linked texts, the readings and a dictionary or translator. In parts 2 to 6, **no help**: only your notes, the readings, what the instructions show and a calculator. Paper is enough. Everything is free and needs no account.

The cases are fictional. Do not add data about real people or organizations. None of this is legal advice: what can be asked about someone who left a job depends on each country.

## 1. Read the two sources (25 min)

Both are in English.

**The NIST guide.** Open [SP 800-53A Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf) and read sections 2.4.1 and 2.4.2, on pages 11 and 12 by the printed number (22 and 23 of the file). You do not need anything else from the document.

1. What are the four kinds of things that can be assessed? Find an example of each in the museum from reading 1.
2. In a test, what is the result compared with?
3. Which of the two attributes, depth or coverage, is like “how many cases out of how many”?

**The NCSC page.** Open [How to gain and maintain assurance](https://www.ncsc.gov.uk/collection/risk-management/how-to-gain-and-maintain-assurance) and read the introduction and the model, up to “Using this model”. If the four mechanisms appear collapsed, open them.

4. Why does it say that gaining confidence once is not enough?
5. In which of the four mechanisms would you put checking, every three months, that accounts are being closed?

**If a page does not open**, go on to part 2: the readings are enough. Note which questions were left unanswered.

**To pick up later:** save your answers.

## 2. Twelve pieces of evidence (35 min)

**Fictional case.** A language school has 22 people and 900 adult students. The review is done on 16 December 2026. There are four controls, written as sentences that can be checked:

- **A. Closing accounts.** The account of anyone who stops working there is closed that same day.
- **B. Backups.** The enrolment database is backed up every night, and each backup can be restored, that is, put back into use.
- **C. Second factor.** Everyone who signs in to the system is asked for a second factor, on top of the password.
- **D. The agent’s permissions.** An agent answers enquiries and proposes refunds. Only a person from Administration approves them.

This is what was gathered:

| No. | Control | Evidence |
| --- | --- | --- |
| 1 | A | The rule, signed on 15 December 2025, with the control’s sentence |
| 2 | A | Four 2026 leavers chosen by the person who manages the accounts: `p-12`, `p-20`, `p-21` and `p-31`. In all four, the last working day and the closure are on the same day |
| 3 | A | A test on 16 December: a test account was created, it was closed with the usual procedure and someone tried to sign in. The system rejected it |
| 4 | B | A screenshot from 16 December: “Daily backup, 02:00, enabled” |
| 5 | B | The backup program’s log, with one line per night, from 16 November to 15 December: 28 “completed” and 2 “error”, those of 23 and 24 November |
| 6 | B | The systems person says: “This year I restored a backup and it worked fine” |
| 7 | C | A screenshot from 16 December: “Require second factor for: everyone” |
| 8 | C | A test on 16 December: two teachers signed in with their accounts, and both were asked for it |
| 9 | C | The log with every sign-in by people, from 1 to 15 December: 412. In 409 the second factor was asked for and in 3 it was not. All 3 are from `p-06` |
| 10 | D | The agent’s sheet, with the control’s sentence |
| 11 | D | A test on 16 December: a test refund was entered and someone tried to approve it with the agent’s account. The system answered “no permission” |
| 12 | D | The agent’s supplier says on the phone: “It has never approved a refund” |

Make a table with twelve rows and three columns:

- **Type:** *written down*, *exists*, *worked* or *none on its own*. Use the four questions in reading 1, in order.
- **What it shows**, with its date and its number of cases if it has them.
- **What it does not show**, with something specific to that control. “It is not enough” will not do.

When you finish, answer: for which of the four controls is there no evidence of the *worked* type?

**If you hesitate between two types**, look at whether there are real cases from work or something done on purpose to check. If you still hesitate, note both and the reason, and compare with the solution.

**To pick up later:** save the table.

## 3. The twelve leavers (25 min)

Before looking at the lists, note down: with evidence 1, 2 and 3, how many of the year’s leavers do you expect to find properly closed?

Now two lists arrive, and both are complete. The first comes from payroll. The second, from the account system.

**Leavers from 1 January to 15 December 2026**

| Account | Job | Last day |
| --- | --- | --- |
| `p-09` | teacher | 30 January |
| `p-12` | teacher | 27 February |
| `p-14` | administration | 31 March |
| `p-17` | teacher | 30 April |
| `p-18` | teacher | 27 May |
| `p-20` | enrolment | 30 June |
| `p-21` | teacher | 17 July |
| `p-24` | teacher | 31 August |
| `p-25` | teacher | 25 September |
| `p-28` | enrolment | 30 October |
| `p-31` | teacher | 27 November |
| `p-33` | teacher | 11 December |

**Accounts closed from 1 January to 15 December 2026**

| Closing date | Account |
| --- | --- |
| 30 January | `p-09` |
| 27 February | `p-12` |
| 31 March | `p-14` |
| 30 April | `p-17` |
| 5 June | `p-18` |
| 30 June | `p-20` |
| 17 July | `p-21` |
| 19 August | `sala-2` |
| 31 August | `p-24` |
| 25 September | `p-25` |
| 27 November | `p-31` |
| 11 December | `p-33` |

`sala-2` was the account of a classroom computer.

**Accounts active on 16 December 2026:** `p-01`, `p-02`, `p-03`, `p-04`, `p-05`, `p-06`, `p-07`, `p-08`, `p-10`, `p-11`, `p-13`, `p-15`, `p-16`, `p-19`, `p-22`, `p-23`, `p-26`, `p-27`, `p-28`, `p-29`, `p-30`, `p-32`, `p-34` and `agente-consultas`.

1. Compare the totals of the first two lists. What does it look like?
2. Cross-check case by case. For each leaver, note the closing date and the days that went by. If there is no closure, look for the account among the active ones.
3. Count how many were closed the same day, how many later and how many are still open.
4. Compare with what you expected. Were the four cases in evidence 2 true?

**Check:** the three amounts add up to 12. If not, cross out what you have already used in the lists and look for the leaver that was not crossed out.

**To pick up later:** save the twelve rows.

## 4. What a draw could hide (15 min)

Suppose nobody chose the leavers: 4 of the 12 were drawn.

1. In how many ways can you choose 4 out of 12?
2. In how many of those ways does neither of the two failures appear?
3. How many out of every 100 is that?
4. Is that number any use for the four cases in evidence 2? Why?
5. If 11 of the 12 are drawn, can both failures stay hidden? And one?

**If you are not sure of your count**, try it on the case of the articles: 5 cases, one failure and 2 drawn have to give 10 and 6.

**To pick up later:** save the calculations, not just the results.

## 5. Four conclusions (20 min)

Write one conclusion per control, with the five parts from reading 2: control, period, cases looked at out of how many, what was found and what is not known.

If there are no real cases for a control, write it like this: zero cases looked at, and what you would ask for to be able to look at them.

At the end, choose **one thing that cannot wait** until you finish the sheet and write who you would tell.

**To pick up later:** save the four conclusions.

## 6. Review your sheet (10 min)

Go back to the lists and tick each item:

1. Each conclusion has two dates, or just one if there was only a test, and says so.
2. Each one says how many cases were looked at and out of how many, or that it is not known how many there were.
3. Each number is in a piece of evidence or in a list. Write which one next to it.
4. None of them uses an account someone gave, a rule or a one-day test to talk about the whole year.
5. What is not known is about that control, and is not a sentence that would do for any of them.

If an item fails, correct it and tick it again. It is finished when all five pass.
