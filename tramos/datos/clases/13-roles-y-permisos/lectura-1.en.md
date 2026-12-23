---
original: 25bd568dea04
---
# What isn’t given can’t be done

## Four ways of using the same database

Fictional case. A map library lends maps the way other libraries lend books. This one keeps its data in a **database** with three **tables**. A table is a list with fixed columns, where each row states a fact:

| Table | Columns | One row |
| --- | --- | --- |
| `mapas` (maps) | `id`, `titulo`, `escala` | 1, Laguna Honda, 1:50000 |
| `socios` (members) | `numero`, `nombre`, `telefono` | 11, Amparo, 555-0141 |
| `pedidos` (requests) | `id`, `mapa`, `socio`, `estado` | 2, 2, 12, nuevo |

Four use it: whoever built the tables, the front desk program, a monthly report and an AI agent that answers questions and records requests. If all four log in with the same account, the agent can see the phone numbers and approve requests, even if nobody asked it to.

In SQLite, a database is a file: whoever can open it reads all of it. **PostgreSQL**, by contrast, is a program that keeps running and handles connections. Each connection logs in with a **role**, a name the server uses to decide what it allows. The map library has four: `propietario` (owner), `aplicacion` (application), `lectura` (read-only) and `agente` (agent).

## The same request, with two roles

`SELECT titulo FROM mapas` asks to see one column of a table. In the lab, `intentar.sh` logs in with the role you tell it, sends the statement and shows the reply. Nobody has given any privilege yet:

```text
$ bash intentar.sh propietario "SELECT titulo FROM mapas"
rol: propietario
     titulo
----------------
 Laguna Honda
 Paso del Zorro
 Sierra Baja
(3 rows)

código: 00000
```

```text
$ bash intentar.sh lectura "SELECT titulo FROM mapas"
rol: lectura
ERROR:  permission denied for table mapas
código: 42501
```

`lectura` exists, logged in with its password and can’t read. Nobody had to forbid it: **only its owner, which is the role that created it, and superusers can act on a new table**. Anyone else needs to be given access. A superuser is a role that bypasses these checks; you’ll see it in the second reading.

## Three parts of a privilege

The owner gives a **privilege** with `GRANT`:

```sql
GRANT SELECT ON mapas TO lectura;
```

It says which action, on which table and to which role. The four actions you’ll use most are:

| Privilege | Allows |
| --- | --- |
| `SELECT` | reading rows |
| `INSERT` | adding rows |
| `UPDATE` | changing rows that are already there |
| `DELETE` | deleting rows |

Each one is separate: being able to change doesn’t include being able to delete. Two details bring surprises:

- **Changing “row 2” is also reading.** `UPDATE pedidos SET estado = 'aprobado' WHERE id = 2` has to look at the `id` column to find it. Without `SELECT`, it fails even if the role has `UPDATE`.
- **`GRANT` adds.** Giving only `SELECT` today doesn’t shrink what was given yesterday. To take away there is `REVOKE`: `REVOKE UPDATE ON pedidos FROM agente;`.

## From a need to a privilege

The front desk program “shows the requests, adds new ones and changes their status; it doesn’t delete any”. Step by step:

1. **Who:** the program logs in as `aplicacion`.
2. **On what:** the `pedidos` table.
3. **Which actions each verb asks for:** showing is `SELECT`; adding, `INSERT`; changing, `UPDATE`, which also uses the `SELECT` to find the row.
4. **What stays out:** `DELETE`, because nobody needs it.

```sql
GRANT SELECT, INSERT, UPDATE ON pedidos TO aplicacion;
```

`GRANT ALL` would be shorter, and would also give `DELETE` and `TRUNCATE`, which empties the whole table. Nor is it a good idea for the program to log in as `propietario`. Dropping the table itself, or changing its columns, isn’t a privilege given on its own: it comes with being the owner.

> **Source:** who can use a new object, what each privilege allows and what is reserved to the owner, adapted from [§5.8, “Privileges”](https://www.postgresql.org/docs/17/ddl-priv.html), in the PostgreSQL 17 documentation, [PostgreSQL License](https://www.postgresql.org/about/licence/), © The PostgreSQL Global Development Group. Changes: translation, cuts and a different case. That SQLite has only the file’s permissions, from [SQL Features That SQLite Does Not Implement](https://www.sqlite.org/omitted.html), public domain. The case and the output are our own.
