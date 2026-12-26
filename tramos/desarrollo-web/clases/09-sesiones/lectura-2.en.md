---
original: 0629c9f619f1
---
# What stays stored

## Not the password; its hash

More people than the application can see the database: whoever makes the copies, whoever fixes an error, whoever gets in without permission. If the passwords are there, that person gets into every account, here and on the other sites where someone reused theirs.

A **hash** is a calculation that turns a text into another of fixed length. The same text always gives the same result, and there’s no practical way back. The server doesn’t need to read the password: it’s enough to redo the calculation and compare.

But a person chose the password, and it can be **tried**: do the calculation with millions of used passwords and see which one matches. Against that, the function for passwords does two things. It adds a random value per account, the **salt**, so two equal passwords don’t look equal. And it’s slow on purpose, so that each attempt costs.

Werkzeug, which comes with Flask, brings both parts:

```python
guardado = generate_password_hash("remo y mate a la tarde")
check_password_hash(guardado, "remo y mate a la tarde")   # True
check_password_hash(guardado, "otra cosa")                # False
```

What the first one returns is a text with the method, the salt and the result, separated by `$`. It’s stored whole. Since the salt changes, comparing two hashes with `==` doesn’t work: you use the second function.

## The token is also stored as a hash

A token that’s in the database can be copied and used until it expires. There’s no need to guess anything. That’s why its SHA-256, a fast hash without salt, stays in the database, and not the token. When a request arrives, the server calculates the hash of the token that came and looks up **that** value.

Why is SHA-256, which is fast, enough here and not for the password? Because nobody chose the token. `secrets.token_urlsafe()` uses 32 random bytes today, and there’s no list of known tokens to try.

| | Password | Session token |
| --- | --- | --- |
| Who chooses it | A person | The server, at random |
| Can it be guessed by trying a list | Often, yes | Not in practice |
| What is stored | A slow hash, with salt | SHA-256 |
| How it’s looked up | By the account, and then it’s checked | By the hash |

This protects against one thing only: someone **reading** the database. If someone copies the cookie from your computer, or can write in the database, this hash doesn’t stop them.

## One row, three questions

In the club’s table each session is a row: `hash_token`, `persona_id` and `vence_en`. To know who is asking, three things have to be answered: did a token come?, is there a row with its hash?, is it still valid?

Expiry is checked **on the server**. The cookie can carry its own duration, but that’s asked of the browser, and whoever sends the request can ignore it.

The time is stored in UTC and always in the same form, `2027-04-05 13:30:00`. That way, comparing the texts is comparing the dates.

## To complete

Fictional case: the same question, in a bookbinding workshop. `conexion()` gives this request’s connection, `hash_de(token)` calculates the SHA-256 and `ahora()` returns the UTC time in that form. Think about what goes in each `…` and why. The first reason is written.

```python
def quien(token):
    if token is None:
        return None
    return conexion().execute(
        "SELECT s.nombre FROM sesiones AS x JOIN socias AS s ON s.id = x.socia_id"
        " WHERE x.hash_token = … AND x.vence_en … ?",
        (…, ahora()),
    ).fetchone()
```

1. In the first gap goes `?`, because someone from outside sent the token and it mustn’t be part of the query’s text.
2. In the second goes … because a session is valid while its expiry …
3. In the third goes … and not the token alone, because in the database …

> **Source:** why a slow hash with salt is stored, adapted from “Introduction” and “Salting”, in the [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html); that the token’s hash stays in the database, what it protects and what it doesn’t, from “Server-Side Session Token Storage”, and that expiry is checked on the server, from “Automatic Session Expiration”, in the [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Both are by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The functions, from “Security Helpers”, in [Utilities](https://werkzeug.palletsprojects.com/en/stable/utils/), by Pallets, [BSD-3-Clause](https://github.com/pallets/werkzeug/blob/main/LICENSE.txt). Changes: translation, summary, and our own table and cases. That 32 bytes are enough, from the [secrets documentation](https://docs.python.org/3/library/secrets.html), which is only linked; that it’s the default today was checked in the lab.
