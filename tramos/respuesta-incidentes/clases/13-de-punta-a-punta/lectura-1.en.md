---
original: a6bf58089d69
---
# What comes now? (8 min)

So far, each class worked on one step: writing down, stopping, copying, changing keys. In an incident nobody tells you which comes next. Messages arrive, someone is shouting for something and there are four things to do at once.

There is no fixed order that always works. NIST arranges the outcomes in a table, and right there it says that recovery can begin **during** the response or after it. What there is are three questions to ask of each step.

## Three questions

1. **What is still happening?** If the damage grows while you talk, stopping it weighs a lot.
2. **What is lost if I wait?** A trace that goes away by itself, a task that runs at a set time, a backup that is deleted tonight. A step with a deadline doesn't compete with the others: it has its time.
3. **What does this step need to have been done already?** Some fail, or have to be repeated, if another one is missing before them.

The third is the one most often forgotten. This is what each one needs:

| To… | you first need… | because otherwise… |
| --- | --- | --- |
| Note down processes and connections | Not to have cut off or turned off | They are gone |
| Build the timeline | A copy of the disk, with its hash | Looking at the machine changes what you look at |
| Deliver a new credential | To close what would show it to the intruder | It has to be changed again |
| Resume an agent | To remove the foreign order from its memory | It follows it again |
| Restore a database | To know since when there is altered data | The damage is restored |
| Open | To close the entry point | They come back through the same place |

**It isn't a list of steps.** It says what goes before what, and leaves a lot unordered. Pausing the agent and noting a connection don't need each other: the order between those two is decided by questions 1 and 2.

## A solved case

**Fictional case.** At a chocolate shop it is 10:20. An unknown program on `caja` (till) sends the day's orders to an outside address every ten minutes: the next sending is at 10:30. At 11:00, the backup machine deletes the oldest backup to make room. Three orders have been changed, and the customers are complaining. Ulises suggests restoring right now.

| Possible step | What is still happening? | What is lost if it waits? | What does it need first? |
| --- | --- | --- | --- |
| Restore the database | The orders are still wrong | Nothing: it can be this afternoon | Knowing since when they are wrong |
| Cut off the way out of `caja` | A batch goes out every ten minutes | Another goes out at 10:30 | Noting the connection, which takes two minutes |
| Stop the deletion of backups | Nothing | At 11:00, the oldest backup | Nothing |
| Change the password of `caja` | The current one may be stolen | Nothing while `caja` is cut off | A clean machine to do it from |

The order comes out of the table:

1. **Note the connection and cut off the way out**, before 10:30.
2. **Stop the deletion**, before 11:00.
3. Copy the disk, and look for since when the orders are wrong.
4. Change the password from another machine.
5. Restore.

What Ulises asked for ended up last, and it was what made the most noise. Ulises is right that the customers are waiting. But restoring at 10:25 may pick a backup that already has the changed orders, and at 11:00 the only one that may have been fine is deleted. Meanwhile there is another way to help: call those three customers and take the order on paper.

## Every order costs something

NIST says it plainly: every response decision has a cost. Investigating more thoroughly may clash with the need to return quickly. That is why choosing isn't enough: you have to write **what is left aside and why**. Two people may choose differently between noting first and cutting first, and both may be able to support it.

Before the check, cover the text and say the three questions.

> **Source:** that every strategy has trade-offs and that investigating more may clash with returning quickly, from RS.MA-03; that recovery begins during the response or after it, from RC.RP-01, in NIST's [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), public domain in the United States. Changes: paraphrase. The three questions, the table of what goes before and the chocolate shop are our own.
