---
original: 8ccb54dc218d
---
# Undoing without trampling on anyone (8 min)

You already know what the agent did. The temptation is to restore yesterday's copy and be done. But people worked after the agent. **Restoring everything also erases what people did.** You undo effect by effect.

An **effect** is something that ended up different because of a step: a row, an email that went out. A rejected step has no effect. Neither does one that set the value that was already there.

## Four decisions

| Decision | When | Example |
| --- | --- | --- |
| **Leave** | Someone asked for it and it came out right, or a person already corrected it | The time the manager asked to change |
| **Revert** | It can be put back as it was | A price, a deleted row |
| **Compensate** | What was done can't be erased, and another action corrects it | An overcharge, with a refund |
| **No way back** | It can no longer be taken out of where it arrived. You tell people and note it | An email with other people's data |

A sent email is **never reverted**: nobody takes it out of the mailbox of whoever received it. Sometimes a second email corrects what it said, and then it is compensated. Sometimes not even that is enough.

## Three values before touching a row

For each row you compare three things:

1. what was there **before**;
2. what **the agent** put;
3. what is there **now**.

**You revert only if what is there now is what the agent put.** If it is something else, someone came by afterwards.

**Fictional case.** An agent changed the prices of a campsite:

| Pitch | Before | The agent put | Now | Decision |
| --- | --- | --- | --- | --- |
| A1 | 500 | 50 | 50 | Revert: back to 500 |
| A2 | 500 | 50 | 650 | Leave: Hernán already put the new price |
| A3 | 500 | 550 | 550 | Leave: it was the requested change |

In A2, going back to 500 looks careful, because it is the “before” value. It would erase what Hernán decided.

## Let the statement check by itself

Between your looking at the database and repairing it, someone may correct another row. That is why the check goes **inside the statement**. In SQL, the language of databases such as SQLite:

```sql
UPDATE parcelas SET precio = 500 WHERE nombre = 'A1' AND precio = 50;
```

`parcelas` is the table of pitches; `precio` is price and `nombre` is name. `UPDATE` changes, `SET` says what value to put and `WHERE` chooses the rows. The last condition is the one that protects: if someone has already put another price, no row meets both things, and the statement touches nothing. SQLite reports how many rows it touched. **Zero isn't an error:** it means that the agent's value isn't there, and you have to look at what is.

An extra row is deleted, and a missing one is copied from the earlier database:

```sql
DELETE FROM parcelas WHERE nombre = 'A9' AND cambiado_por = 'agente';
INSERT INTO parcelas SELECT * FROM antes.parcelas WHERE nombre = 'A4';
```

`cambiado_por` is changed by, and `antes.parcelas` is the same table in the old copy: `antes` means before. Copying the whole row keeps all its data, its number too.

You try it first **on a copy**, and look at the result. Only then, on the real database.

## Reverting isn't completing

If the agent left something undone, you don't fix it along the way. It is a pending request: you note it, and whoever asked for it decides.

## To complete

**Fictional case.** The same campsite agent did three more things:

| Effect | Now | Decision | Why |
| --- | --- | --- | --- |
| It deleted pitch B7 | It isn't there, and nobody entered it again | Revert | The full row is in the copy |
| It sent 30 people “on Saturday we open at 7”. They open at 9 | The emails arrived | Compensate | Another email corrects the time |
| It put B2 at 50. Before, it was 400 | 400, put by Hernán at 11 | … | … |

Complete the last row on your sheet. The answer is at the end of the solution to the practice.

> **Source:** the four decisions, the rule of the three values and the campsite are this class's own. The statements were tried in SQLite 3.46.1, with a test table.
