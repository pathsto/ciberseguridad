---
original: c3af756b7dc5
---
# One item, one account

## Being signed in isn’t permission over everything

Fictional case. A repair shop has a web application. Each client signs in with their account and follows their repairs. Alma left three devices; Bruno, two. The names and the data are invented, and they’re the ones in the practice.

Alma has already signed in, and the application knows who it is. Alma asks for this:

```text
GET /reparaciones/4
```

`reparaciones` means repairs. Number 4 is Bruno’s. There are three different questions, and answering one doesn’t answer the others:

| Question | Example | Does Alma pass it? |
| --- | --- | --- |
| Who are you? | Alma signed in with a password | Yes |
| Can you use this function? | A client can view repairs | Yes |
| Can you use it **on this item**? | Number 4 is Bruno’s | No |

This class is about the third. When it’s missing, the flaw is called an **insecure direct object reference**, or **IDOR**. It has three parts: an object, something that names it, such as a number, and a check that isn’t there.

## A worked case

The route that shows a repair makes this query:

```python
base().execute("SELECT * FROM reparaciones WHERE numero = ?", (numero,))
```

1. **What came from outside?** `numero`, the number. Whoever sends the request chooses it: Alma can write 3, 4 or 900.
2. **Is the query written properly?** Yes. The `?` sends the number separately, so no SQL command can slip in.
3. **What doesn’t it ask?** Whose it is. With 4, it brings Bruno’s.
4. **Where is the cause?** In the query. Not in Alma’s password, nor in the number being visible.

The fix adds the account to the search:

```python
base().execute("SELECT * FROM reparaciones WHERE numero = ? AND cuenta_id = ?",
               (numero, cuenta))
```

Now it looks for “number 4, among Alma’s”. There isn’t one, and the query comes back empty. Bruno’s data doesn’t even leave the database.

## Where the account comes from

`cuenta`, the account, has to come from the **session**: the data about who signed in, which the browser can’t change without the server noticing. In Flask, the tool in this practice, it’s read with `session.get("cuenta")`.

If it came from the request, the check would be useless. A hidden form field, a `?cuenta=1` in the address or a value in the JSON is written by whoever sends the request. Alma would put Bruno’s account, and the query would agree.

## Viewing isn’t the only path

There’s more than one way to reach number 4: editing it, opening its photo, exporting it, finding it with the search. Each one is a route, with its own query. Fixing “view” doesn’t fix the rest.

Looking at the screen isn’t enough either. That Alma has no button to edit number 4 doesn’t say what the server answers if the request arrives anyway. You find out by sending it.

Before the check, cover the table and say the three questions from memory, with an example of your own for each.

> **Source:** the three ingredients, searching within the data of whoever signed in and taking the identity from the session, from [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), by the OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). That access to a type of object isn’t access to every object of that type, and that a single missing check is enough to get in, from [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), by the same authors and with the same licence. Changes: summarised in our own words. The case and the code are our own.
