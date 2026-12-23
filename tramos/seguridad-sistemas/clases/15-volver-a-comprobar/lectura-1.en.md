---
original: f5aad239bcec
---
# What’s expected comes from a decision

## Two ways of writing the list

Fictional case. A hat factory has a server. In June it was left the way they wanted it: three people, one service and one backup a night. In December someone asks whether it’s still like that. Answering takes something to compare against: a list of how it has to be. That list is called a **baseline**.

There are two ways of making it:

- **Copying what’s there today.** It’s quick, and it has a problem: it takes everything it finds as good. If someone added an account in August, that account becomes “what’s expected”, and no review will ever show it.
- **Writing down what was decided.** You start from the decisions and only then look at the machine. The August account shows up on the first day, because nobody decided it.

The first is good for knowing **what has changed since today**. The second, for knowing **whether the machine is the way it has to be**. In this class you do the second.

## Where the decisions come from

You made many in this stage. ANSSI’s guide groups them into three principles, and each one turns into rows that can be checked:

| Principle | What it asks for | Rows that come out of it |
| --- | --- | --- |
| Minimization | Avoiding complexity that isn’t needed | Which accounts, services and tasks exist. The rest is surplus |
| Least privilege | Only the rights that are needed | What each sudo rule, each key and each service’s account can do |
| Defense in depth | Several independent barriers, which also give warning | That a key has limits **and** the account expires; that the log is kept |

The first has an advantage that shows here: the fewer the pieces, the fewer rows to review.

## A complete row

A row that’s useful for comparing has four parts:

1. **What thing.** Jacinta’s key for logging in over SSH.
2. **How it has to be.** Just one, with this fingerprint and no limits.
3. **Why.** Jacinta logs in from a single computer.
4. **What’s left open.** The comment at the end of the line.

The fourth is the one most often forgotten. Without it, every difference means asking all over again whether it matters.

## A worked case

The factory’s decision: “One backup of the hat moulds a night, between midnight and 5. Whoever maintains the machine chooses the exact time.” What do you write down?

1. **The thing** is the timer `copia-moldes.timer`: it starts another program at a set time.
2. **How it has to be:** enabled, active and with a time inside that range. Today it’s 3:00.
3. **Why:** if the disk is lost, one day’s work is lost and no more.
4. **What’s left open:** the time, within the range.

In December, the comparison shows 4:15 where it expected 3:00. There’s a difference and **no broken decision**. If it showed the timer disabled instead, there would be no backup: that one does break it.

And there’s something the row doesn’t say: whether last night’s backup can be opened. A timer that runs on time doesn’t prove the file is any good. You check that by restoring it.

Before the check, cover the screen and say from memory which four parts a row has.

> **Source:** the three principles, from §§3.1 to 3.3 of [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), by ANSSI, [Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); changes: summary and the column of rows, which is our own. The case and the four parts of a row are our own.
