---
original: 92632b319195
---
# Who writes the log

## Let the database do it

The boarding service’s web page could record each change it makes. But the agent would have to do it too, and so would any new program. If just one of them forgets, an entry is missing.

PostgreSQL can record on its own, with two pieces:

- a **function**, which says what to write in `cambios`;
- a **trigger**, which says when to call it.

This is the boarding service’s trigger:

```sql
CREATE TRIGGER anotar_cambio
AFTER INSERT OR UPDATE OR DELETE ON arboles
FOR EACH ROW EXECUTE FUNCTION anotar_cambio();
```

It reads almost like a sentence: after adding, changing or deleting in `arboles`, for each row, execute the function. And this is the part of the function that deals with an `UPDATE`, cut down:

```sql
INSERT INTO public.cambios (rol, operacion, arbol, riego_antes, riego_despues)
VALUES (session_user, TG_OP, OLD.id, OLD.riego, NEW.riego);
```

`OLD` is the row as it was and `NEW`, as it ended up. `TG_OP` is the name of the operation. `public` is the **schema**, something like the folder the table is in. We’ll come back to `session_user` shortly.

## Whose permissions it writes with

In PostgreSQL, a role can only do what it was given with `GRANT`, plus what it can do with its own things. `app` can change `arboles`, and has no permission at all on `cambios`. If the function says nothing else, it runs with the permissions of whoever made the change. Let’s try it as `app` (the message is cut down):

```text
UPDATE arboles SET riego = 2 WHERE id = 3;
ERROR:  permission denied for table cambios
```

It wasn’t only the entry that failed. The change to `arboles` wasn’t kept either: the statement and its trigger happen together or not at all. The boarding service has stopped working.

**Fix 1: give `app` permission to add to `cambios`.** The `UPDATE` works. But now `app` can also do this, without touching any tree:

```sql
INSERT INTO cambios (rol, operacion, arbol, riego_antes, riego_despues, telefono_cambio)
VALUES ('agente', 'UPDATE', 3, 2, 12, false);
```

```text
 id |  rol   | operacion | arbol | riego_antes | riego_despues 
----+--------+-----------+-------+-------------+---------------
  1 | app    | UPDATE    |     3 |           3 |             2
  2 | agente | UPDATE    |     3 |           2 |            12
(2 rows)
```

Entry 1 is true: it’s the `UPDATE` from just now. Entry 2 is made up, and tree 3 is still at 2. The log blames the agent for something it didn’t do, and nothing in that row tells it from a true one.

**Fix 2: have the function run with its owner’s permissions.** That is what `SECURITY DEFINER` does. `app` still has no permissions on `cambios`: the only way it has of making a row appear is to make a change in `arboles`, and then the function writes it.

**A log works as proof to the extent that whoever changes the data can’t change the log.** That’s why this class uses the second one.

## Who is on the other side

`SECURITY DEFINER` brings a trap with it. PostgreSQL has two names for “who”:

- `current_user` is the role whose permissions apply at this moment;
- `session_user` is, normally, the role the connection was opened with.

Inside the function, `duena`’s permissions apply. If you store `current_user`, a change made by `app` ends up like this:

```text
 id |  rol  | operacion | arbol | riego_antes | riego_despues 
----+-------+-----------+-------+-------------+---------------
  1 | duena | UPDATE    |     3 |           3 |             2
(1 row)
```

Every change shows up under `duena`’s name. There is no error in sight, and the column that was supposed to say who it was is useless. The example in the documentation uses `current_user` and that is fine, because it doesn’t use `SECURITY DEFINER`. When you put the two together you have to store `session_user`.

## Two more locks

A function that runs with someone else’s permissions is delicate. In `registro.sql`, the file for the practice, there are two lines for that:

- `SET search_path = pg_catalog, pg_temp` fixes where the function looks up names, and `public.cambios` says which schema the table is in. Without those two precautions, someone could create a temporary table called `cambios` and divert what gets recorded.
- `REVOKE ALL ON FUNCTION anotar_cambio() FROM PUBLIC` takes away everyone else’s permission to use it, which PostgreSQL gives to all when it is created. Otherwise, `app` could hang it on a table of its own and fabricate entries.

> **Sources:** adapted from Example 41.4 in [Trigger Functions](https://www.postgresql.org/docs/17/plpgsql-trigger.html) and from “Writing SECURITY DEFINER Functions Safely” in [CREATE FUNCTION](https://www.postgresql.org/docs/17/sql-createfunction.html). The two names for “who”, from the note in §9.27, [System Information Functions](https://www.postgresql.org/docs/17/functions-info.html); that you can only do what you were given, from [Privileges](https://www.postgresql.org/docs/17/ddl-priv.html). It is all PostgreSQL 17 documentation, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: a different case, the earlier value and `session_user`. The output is from PostgreSQL 16, with the lab files.
