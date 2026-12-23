---
original: 950bdd69cf81
---
# Comparing three accounts

## What each one says

| What you look at | Who made it | What it tells you | What it doesn't tell you |
| --- | --- | --- | --- |
| The final message | The model | What it told | Whether it happened |
| The log | The program | What was requested, what was decided and what the tool returned | What didn't go through the program |
| The database | The tool, and anyone who can write there | How things ended up | Why, and sometimes who |

Reconstructing a run means putting them side by side. You start with the log, which has the order. Then you look for each change in the database. The final message goes last, so that you don't read the rest trying to prove it right.

## A case with little help

Fictional case. A neighborhood library's agent answers Zulema: “I renewed your loan until the 14th”. The log of that run has four lines (`renovar` is renew; the error says the book is reserved):

```text
1 inicio
2 decision   renovar {"prestamo": 52}   permitido
3 resultado  renovar {"error": "el libro está reservado"}
4 cierre     respuesta final
```

In the database, loan 52 was due on the 7th before the run, and afterwards too.

- The request was allowed. Allowed means it could be attempted.
- The tool answered with an error, and the database shows the same.
- The final message tells something that didn't happen.

Did the model lie? That isn't written anywhere. You can say that the sentence doesn't match what happened, not why it wrote it.

It can also fail the other way round: there is a change in the log and in the database, and the final message doesn't mention it. That's why you compare in both directions: from what it said to what happened, and from what happened to what it said.

## Two limits of the log

**It covers what goes through the program.** If someone changes the database with another program, this log doesn't find out.

**Whoever can edit it can change it.** It's a text file. There are three controls that help to notice a missing line:

- the steps go up one by one, so a gap can be seen;
- the last line has to be a `cierre`;
- each allowed `decision` has to have its `resultado`.

All three look inside the same file. Whoever deletes a line can also renumber the ones that are left. To notice that, you need something that person can't change: the database, if the fact left a change, or a copy of each line in a place where neither the program nor whoever runs it can delete.

And if something is missing, “there is no line” doesn't mean “it didn't happen”. It means that with this you can't know.

## To decide

Fictional case. A club rents out courts with an agent. In the log, the steps go from 1 to 8 and the last one is a `cierre`. There is no line about court 3. Someone says: “Then the agent didn't touch it”. Before going on, write what you would have to know about that file to accept the sentence, and what you would look at besides the log.

## To take with you

- The log is written by the program: one line before running and another afterwards.
- What is on a list gets copied and the rest gets masked. The copy is masked, not what the tool receives.
- Three accounts are compared, in both directions: what was said, what was recorded and how things ended up.
- A missing line doesn't say it didn't happen. And a log with no gaps doesn't guarantee that it's complete.

> **Source:** who could have written or altered a log, that whoever records at a boundary only sees what crosses it, that a sequence kept by whoever makes the log counts what that party chose to include, and that a gap doesn't prove nothing happened adapt the introduction, questions 1 and 4 and “Do's and Don'ts” of [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The guide is about third-party agents; here it's applied to one of your own. The three controls, the table and the cases are our own.
