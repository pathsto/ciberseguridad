---
original: 62d10e64fe95
---
# A single place for every path

## Eight queries, eight chances to forget

If each route writes its own query, each one has to remember the account. So does the one added next month. It’s better to write the rule **once**, in a function they all use:

```python
reparaciones_de(cuenta, condicion, valores)
```

Its name means “repairs of”. It returns the repairs of that account that also meet a condition. Whoever writes a new route says what they’re looking for; whose it is has already been settled. In the practice, you write it.

The condition is fixed text in the program, such as `"numero = ?"`. What arrives in the request always goes in `valores`, the values.

## The word is there and doesn’t protect

This is the search query. It names the account:

```sql
SELECT * FROM reparaciones
WHERE cuenta_id = ? AND titulo LIKE ? OR detalle LIKE ?
```

`titulo` is the title and `detalle`, the details. `LIKE` compares with a pattern: `%hermana%` means “has *hermana* somewhere in it”; *hermana* is Spanish for sister. What does it bring when Alma asks?

1. In SQL, `AND` is resolved before `OR`, like multiplication before addition.
2. SQLite reads: “(Alma’s **and** with that title) **or** (with those details)”.
3. The second part names no account. Any repair with that word in its details gets in.

With parentheses it reads as intended: `cuenta_id = ? AND (titulo LIKE ? OR detalle LIKE ?)`. That’s why the single place has to put the condition it receives in parentheses.

Searching for `cuenta_id` in the code isn’t enough to know whether a path is closed. You have to test it.

## Not every path returns the record

- **Counting.** “There are 3 finished” shows no details. But if it counts everyone’s, Alma sees the number change when someone else’s repair is finished. Making that total public is a decision; in this shop, it isn’t public.
- **Changing.** `UPDATE … WHERE numero = ? AND cuenta_id = ?` doesn’t touch what belongs to others. It doesn’t warn you either: it changes zero rows and gives no error. If the route answers “saved” anyway, it’s lying.
- **A file.** The photo is requested by its name, `/fotos/tostadora.png`. It doesn’t carry the repair’s number, and it belongs to someone all the same.

## How to test it, with Flask’s client

The **test client** makes requests to the application without opening any port. Before the request, you can write the session:

```python
cliente = app.test_client()
with cliente.session_transaction() as sesion:
    sesion["cuenta"] = 1
respuesta = cliente.get("/reparaciones/4")
```

That way it gets in as Alma, account 1, without going through the sign-in page. `respuesta` is the response: `respuesta.status_code` is the code, and `respuesta.get_data(as_text=True)`, the text that arrived.

Each path is tested **from both accounts**. From the one that isn’t the owner, to know it’s closed. From the owner’s, to know it’s still open: an application that rejects everyone passes any rejection test.

## To complete

`cuenta` is Alma’s, who has numbers 1, 3 and 5. The first row is worked out. Complete the others; `estado` is the status and `foto`, the photo:

| Query | Can it bring something of Bruno’s? Why? |
| --- | --- |
| `WHERE cuenta_id = ? AND estado = ?` | No. Both conditions have to be met |
| `WHERE cuenta_id = ? AND (numero = ? OR foto = ?)` | … |
| `WHERE numero = ? OR cuenta_id = ?` | … |
| `WHERE cuenta_id = ? AND numero IN (3, 4)` | … |

> **Source:** writing the check once and using it throughout the application, from “How to prevent” in [A01:2025 Broken Access Control](https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/), by OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.en). Testing every operation with two accounts, exporting included, from “Verifying access controls” in [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), by the OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summarised in our own words. That `AND` comes before `OR`, from [SQL Language Expressions](https://sqlite.org/lang_expr.html), by SQLite, public domain. Writing the session before a request, from [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), which is only linked. The case and the code are our own.
