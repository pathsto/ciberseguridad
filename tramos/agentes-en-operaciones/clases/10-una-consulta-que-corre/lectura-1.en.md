---
original: 2e57eb2ba3eb
---
# What the agent can touch

## Who sets the limit

An **agent** is a program where a language model chooses the steps. To answer a question about logs, it writes a query in **SQL**, the language of databases, and another program runs it.

You can ask it “don’t delete anything and don’t look at the salaries”. That’s a request, and the agent may not follow it. The limit that counts is set by the program that runs the query, because it applies whatever the SQL says.

Here we use **SQLite**, a database that is kept in a file and comes with Python. Two limits are enough, and each one covers something different.

## First limit: opening it to read

The database is opened in **read-only mode**. An attempt to change it gives an error:

```text
attempt to write a readonly database
```

This limit prevents changes to **that file**. It doesn’t prevent reading what’s inside, salaries included. And we tested it: with a database opened this way, a query with `ATTACH`, which adds another file to the same connection, was able to create a new file and write to it.

## Second limit: a list of what is allowed

Before running a query, SQLite **prepares** it. While it does so, it asks a function of yours about each thing the query wants to do: read this column, delete from that table, add a file. The function answers yes or no. It’s called an **authorizer**.

There are two ways to write it:

| Way | Tomorrow the table `medicos` (medical) is added |
| --- | --- |
| Refuse `sueldos` (salaries) and let the rest through | The agent can read it. Nobody decided that |
| Let `aperturas` (openings) and `puertas` (doors) through, and refuse the rest | It can’t read it until somebody adds it |

The second one fails on the safe side.

## A worked case

Fictional case. A kite factory keeps in a database the `aperturas` of its doors, the list of `puertas` and the `sueldos`. An agent may query the first two. Today it sent four queries:

1. **Delete yesterday’s openings.** Both limits stop it.
2. **Read the salaries.** Read-only lets it through. The list stops it.
3. **Count how many salaries there are, without reading any.** The list stops this one too: SQLite reports that the table is being used, even if no column is read.
4. **Add another file and copy the openings there.** The list stops it.

If the list stops all four, why open it read-only? Because a person writes the list and it can have a mistake. If that mistake lets a deletion through, the database is still open only for reading.

## A refusal has to be noticed

The authorizer can also answer “ignore that column”. Then the query runs, and there’s a blank in place of the data. Whoever reads the result may believe that data doesn’t exist. For a table that is off limits it’s better to refuse the whole query, so an error appears.

Neither of the two limits looks at whether the query answers what you asked. Nor at how long it takes.

Before the check, cover the list and say which limit stops each of the four.

> **Sources:** when the authorizer is called, what each answer does and the notice when a table is counted, adapted from [Compile-Time Authorization Callbacks](https://www.sqlite.org/c3ref/set_authorizer.html), by SQLite, in the public domain. Changes: summary. The message of read-only mode is in the [Python documentation](https://docs.python.org/3/library/sqlite3.html), linked only. The case is our own, and we tested the `ATTACH` part with SQLite 3.53.4 and 3.51.0.
