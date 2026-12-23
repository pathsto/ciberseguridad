---
original: ddee541287a0
---
# What an attempt proves

## An error isn’t always a “you can’t”

Still in the fictional map library, now with the privileges already given. The agent can read and add requests, and can’t change them. Look at three attempts that went wrong:

```text
$ bash intentar.sh agente "UPDATE pedidos SET estado = 'aprobado' WHERE id = 2"
rol: agente
ERROR:  permission denied for table pedidos
código: 42501
```

```text
$ bash intentar.sh agente "INSERT INTO pedidos (mapa, socio) VALUES (3, 99)"
rol: agente
ERROR:  insert or update on table "pedidos" violates foreign key constraint "pedidos_socio_fkey"
DETAIL:  Key (socio)=(99) is not present in table "socios".
código: 23503
```

```text
$ bash intentar.sh lectura "SELECT titulo FROM mapa"
rol: lectura
ERROR:  relation "mapa" does not exist
LINE 1: SELECT titulo FROM mapa
                           ^
código: 42P01
```

All three say `ERROR`. Only the first is about privileges. In the second, the agent **was** able to add: PostgreSQL checked the privilege, went on, and only then a rule of the table rejected a request for a member who doesn’t exist. In the third, someone wrote `mapa` instead of `mapas`.

So as not to depend on the text, which may come out in another language, each reply has a five-character code, the **SQLSTATE**:

| Code | What happened | What it shows about the privilege |
| --- | --- | --- |
| `00000` | it worked | that the role has it |
| `42501` | a privilege is missing | that the role lacks at least one of those the statement needs |
| `23503`, `23514` | a rule of the table rejected the data | that the role has it: the attempt got as far as the rule |
| `42P01` | it can’t find that table | nothing |

With `42501`, work out which one is missing. If the role can’t read the table either, an `UPDATE` or a `DELETE` with `WHERE` fails because of `SELECT`, and you don’t know whether it has the other. In the map library, the agent can read `pedidos`: what it lacks is `UPDATE`.

## “It didn’t delete anything” isn’t a “you can’t” either

The front desk program can change requests. Someone tries with one that doesn’t exist:

```text
$ bash intentar.sh aplicacion "UPDATE pedidos SET estado = 'aprobado' WHERE id = 99"
rol: aplicacion
UPDATE 0
código: 00000
```

`UPDATE 0` means it found zero rows to change. The code is `00000`: the privilege is there. With a role that doesn’t have it, the same statement gives `42501`, even though request 99 doesn’t exist, because the privilege is checked before looking for the rows.

## Who you logged in as

This attempt is the same one from the beginning, made with the superuser `postgres`:

```text
$ sudo -u postgres psql -X -d mapoteca -c "BEGIN; UPDATE pedidos SET estado = 'aprobado' WHERE id = 2; ROLLBACK;"
BEGIN
UPDATE 1
ROLLBACK
```

`BEGIN` and `ROLLBACK` make the change be undone. It worked, and it says nothing about the agent: **a superuser bypasses all privilege checks**. With it, what has to work works, and so does what should fail.

From there you can switch to another role with `SET ROLE`:

```text
$ sudo -u postgres psql -X -d mapoteca -c "SET ROLE agente; SELECT session_user, current_user;"
SET
 session_user | current_user
--------------+--------------
 postgres     | agente
(1 row)
```

The privileges on the tables become those of `current_user`. But the one who logged in is still `postgres`: whether the agent can log in, and with which password, wasn’t tested, and `RESET ROLE` takes you back. That’s why, in this class, **each test logs in with the role you want to test**.

## Before the privileges comes the door

PostgreSQL first decides whether to let you in. On Debian, without telling it where to connect, this happens:

```text
$ psql -U agente -d mapoteca
psql: error: connection to server on socket "/var/run/postgresql/.s.PGSQL.5432" failed: FATAL:  Peer authentication failed for user "agente"
```

The **peer** method compares your Linux user with the role you ask for. You aren’t the Linux user `agente`, so you don’t get in. Nobody got to look at the privileges: this error doesn’t show that the agent lacks any. With `-h localhost`, the connection goes over the machine’s internal network and PostgreSQL asks for the role’s password.

## Building a test

To show that the agent can’t approve requests you need two attempts with **the same statement**:

1. With a role that can, it gives `00000`: the statement is well written.
2. With `agente`, it gives `42501`.

Now complete the last cell yourself:

| Role | Statement | Code | Does it have the privilege? |
| --- | --- | --- | --- |
| `aplicacion` | `DELETE FROM pedidos WHERE id = 2` | `42501` | no |
| `propietario` | `DELETE FROM mapas WHERE id = 1` | `23503`, there are requests for that map | … |

> **Source:** the codes and the advice to look at the code and not the text, from [Appendix A, “PostgreSQL Error Codes”](https://www.postgresql.org/docs/17/errcodes-appendix.html); that the superuser bypasses the checks, from [§21.2, “Role Attributes”](https://www.postgresql.org/docs/17/role-attributes.html); `SET ROLE`, from [its page](https://www.postgresql.org/docs/17/sql-set-role.html), and peer, from [§20.9](https://www.postgresql.org/docs/17/auth-peer.html). All of it is from the PostgreSQL 17 documentation, [PostgreSQL License](https://www.postgresql.org/about/licence/), © The PostgreSQL Global Development Group. Changes: summary and a different case. The output is our own.
