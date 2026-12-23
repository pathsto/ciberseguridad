---
original: 1d87221d0d2c
---
# What the rows don’t show

**The gaps from the last reading:** 804 is refused; 806 goes in, even though Nerea has already bought 10 bags; both sales without a delivery note go in, because two `NULL`s don’t count as equal.

## A permission leaves no trace until it’s used

The salt works moved its database to PostgreSQL. A role called `informe` (report) puts the summaries together and, although nobody asked for it, can also delete payments. Every row is fine. No query on the sales will show it.

Finding it takes two lists: **what each role needs**, written with the people who use the database, and **what it has been given**, which `\dp` shows. Whatever is in the second and not in the first is extra. Then you test it, coming in as that role.

If a payment is missing as well, it’s tempting to join the two. Careful: the permission says that `informe` **could**. It doesn’t say that it did. For that you’d need a log that `informe` can’t touch, and the salt works has none.

## A copy doesn’t warn you either

Last night’s copy was restored into a new database. It finished with code 0, without a single error, and the sales are identical. Is it complete?

You only know by comparing **starting from the original**. If you list the tables in the copy and check them one by one, they’ll all be fine: the missing ones aren’t on your list.

## The test and the conclusion are two things

Somebody writes: “`informe` can’t see the phone numbers: I tried `SELECT telefono FROM cliente` and got an error.” The table is called `clientes`. The error was `42P01`, that table doesn’t exist.

The test is no use. But the conclusion may still be true. There are three possible answers, not two:

| | What there is |
| --- | --- |
| **Proven** | An attempt that can only turn out that way if the statement is true |
| **Refuted** | Something that contradicts it |
| **Not tested** | Neither. You say which test is missing |

“Not tested” isn’t a weak answer. It’s the one that keeps you from removing a permission that was needed or accusing the wrong person.

## Somebody else’s list

In the practice you’ll use an OWASP list to review permissions. A list like that helps you not to forget to look at something. It doesn’t know your case. It says, for example, that `SELECT`, `UPDATE` and `DELETE` are enough for most applications. A counter that enters sales also needs `INSERT`, and may not need `DELETE`. Each point ends up as one of three: **met**, **not met** or **can’t be seen from here**.

## Closing the stage

You have two things left, and you validate them yourself, without waiting for anybody:

- **The project:** the database of a fictional organization where two people and an agent work, with its roles, its change log and its restored copy. [Validate your project](https://github.com/pathsto/ciberseguridad/blob/main/tramos/datos/evaluacion/validar-proyecto.en.md) has a prompt to review it with your own agent and a list for doing it without one.
- **The assessment without help:** several days later, three random tasks on a restored copy of your database.

Both are on the stage page. The [stage assessment](https://github.com/pathsto/ciberseguridad/blob/main/tramos/datos/evaluacion/README.en.md) also has paper cases to help you prepare. Every task asks for the same as today: write what you expect to see, do it, and say what the result doesn’t show.

## Decide without help

Fictional case. In a magnet shop, the role `web` had permission to delete orders and nobody had asked for it. They took it away with `REVOKE ALL ON pedidos FROM web` (`pedidos` are orders). Then they tried to delete an order as `web` and got `42501`. They wrote: “Repaired and checked.”

Before the check, write which part of that note is proven, what still has to be tested and what may have been broken.

## To take with you

- Turn each rule into a query that looks for what breaks it. An empty answer counts if you showed that it could have been otherwise.
- If two tables contradict each other, look outside for which one tells the truth. Both repairs silence the alarm.
- First you clean up and then you add the rule. At the end you also test what already worked.
- A permission says what could be done, not what was done.
- A test that is no use doesn’t make the conclusion false: it leaves it untested.

> **Source:** the list discussed is “Creating Secure Permissions”, from OWASP’s [Database Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary of one point and our own comments. The codes `42501` and `42P01`, from [Appendix A](https://www.postgresql.org/docs/17/errcodes-appendix.html) of the PostgreSQL 17 documentation, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). The project and the assessment come from the [stage plan](https://github.com/pathsto/ciberseguridad/blob/main/tramos/datos/tramo.json). The cases are our own.
