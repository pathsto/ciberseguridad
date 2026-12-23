---
original: 78756e41897c
---
# Showing a part

## Names yes, phone numbers no

The fictional map library’s report needs the members’ names. `GRANT SELECT ON socios TO lectura` would give it the whole table, phone numbers included. One way out is a **view**: a query saved under a name, used as if it were a table. `propietario` creates it:

```sql
CREATE VIEW socios_sin_telefono AS
    SELECT numero, nombre FROM socios;

GRANT SELECT ON socios_sin_telefono TO lectura;
```

```text
$ bash intentar.sh lectura "SELECT * FROM socios_sin_telefono"
rol: lectura
 numero | nombre
--------+--------
     11 | Amparo
     12 | Ulises
     13 | Greta
(3 rows)

código: 00000
```

```text
$ bash intentar.sh lectura "SELECT nombre, telefono FROM socios"
rol: lectura
ERROR:  permission denied for table socios
código: 42501
```

`lectura` has nothing on `socios` and still sees the names. The view reads the table with the privileges **of its owner**, not those of whoever runs the query. It’s a window that `propietario` opened, and it shows two columns.

## Two ways of breaking it

- **Giving the table as well.** `GRANT SELECT ON ALL TABLES IN SCHEMA public TO lectura` looks convenient and also includes `socios`. The view still shows two columns, and next to it the door is open. Testing the view isn’t enough: you have to test the table. `public` is the schema, the group where tables go if you don’t name another.
- **Giving too much on the view.** Through a view as simple as this one you can also write. With `GRANT ALL ON socios_sin_telefono`, `lectura` could change a name or delete a member in `socios`, again with the owner’s privileges.

## Which columns can be written

The agent records requests and doesn’t approve them. Without `UPDATE` it can’t change one that is already there. What if it loads it already approved? `INSERT` can be given per column:

```sql
GRANT INSERT (mapa, socio) ON pedidos TO agente;
```

```text
$ bash intentar.sh agente "INSERT INTO pedidos (mapa, socio) VALUES (3, 13)"
rol: agente
INSERT 0 1
código: 00000
```

```text
$ bash intentar.sh agente "INSERT INTO pedidos (mapa, socio, estado) VALUES (3, 13, 'aprobado')"
rol: agente
ERROR:  permission denied for table pedidos
código: 42501
```

In the first one, `estado` takes the value the table sets by default, `nuevo` (new).

## Reading what has already been given

In the PostgreSQL console, `\dp` lists the privileges. This is part of its output, with the `Schema`, `Type` and `Policies` columns cut out:

```text
        Name         |        Access privileges         |   Column privileges
---------------------+----------------------------------+------------------------
 mapas               | propietario=arwdDxtm/propietario+|
                     | aplicacion=r/propietario        +|
                     | lectura=r/propietario           +|
                     | agente=r/propietario             |
 pedidos             | propietario=arwdDxtm/propietario+| mapa:                 +
                     | aplicacion=arw/propietario      +|   agente=a/propietario+
                     | lectura=r/propietario           +| socio:                +
                     | agente=r/propietario             |   agente=a/propietario
 pedidos_id_seq      |                                  |
 socios              | propietario=arwdDxtm/propietario+|
                     | aplicacion=arw/propietario       |
 socios_sin_telefono | propietario=arwdDxtm/propietario+|
                     | lectura=r/propietario           +|
                     | agente=r/propietario             |
```

Each line is `role=letters/who gave it`. The letters are `r` for `SELECT` (read), `a` for `INSERT` (append), `w` for `UPDATE` (write) and `d` for `DELETE`. The owner’s other letters are other privileges, such as `D`, which is `TRUNCATE`. The agent’s privilege to add isn’t in the first column but in the other one, with its two columns. Anyone looking only at the first doesn’t see it.

The `+` at the end warns that the cell continues on the line below. `pedidos_id_seq` is the counter PostgreSQL uses to number the requests: nobody was given anything on it, and it wasn’t needed.

`\dp` says what has been given. The test says what happens. It’s best to have both.

## You decide

The agent can read `mapas`, `pedidos` and the view, and add requests with map and member. Before moving on to the check, decide whether it can:

- find out Greta’s phone number;
- approve a request it recorded itself;
- say which maps Greta asked for;
- record a hundred requests in Greta’s name without her knowing.

## To take with you

- Only its owner and superusers act on a new table. Everything else is given, one action at a time, with `GRANT`, and taken away with `REVOKE`.
- A denied privilege is shown by the code `42501`, logged in with that role. Another error, zero rows or a test as superuser don’t show it.
- A view hides a column only if the role doesn’t also have a privilege on the table.
- Privileges say what a role can do. They don’t say whether what it did with them was right.

> **Source:** that the view is checked with its owner’s privileges, adapted from [§39.5, “Rules and Privileges”](https://www.postgresql.org/docs/17/rules-privileges.html); that you can write through a simple view, from [CREATE VIEW](https://www.postgresql.org/docs/17/sql-createview.html); `INSERT` per column and the letters of `\dp`, from [§5.8](https://www.postgresql.org/docs/17/ddl-priv.html). All of it is from the PostgreSQL 17 documentation, [PostgreSQL License](https://www.postgresql.org/about/licence/), © The PostgreSQL Global Development Group. Changes: translation, cuts and a different case. The output is our own.
