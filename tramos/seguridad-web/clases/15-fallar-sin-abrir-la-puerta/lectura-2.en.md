---
original: aeef16275d35
---
# All or nothing, and without telling too much

## The third step fails

When Tomás finishes changing a battery, the program makes three changes in the database: it marks the repair as finished, leaves the comment «Lista para retirar» (ready to collect) and takes one battery out of the storeroom. After each one it calls `con.commit()`, which saves. `con` is the connection to the database.

Today there are no batteries left. The database has a rule, never less than zero, and it rejects the third change:

| Step | Was it saved? |
| --- | --- |
| Status: finished | Yes |
| Comment: «Lista para retirar» | Yes |
| One battery less | No |

The customer reads that they can come and collect the phone, and nobody has put a battery in that phone. The storeroom rule worked. What was missing was telling the database that the three changes are a single one.

That is a **transaction**: a group of changes that is saved whole or not at all. In Python, with `sqlite3`, it can be written like this:

```python
with con:
    con.execute("UPDATE ...")
    con.execute("INSERT ...")
```

If the block ends well, `with con:` does the `commit`. If an exception is raised inside, it does the `rollback`, which undoes all the changes in the group. **Afterwards, the exception carries on:** someone has to give Tomás an answer.

Changing the order of the steps does not fix the cause. With the storeroom first, this case leaves nothing half done. But the database can also fail at the second step or the third, for some other reason.

A transaction undoes what happened in the database. It does not undo an email that has already gone out or a line already written to another file.

## Where to record that it went well

Coordination assigns a repair to someone else. That is two changes, and the program also notes it in the **log**, the file that keeps what happened. There are three possible places for that note. In this function, `asignar` means “assign”, `numero` is the repair’s number and `tecnico`, whoever will repair it; the comment says “The person repairing it changed”:

```python
def asignar(con, numero, tecnico, cuenta):
    # A
    with con:
        con.execute("UPDATE reparaciones SET tecnico_id = ? WHERE id = ?", (tecnico, numero))
        con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                    (numero, cuenta["id"], "Cambió quién la repara."))
        # B
    # C
```

Think about where an event saying `hecho` (done) would go, and what the log would say in each case if the second change fails. The log is another file.

## What is seen when something fails

Tomás gets a page like this one, shortened:

```text
Traceback (most recent call last):
  File "/home/taller/app/taller/trabajo.py", line 13, in terminar
    con.execute("UPDATE repuestos SET cantidad = cantidad - 1 WHERE tipo = ?", (tipo,))
sqlite3.IntegrityError: CHECK constraint failed: cantidad >= 0
```

It is a **traceback**: the path the program took until it failed. Someone put it on the page to find problems quickly. It is useful to whoever writes the program. It does not tell Tomás what to do. And it tells anyone able to cause a failure what the tables are called, which query is run and where the files are.

The information has two different destinations:

| Who | What they need |
| --- | --- |
| The person | To know that it could not be done, and what to quote when asking about it |
| Whoever maintains the program | What failed, where and during which request |

A **reference** joins the two: a random code that appears on the page and in the log. With «7c1e09b2d4f6» the event can be found, and that code says nothing about the program. Nor does it grant permissions: to read the log you have to have access to the log.

An expected message can be clearer. “It was already finished” is useful to Tomás and shows nothing internal. The general message is for what nobody expected.

## A single place

Flask, the tool the application is made with, lets you write one function for everything nobody caught. It is marked with `@app.errorhandler(Exception)`. That way, a new page is covered even if whoever writes it does not think about errors.

There is one detail. In Flask, a 403 or a 404 also travels as an exception, of the type `HTTPException`. Those are already a response: the function returns them as they are.

And a warning: Flask’s **debug mode** opens a page from which code can be run. It is for the machine of whoever is programming, never for an application other people use.

> **Source:** undoing the whole operation, catching what nobody foresaw and always doing it in the same place, adapted from “How to prevent” in [A10:2025 Mishandling of Exceptional Conditions](https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/), by OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). The general message without queries or paths, from requirement 16.5.1 of [ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, translation and our own examples. What `with con:` does, from the [sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html#how-to-use-the-connection-context-manager), by Python Software Foundation. `errorhandler` and `HTTPException`, from [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), and debug mode, from [Debugging Application Errors](https://flask.palletsprojects.com/en/stable/debugging/), both by Pallets; they are only linked. The case and the programs are our own.
