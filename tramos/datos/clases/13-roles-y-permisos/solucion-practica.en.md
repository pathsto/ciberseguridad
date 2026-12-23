---
original: d3327af581e8
---
# A reference solution

The output is from PostgreSQL 17, installed with `apt` on Debian 13. In another version, `\dp` may show a letter more or less in the owner’s lines.

## 1. Read “Privileges”

1. The owner and superusers: “the initial state is that only the owner (or a superuser) can do anything with the object”.
2. Modifying or destroying the object: “The right to modify or destroy an object is inherent in being the object's owner, and cannot be granted or revoked in itself”.
3. Because it has to look at columns to know which rows to change or to work out the new value: “it must reference table columns to determine which rows to update, and/or to compute new values for columns”.
4. `SELECT`, `INSERT` and `UPDATE` can. Of `INSERT` it says: “Can be granted on specific column(s), in which case only those columns may be assigned to in the INSERT command”. `DELETE` can’t: the whole row is deleted.
5. On a table, nothing. On a database, yes: `CONNECT` and `TEMPORARY`, that is, logging in and creating temporary tables. That’s why `roles.sql` has a `REVOKE ALL ON DATABASE mapoteca FROM PUBLIC`.

## 2. Who needs what

| | `mapas` | `socios` | `socios_sin_telefono` | `pedidos` |
| --- | --- | --- | --- | --- |
| `propietario` | all | all | all | all |
| `aplicacion` | read | read, add, change | nothing | read, add, change |
| `lectura` | read | nothing | read | read |
| `agente` | read | nothing | read | read, add only with `mapa` and `socio` |

The most debatable cell is the last one. “Records requests” sounds like plain `INSERT`, and with that it could record one already approved. The rule says “either when recording them or afterwards”: the second part is met by not giving `UPDATE`, and the first, by giving `INSERT` per column.

Eight possible attempts:

| Role | Statement | I expect |
| --- | --- | --- |
| `aplicacion` | `UPDATE pedidos SET estado = 'aprobado' WHERE id = 2` | `00000` |
| `lectura` | `SELECT * FROM socios_sin_telefono` | `00000` |
| `agente` | `INSERT INTO pedidos (mapa, socio) VALUES (3, 13)` | `00000` |
| `aplicacion` | `DELETE FROM pedidos WHERE id = 2` | `42501` |
| `lectura` | `SELECT nombre, telefono FROM socios` | `42501` |
| `agente` | `INSERT INTO pedidos (mapa, socio, estado) VALUES (3, 13, 'aprobado')` | `42501` |
| `agente` | `UPDATE pedidos SET estado = 'aprobado' WHERE id = 2` | `42501` |
| `propietario` | `INSERT INTO pedidos (mapa, socio) VALUES (3, 99)` | `23503` |

The last one is `propietario`’s and it fails, but not because of a privilege: the owner has them all, and what stops it is a rule of the table. Any other set that meets the instructions is fine. If you put the owner’s among the ones that work, that’s fine too.

## 3. Build the database and log in with each role

- **The database** belongs to `propietario`: `CREATE DATABASE mapoteca OWNER propietario` says so.
- **`psql -U agente -d mapoteca`** fails with `Peer authentication failed for user "agente"`. It shows nothing about the privileges: the server didn’t let it in.
- **The four attempts:** `00000`, `42501`, `42501` and `42P01`. `aplicacion` is going to have privileges on `socios`, and you haven’t given them yet. The last one has the table’s name misspelled: even if the agent had every privilege, it would give the same.

Without a virtual machine, the two errors in `1-sin-permisos.txt` can be told apart in the same way: `42501` names a table that exists and that `lectura` can’t read; `42P01`, one that doesn’t exist.

## 4. Give just that and test every row

```sql
CREATE VIEW socios_sin_telefono AS
    SELECT numero, nombre FROM socios;

GRANT SELECT ON mapas TO aplicacion, lectura, agente;
GRANT SELECT, INSERT, UPDATE ON socios, pedidos TO aplicacion;
GRANT SELECT ON socios_sin_telefono, pedidos TO lectura, agente;
GRANT INSERT (mapa, socio) ON pedidos TO agente;
```

Other forms are also valid: one `GRANT` for each cell, or giving `aplicacion`’s changes per column, if all the ones the rule asks for are there.

**`\dp`:**

```text
                                               Access privileges
 Schema |        Name         |   Type   |        Access privileges         |   Column privileges    | Policies
--------+---------------------+----------+----------------------------------+------------------------+----------
 public | mapas               | table    | propietario=arwdDxtm/propietario+|                        |
        |                     |          | aplicacion=r/propietario        +|                        |
        |                     |          | lectura=r/propietario           +|                        |
        |                     |          | agente=r/propietario             |                        |
 public | pedidos             | table    | propietario=arwdDxtm/propietario+| mapa:                 +|
        |                     |          | aplicacion=arw/propietario      +|   agente=a/propietario+|
        |                     |          | lectura=r/propietario           +| socio:                +|
        |                     |          | agente=r/propietario             |   agente=a/propietario |
 public | pedidos_id_seq      | sequence |                                  |                        |
 public | socios              | table    | propietario=arwdDxtm/propietario+|                        |
        |                     |          | aplicacion=arw/propietario       |                        |
 public | socios_sin_telefono | view     | propietario=arwdDxtm/propietario+|                        |
        |                     |          | lectura=r/propietario           +|                        |
        |                     |          | agente=r/propietario             |                        |
(5 rows)
```

**`check.sh`** ends with `Los 93 intentos dieron lo que pide la mapoteca.` (The 93 attempts gave what the map library asks for.)

**As superuser**, the agent’s attempt works: `UPDATE 1`. It shows nothing about the agent. `postgres` bypasses the privileges, so it would give the same whether the agent had all of them or none.

**With the extra `INSERT`**, a single attempt changes: recording an already approved request goes from `42501` to `00000`. `check.sh` flags it:

```text
MAL   agente, pedidos: tendría que faltarle permiso y no le falta (00000): INSERT INTO pedidos (mapa, socio, estado) VALUES (1, 11, 'aprobado')
```

That the agent can still record an ordinary request warns you of nothing: that worked before and works now. What shows the extra privilege is the test that had to fail. In the route without a machine, it’s the seventh of the twelve.

## 5. The radio club’s privileges

| | Does the test support it? | Is it true with these privileges? |
| --- | --- | --- |
| 1. The screen doesn’t see home addresses | No: it looked at the view and not at the table | **No.** `tablero=r` appears on `operadores`: it reads them |
| 2. The bot can’t leave a booking confirmed | Halfway: it shows that it doesn’t change one that’s already there | **No.** It has `a` on the whole table: it can record one already confirmed |
| 3. The secretary’s office doesn’t delete operators | No: `DELETE 0` with `00000` means it didn’t find that licence | **No.** It has the `d` on `operadores`, and on `reservas` too |
| 4. The bot doesn’t reach the operators | No: `42P01` is a misspelled name, `operador` | **Yes**, according to `\dp`: it doesn’t appear on `operadores` or on the view |
| 5. The screen doesn’t delete bookings | Yes: it logged in with its role and it gave `42501` | **Yes** |

Number 4 teaches the most: the conclusion is true and the test is no use. If someone gives it the privilege by mistake next time, that same test will go on giving “an error”.

**The missing attempts,** each with its role:

| Role | Statement | Today it gives | It has to give |
| --- | --- | --- | --- |
| `tablero` | `SELECT domicilio FROM operadores` | `00000` | `42501` |
| `bot` | `INSERT INTO reservas (equipo, operador, confirmada) VALUES (1, 'OP-1', true)` | `00000` | `42501` |
| `secretaria` | `DELETE FROM operadores WHERE licencia = 'OP-1'` | `23503` | `42501` |
| `bot` | `SELECT * FROM operadores` | `42501` | `42501` |
| `bot` | `SELECT * FROM operadores_publicos` | `42501` | `42501` |

The third gives `23503` because Hilda has a booking: the privilege is there, and what stops it is the foreign key, the rule that doesn’t allow a booking without its operator.

**The fixes,** as owner of the tables:

```sql
REVOKE SELECT ON operadores FROM tablero;
REVOKE INSERT ON reservas FROM bot;
GRANT INSERT (equipo, operador) ON reservas TO bot;
REVOKE DELETE ON operadores, reservas FROM secretaria;
```

Giving the `INSERT` per column without the `REVOKE` before it changes nothing: the privilege on the whole table is still there. After fixing, you also have to test what has to work: that the screen still sees the view and that the bot can record an ordinary booking.

**What isn’t known.** For example, whether any of the three roles is a superuser or receives another role’s privileges: `\dp` doesn’t show it. Nor whether someone else uses the bot’s password, or whether anyone has already read the home addresses.

> **Source:** the sentences in part 1, from [§5.8, “Privileges”](https://www.postgresql.org/docs/17/ddl-priv.html), in the PostgreSQL 17 documentation, [PostgreSQL License](https://www.postgresql.org/about/licence/), © The PostgreSQL Global Development Group. Changes: quoted separately, with our own answers. The rest is our own.
