---
original: ce217c5c7cf1
---

# Data and databases assessment

The pieces to check on your own what you learned in the stage's sixteen classes. None requires a paid service or another person. They follow the guide's validation kit: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who marks it |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 76 true or false statements, with “I don't know” as an option. Each attempt draws 32, 4 from each criterion. It measures whether you recognize an idea, not whether you can use it. | The site, on its own |
| [`casos.md`](casos.md) | Two new cases, each with a variant for another day. Something went wrong in a small database, there are prepared tables, privileges and logs, and several people propose fixes. Six questions per case and two short ones from earlier stages. At the end, a fact to check your prediction. | You, with the checklist |
| [`lista.md`](lista.md) | The rubric as boxes you can observe. Each box is ticked only if you copy next to it the sentence, calculation or statement of yours that shows it. | You |
| [`examinador.md`](examinador.md) | **Optional.** A text to paste into the chat of your own AI assistant; it is written so that a free one is enough. It gives you an oral exam with a new case, asks follow-up questions and gives you feedback quoting you. It does not decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.en.md`](validar-proyecto.en.md) | A text for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

**The assessment is done on paper.** The tables, logs and outputs were put together for the case, do not come from a server we used, and say so. You do not need to install PostgreSQL or log in to a database. The project does ask for a virtual machine of your own.

## What it covers and what you validate separately

It covers classes 1 to 16.

**Nobody else has to pass you.** The rule further down says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** the database of a fictional organization that lends equipment, built with scripts, with its roles, its change log, its restored backup and its report. You validate it with [`validar-proyecto.en.md`](validar-proyecto.en.md), and you decide whether it is done. It is not part of the rule.
- **The final assessment, without help:** three out of six tasks, chosen with a die, on a restored copy of your project's database. The cases in this kit ask for those six tasks on paper and with someone else's data, so they help you arrive prepared. Doing them on your own database shows what paper cannot: that your statements work.
- **The challenges:** the stage has three. They are on the site and are optional. They do not hold back “passed for you” or anything that comes next.

## The criteria

The true or false test has **eight criteria**, so the result tells you what to review:

| Criterion | Prefix | Classes |
|---|---|---|
| Tables, keys and queries | `vf-cla` | 1, 2 and 3 |
| Missing data and joins | `vf-uni` | 3 and 4 |
| Summarizing and changing data | `vf-cam` | 5, 6, 12 and 14 |
| Design and constraints | `vf-dis` | 3, 7, 8, 12 and 14 |
| Transactions and two sessions | `vf-tra` | 9, 10, 12 and 14 |
| Indexes and programs | `vf-pro` | 11 and 12 |
| Privileges and backups | `vf-per` | 13 and 14 |
| Logs and repairs | `vf-reg` | 3, 14, 15 and 16 |

The checklist and the cases use **six criteria**, all of them **essential**. They do not go by class, because when something fails nobody tells you which class it belongs to:

1. Query without losing or repeating rows.
2. Write a rule and test it.
3. All or nothing.
4. Reconstruct a change from the log.
5. Take a privilege away and say what changes.
6. Recover from a backup.

## In what order

1. **Retrieve.** Take the true or false test until you pass it, with at least a day between one attempt and the next. If a criterion is flagged for review, review those classes before going on.
2. **New case.** Solve a case from [`casos.md`](casos.md) without notes and keep what you wrote. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** Read “To compare” and tick the [checklist](lista.md). A box counts only with your own sentence copied next to it. Then compare what you ticked with the confidence you had written down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a fresh checklist.
5. **If something stayed at “not yet”.** Review the classes the checklist names and try the other case, the examiner, or a new case you ask your assistant for.

The examiner is there to practise more and to get follow-up questions, but it does not replace the checklist or decide anything.

## When the sixteen classes count as passed for you

When both things hold at the same time:

- **All six criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true or false test passed** (26 points or more out of 32, and at least 2 in each criterion), separately. The minimum per criterion is not redundant: the cases do not ask you to split a spreadsheet into tables, choose an index, pass parameters from a program or build a `DELETE` from a `SELECT`. Of that, what is taught in the classes this stage asks you to do is checked only by the test.

There is no averaging: a criterion at “not yet” is not offset by another at “outstanding” or by a good score on the test. The examiner's feedback does not count for this rule, either for or against.

**The thresholds are design decisions, not research results.** They are the 26 points out of 32 (81 %, the same as in Data networks), the minimum of 2 per criterion, the 4 statements per criterion and the one-day wait. They will be adjusted when there is data from the people taking the stage.

## The true or false test

**What it measures.** Whether you recognize, in a short situation, which rows a query gives, what a rule lets through or what an output falls short of proving. It does not measure whether you can solve a new case: that is what the cases and the checklist are for. That is why it is not enough on its own.

**What an attempt looks like.**

- 32 statements are drawn from the bank: 4 from each criterion, in shuffled order. The criterion comes from the id (`vf-cla-…`, `vf-uni-…` and so on).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **26 points or more out of 32** and **at least 2 points in each criterion**. A criterion with fewer than 2 points is flagged for review and the attempt does not pass, even if the total is enough.
- The 26 are points, not correct answers: each wrong answer takes one away. For example, 26 correct and 6 “I don't know” reach the total, and so do 27 correct, 1 wrong and 4 “I don't know”. If you answer all 32, you need 29 correct: with 28 correct and 4 wrong you score 24. In each criterion, the 2 points are met with 3 correct and 1 wrong, or with 2 correct and 2 “I don't know”.
- When the attempt closes, the score per criterion is shown, along with each statement and its answer. The explanation appears for the ones you got wrong or left at “I don't know”, and names the class to review.
- If you do not pass, review and try again with a new draw. **Wait at least a day before another attempt.** Each criterion has between 8 and 12 statements and 4 are drawn: on the second attempt you have already seen, on average, between 33 % and 50 % of the ones you get, and on the third, between 56 % and 75 %. If you're doing only the essential classes, the test asks only about classes 2, 3, 4, 5, 12, 14 and 15, and there are between 6 and 8 statements per criterion: on the second attempt you have already seen, on average, between 50 % and 67 % of the ones you get, and on the third, between 75 % and 89 %. That is why it is better to wait more than a day. If you try again straight away, you may pass by remembering what you saw.

**Is it better to guess or to say “I don't know”?** A correct answer adds 1, a wrong one takes away 1 and “I don't know” adds 0. Guessing adds 0 on average.

- **If you know 26 or more, and at least 2 in each criterion, it pays to say “I don't know” for the rest:** you are sure to pass. Guessing can make you fail. For example, you know 30 and the 2 you are missing are in the same criterion: if you get both wrong, you score 28, but that criterion ends up at 0 and you do not pass.
- **If you are missing either of those two things, you do not pass with “I don't know”.** By guessing you may pass by luck, at most half the time. That result does not say you know the subject. “I don't know” shows you what to review before another attempt.

This is the probability of passing, with the minimum per criterion included, if you guess all the ones you do not know:

| You know | Probability of passing by guessing the rest |
|---|---|
| 0 | 1 in a million |
| 20 | between 3 % and 6 % |
| 22 | between 7 % and 15 % |
| 24 | between 10 % and 36 % |
| 25 | between 16 % and 50 % |
| 26 | between 23 % and 66 % |
| 28 | between 31 % and 94 % |
| 30 | between 75 % and 100 % |

The lowest number applies when the ones you do not know are gathered in as few criteria as possible. The highest, when they are spread as evenly as possible across the eight. The calculations assume that each guessed statement comes out right half the time and that you get none of the ones you know wrong. The values are rounded.

**How the bank is written.**

- 38 true statements and 38 false ones: in each criterion, half and half or one apart.
- True and false statements are of similar length. None depends on a word like “always” or “never”, and there are true ones that say “proves”, “shows” or “enough”, and false ones that say “may” or “not enough”, so that they cannot be answered by their form.
- The bank does not use the situations in [`casos.md`](casos.md).
- Several statements take up an idea from the classes with different data: having done the self-assessments helps, and remembering their answers is not enough.
- The situations are fictional. What they state comes from the stage's classes and their sources.

## Sources

All of them are linked and explained in our own words; no text was copied from any.

**For the cases.** The tables, logs and outputs are our own. How PostgreSQL behaves comes from the documentation for version 17, except where stated:

- That a role adds up its own privileges, those of the roles it belongs to and those of `PUBLIC`, and that taking away one column does not shrink a privilege granted on the whole table: [REVOKE](https://www.postgresql.org/docs/17/sql-revoke.html). How privileges are read: [§5.8](https://www.postgresql.org/docs/17/ddl-priv.html). That an `UPDATE` needs to read the columns in its condition: [UPDATE](https://www.postgresql.org/docs/17/sql-update.html).
- That a `CHECK` lets a row through when it gives null and is not made to look at other rows, and that `UNIQUE` does not take two nulls as equal: [§5.5](https://www.postgresql.org/docs/17/ddl-constraints.html).
- That an error leaves the transaction aborted: [§3.4](https://www.postgresql.org/docs/17/tutorial-transactions.html). That a `COMMIT` in that state replies `ROLLBACK`: [`utility.c`](https://github.com/postgres/postgres/blob/REL_17_STABLE/src/backend/tcop/utility.c), from the PostgreSQL 17 source code.
- That a second `UPDATE` waits and evaluates its condition again: [§13.2.1](https://www.postgresql.org/docs/17/transaction-iso.html).
- That a sequence number does not go back with a `ROLLBACK`: [§9.17](https://www.postgresql.org/docs/17/functions-sequence.html). The difference between `current_user` and `session_user`: [§9.27](https://www.postgresql.org/docs/17/functions-info.html).
- That `psql` goes on after an error and ends with 0 unless `ON_ERROR_STOP` is requested: [psql](https://www.postgresql.org/docs/17/app-psql.html). That `pg_dump` does not copy the roles: [§25.1](https://www.postgresql.org/docs/17/backup-dump.html).
- Copying a single table with `-t`: [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html). The codes `42501` and `23505`: [appendix A](https://www.postgresql.org/docs/17/errcodes-appendix.html).

**For the way of assessing.** For these papers we read the abstract, not the full text:

- Taking points away for wrong answers can make a true or false test more reliable, because it discourages guessing and penalizes what people wrongly believe they know: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). There is no agreement: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), considers it inappropriate for most classroom testing. Here it is used so that “I don't know” is a useful answer.
- Marking yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). Peer assessment improved performance compared with no assessment, and no significant difference was found compared with self-assessment. That does not prove they are equivalent.
- Moving on by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). They found better exam results, and also that self-paced programs often reduce how many people finish. It does not prove the threshold on this page.
- A general assistant can improve practice and worsen what is done later without help: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). That is why the examiner is optional and does not decide.
