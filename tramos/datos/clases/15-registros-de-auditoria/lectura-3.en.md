---
original: 6a6889257750
---
# What the log doesn’t tell

## Silences

The boarding service’s log is well made: neither `app` nor `agente` can touch it. Even so, there are things it doesn’t tell:

| What happened | Is it recorded? | Why |
| --- | --- | --- |
| Someone read the phone numbers | No | The trigger fires on `INSERT`, `UPDATE` and `DELETE`. Reading is a `SELECT` |
| A change that ended in `ROLLBACK` | No | `ROLLBACK` undoes everything done since `BEGIN`, the log entry included |
| `duena` emptied the table with `TRUNCATE` | No | `TRUNCATE` removes everything at once and doesn’t fire a per-row trigger |
| `duena` switched the trigger off, changed a watering and switched it back on | No | It’s her table: she can switch it off |
| `duena` corrected a row in `cambios` | No | That one is hers too |
| Olga changed a watering from the web page | Partly | It says `app`. Ramiro comes in through the same page and is also `app` |

The `duena` rows also apply to the **superuser**, the role that administers PostgreSQL and isn’t subject to permissions. No log inside a database can stop whoever is in charge of that database.

## A missing number

In the first reading, the numbers in `cambios` jumped from 2 to 4. Did someone delete entry 3? Maybe. But there is another explanation: a change that ended in `ROLLBACK`. The entry is undone and its number isn’t used again.

**A missing number doesn’t prove that something was deleted.** And a list with no gaps doesn’t prove it is complete: with the trigger switched off, no number is used up.

## A change that doesn’t fit

There is a better signal. Look at the entries for another tree, at another time:

```text
 id |  rol   | arbol | riego_antes | riego_despues 
----+--------+-------+-------------+---------------
 14 | app    |     1 |           2 |             5
 19 | agente |     1 |           9 |             4
```

Entry 14 left it at 5 and entry 19 found it at 9. Between the two, someone changed it from 5 to 9 and the log doesn’t tell. That much is proven: there was at least one unrecorded change, or someone touched the log. What isn’t proven is who it was, or exactly when, or that they meant harm. The list does get shorter: `app` and `agente` can’t switch the trigger off or touch `cambios`.

It doesn’t work the other way round. Everything fitting doesn’t prove that nothing is missing: whoever can switch the trigger off can change a value and put it back as it was, and whoever can write to `cambios` can make it fit.

## What to do about it

- **Nobody should work as the owner role.** Programs come in with roles that can only do what they need.
- **A copy of the log out of reach of whoever administers the database.** If someone changes one, they no longer match.
- **The program should know who is who.** The database sees `app`; the web page knows whether it was Olga or Ramiro who logged in, and it’s the one that has to record it.
- **Nobody should come in with someone else’s role.** If `app` and `agente` share a password, `rol` no longer says much.
- **If you need to know what was read,** look somewhere else. The server can record the statements it receives, with the `log_statement` option, but the documentation warns that sensitive data and even passwords may end up there.

## Takeaways

- A table says how things are. A log says how they got there: when, who, which row, what was there before and what was left.
- A log is useful to the extent that whoever changes the data can’t change the log. There is always someone who can: say who it is.
- To reconstruct a value, go back from today and check that each “after” is the “before” of the next. Then compare it with something that doesn’t come from the log.
- Before concluding “it didn’t happen”, ask yourself whether it would have been recorded if it had.

> **Sources:** what fires a trigger, from [CREATE TRIGGER](https://www.postgresql.org/docs/17/sql-createtrigger.html); what the owner can do, from [Privileges](https://www.postgresql.org/docs/17/ddl-priv.html) and from “DISABLE/ENABLE TRIGGER” in [ALTER TABLE](https://www.postgresql.org/docs/17/sql-altertable.html); numbers that aren’t reused, from [Sequence Manipulation Functions](https://www.postgresql.org/docs/17/functions-sequence.html); `log_statement`, from §19.8 in [Error Reporting and Logging](https://www.postgresql.org/docs/17/runtime-config-logging.html). It is PostgreSQL 17 documentation, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: summary and our own case. Protecting the log and watching who can reach it, from “Protection” in [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation and summary.
