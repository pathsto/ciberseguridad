---
original: a9d6f9a36985
---
# Repairing without breaking something else

**The gaps from the last reading:** `LEFT` and `c.nombre IS NULL`. It’s worth running because SQLite only enforces the foreign key on connections that switch it on.

## Two repairs that silence the same alarm

Still in the fictional salt works. Sale 6 says `pagada` and has no payment. There are two ways to make the query stop showing it:

- record the missing payment;
- set the sale back to `pendiente`.

Either way the query comes back empty. **Only one tells what happened.** The other leaves the database tidy and false, and wipes the clue on top of that.

The two tables can’t settle it: they contradict each other, and neither counts for more because it came first. You need something from outside. At the salt works they look at the cash book, and there are Elvio’s 50. The payment is what’s missing.

## A repair written before doing it

| What | Before | What I expect after |
| --- | --- | --- |
| The missing row | `cobros` has 3 rows | 4 rows; the new one is (6, 50) |
| Rule 2 | the query shows sale 6 | it shows nothing |
| What I don’t touch | 6 sales | the same 6, unchanged |

Writing it first is how you notice. If there are 5 payments afterwards, something went wrong even though the rule holds.

The change goes in a transaction, with `RETURNING` to see what was touched. If anything surprises you, undo it.

## The missing rule

You fix the repeated delivery note by deleting a row. Which one? Row 2 has its payment and row 5 doesn’t. If you delete row 2, you leave a payment for a sale that doesn’t exist.

That puts the database right for today. To keep it from happening again, the database has to enforce the rule, and the **order** matters: while two rows have delivery note 802, a `UNIQUE` rule on that column can’t be added. The database refuses it. First you clean up and then you add the rule, all in the same transaction.

Rule 2 is different. “A paid sale has its payment” talks about two tables, and none of the constraints you’ve seen can express it. The program looks after it, if it makes both changes together, and so does your query, if somebody runs it.

## What worked has to keep working

You test a repair with three questions:

1. **Is the fault gone?** The rule’s query returns nothing.
2. **Can it get in again?** Try to enter it once more, in a copy. The database has to refuse it.
3. **Is the rest the same?** Do what people do every day, before and after. The result has to match.

The third is the one people skip most. Imagine that somebody, to stop the repeated delivery note, adds `UNIQUE (cliente, bolsas)`. With row 5 already gone, the database accepts it without complaint. Tomorrow Nerea buys 10 bags again and the counter can’t enter the sale.

## Fill in the gaps

The salt works added `UNIQUE (remito)`. Sales made at the farm gate get no delivery note: they are left with `NULL`. Complete the second column:

| Test, in a copy | What I expect |
| --- | --- |
| Enter another sale with delivery note 804 | … |
| Enter a sale to Nerea, of 10 bags, with delivery note 806 | … |
| Enter two sales without a delivery note | … |

> **Source:** reviews classes 6, 8 and 9 of this stage, where the sources of each idea are. The case and the tables are our own. That the database refuses the rule while there are repeats is checked in the class’s lab, in SQLite and in PostgreSQL.
