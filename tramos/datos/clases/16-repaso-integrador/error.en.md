---
original: 64c84d31760c
---
# The kite report

Fictional case. A workshop makes kites and rents them out by the day. Somebody reviewed its PostgreSQL database and left a report. The data below are examples put together by hand, not a run.

The workshop gave them three rules. Each paper ticket (`boleta`) belongs to a single rental. Rentals requested by message have no ticket. A rental marked `devuelto` (returned) has a row in `devoluciones` (returns), and one marked `afuera` (out) has none.

```text
alquileres                       devoluciones
id | boleta | estado             alquiler
 1 |     71 | devuelto                  1
 2 |     72 | devuelto                  2
 3 |        | afuera                    5
 4 |     73 | devuelto                  6
 5 |        | devuelto
 6 |     74 | afuera
```

`alquileres` are the rentals, and the blank is `NULL`. The permissions of the role `agente`, according to `\dp`:

- `alquileres`: see everything, add rows with `cliente` (customer) and `barrilete` (kite), correct `estado` (status);
- `clientes` (customers): nothing;
- `devoluciones`: see.

Two attempts as the role `agente`:

```text
UPDATE alquileres SET estado = 'devuelto' WHERE id = 99
UPDATE 0
código: 00000

SELECT * FROM cliente
ERROR:  relation "cliente" does not exist
código: 42P01
```

Last night’s copy was restored into a new database and `psql` exited with code 0. There are three tables in it: `clientes`, `alquileres` and `devoluciones`. There is no more data.

**Three of the nine statements are wrong.**

For each statement, decide whether it is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that would show it. For the correct ones, write what supports them.

> **Report**
>
> 1. No ticket is on more than one rental. The two rentals without a ticket don’t break the rule.
> 2. There are four returned rentals and four returns: the third rule holds.
> 3. These two tables alone can’t settle whether the kite from rental 4 came back to the workshop.
> 4. If the agent loses permission to correct `estado`, it has to be able to go on adding rentals.
> 5. The agent can’t mark a rental as returned: it tried, and no row changed.
> 6. The second attempt doesn’t test whether the agent sees the customers. That it doesn’t is supported by `\dp`.
> 7. The restore exited with code 0, so the copy has all the tables in the database.
> 8. A `UNIQUE (boleta)` rule could be added today without deleting anything, and rentals without a ticket would still go in.
> 9. That the agent can correct `estado` doesn’t show that it was the one who changed rental 4.

The workshop is going to repair its database with this report: whatever you don’t correct, they’ll believe.
