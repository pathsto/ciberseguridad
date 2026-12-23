---
original: 215bdace1f9b
---
# Creating without deleting

## A command to prepare the database

The tables don’t create themselves. The usual thing is to leave the `CREATE TABLE` statements in a file, `esquema.sql` (the schema), and add a command to the application that runs them. It’s used once when installing, from the terminal. Here it’s called `crear-base`, create database:

```sh
python -m flask --app coro crear-base
```

And if someone runs it again? It happens often: whoever is installing doesn’t remember whether they already did, or some instructions say “just in case, run everything again”. What happens depends on what the file says:

| The schema says | The second time |
| --- | --- |
| `DROP TABLE IF EXISTS partituras;` and then `CREATE TABLE partituras (…)` | It deletes the table with everything it had and creates another, empty one. It gives no warning |
| `CREATE TABLE partituras (…)` | It fails: `table partituras already exists`. What was stored is still there |
| `CREATE TABLE IF NOT EXISTS partituras (…)` | It does nothing, and gives no warning. What was stored is still there |

The first form appears in many examples, because while you’re trying things out it’s handy to go back to zero. With data that matter, it’s the same command that one day deletes them.

`IF NOT EXISTS` isn’t magic either. It looks **only at the name**. If you added a column to `esquema.sql` and the table already exists, the command ends well and the column isn’t there. To change a table with data you need another tool, a migration, which isn’t part of this class.

## When a change is seen

As the page asks in each request, it doesn’t matter who stored the data. It can be another function, another program or someone at a console: on reloading, it appears. And there’s no need to restart the server.

There’s one condition: that the other one has **committed**. Until then, the change exists only for the connection that made it. The others go on reading what was there before. So, if “I changed the data and the page doesn’t notice”, there are at least three questions, in this order:

1. Was the change committed?
2. Was it made in the same file the application opens?
3. Does the function read the database in each request, or did it keep the rows in a list on starting?

## What a restart proves

Closing the server and starting it again throws away everything that was in memory. If the page then shows the same, the data didn’t depend on that. It’s a cheap test, and it’s worth saying what it leaves out: it doesn’t show that there’s a copy, or that the file survives if the disk breaks. Restarting isn’t the same as restoring.

## To decide without help

Fictional case: a community radio station has its schedule in a database. Decide what happens in each situation and what you’d look at to check it. The reading doesn’t solve it.

- The station’s instructions say: “Every Monday, run `crear-base` and start the server”. On Mondays, the schedule is empty.
- Someone adds a programme from a console, leaves it open and goes to look at the page. It isn’t there.
- The column `conductora` (host) is added in `esquema.sql`, which uses `IF NOT EXISTS`, and in the query too. `crear-base` answers “Listo.” (done) and the page gives a 500: `no such column: conductora`.

## To take away

- What’s in a list ends with the program; what’s in the database stays. The page asks in each request.
- One connection per request: it’s opened when it’s needed, always set up the same way and closed at the end, also if there was an error.
- Order is asked for, with a tie-breaker. The empty list gets a notice, and the missing row, a 404.
- The command that creates the database is going to be run twice. Decide beforehand what has to happen the second time.

> **Source:** the command that creates the database, adapted from “Create the Tables”, in [Define and Access the Database](https://flask.palletsprojects.com/en/stable/tutorial/database/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt); changes: translation, summary and our own examples. What `IF NOT EXISTS` does, from [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), and that another connection doesn’t see uncommitted changes, from [Isolation In SQLite](https://www.sqlite.org/isolation.html), both by SQLite, in the public domain. The table’s three schemas were tested in the lab’s test.
