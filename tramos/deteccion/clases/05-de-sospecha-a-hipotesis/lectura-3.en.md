---
original: 337cc6a2b094
---
# What doesn’t fit and what isn’t proven (10 min)

## Looking for what has no match

Many hypotheses have the same form: “it did something **outside** what it was supposed to”. There’s a list of what it was supposed to do (shifts, tasks, known destinations) and another of what happened. The rows of interest are the ones in the second that don’t fit the first.

In SQL you do it with a `LEFT JOIN`, which keeps every row of the first table. The ones that found no match are left with `NULL` in the other table’s columns, and that’s how you pick them out. Here `movimientos` holds the movements and `turnos`, the shifts, from `desde` (start) to `hasta` (end):

```sql
SELECT m.id, m.hora
FROM movimientos AS m
LEFT JOIN turnos AS t
  ON t.cuenta = m.actor AND m.hora >= t.desde AND m.hora < t.hasta
WHERE m.actor = 'nadia' AND t.cuenta IS NULL;
```

In the club, it returns only `control.log:77`.

- **What makes them fit goes in the `ON`**, in full: the account **and** the time. If a condition is missing, something unrelated fits by chance and doesn’t come out.
- **`>=` and `<`:** in this stage, the start (`desde`) is included and the end (`hasta`) is not. A shift until 24:00 doesn’t include 00:00:00 of the next day. The times are all written the same way and in UTC, so they can be compared as text.
- **`LIKE`** compares with a pattern, where `%` stands for any text. `'socios/118' LIKE 'socios/%'` is true.

## What a row says

The row `control.log:77` proves that the account `nadia` moved the telescope on Saturday at 01:30, outside its shifts. It doesn’t prove:

- **who it was.** It names an account. It could have been Nadia, someone who knows her password or a program that has it saved;
- **what for**, or whether it did any harm;
- **that it’s the only one.** It holds for that week and that log.

The suspicion was “someone is using my account”. What appeared is **compatible** with that, and Nadia still has to be asked. A hypothesis is useful all the same: it turned “I think” into a time and a row to ask about.

With an **AI agent** it’s the same. If its account touched something that wasn’t in the task, it could have been the agent drifting off the task, a text it read that gave it an order, or someone else with its permission. The database row shows the account, and telling the three apart takes more than that.

## Changing the hypothesis after looking

You can, and sometimes you should: the data shows something you hadn’t thought of. What you can’t do is act as if you had said it beforehand. You keep the first version, write the new one and note what changed it. Otherwise, you’ll always have been right.

## A search isn’t a rule

The British cybersecurity centre, the NCSC, distinguishes two jobs. A **detection rule** runs by itself and raises an alert when it sees something people already knew how to describe. In **threat hunting**, a person who knows the techniques goes through the data to find what the defences let through. Today is the second one. If a hypothesis is worth it, it can later become a rule.

## To decide without help

**Fictional case.** A music school suspects that someone is downloading sheet music with the account of Quiroga, a teacher who is travelling. The server records downloads, with account and time, and doesn’t record when sheet music is opened on screen. There is a log from 1 to 10 June, with no gaps, and the trip is from 5 to 15 June.

On your sheet, write the hypothesis with its four pieces, what you would see if it weren’t true and which part of the suspicion can’t be answered with that log. You’ll compare in the check.

## To take with you

- First you write what you would see if the suspicion were true and what you would see if it weren’t. Then you search.
- Zero rows is an answer only if the source records that action, was complete and the query knows how to find it.
- Every “it does not appear” says where and between which dates.
- A row shows an account and a time. Who it was and what for have to be proven separately.

> **Source:** the difference between the rule and the search, from “Custom detection use-cases” and “Threat hunting”, in [Detection approaches](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-approaches), from the United Kingdom’s National Cyber Security Centre, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrase. The cases and the query are our own.
