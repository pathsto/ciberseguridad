---
original: 8be5c31c0526
---
# Better not to start

## An error on starting is cheap

A piece of configuration is missing. The program can do three things:

| What it does | Who finds out, and when |
| --- | --- |
| It doesn’t start and says what’s missing | Whoever is installing it, right then |
| It starts and fails on the first request that needs it | Whoever opens the page, perhaps another day |
| It starts with a default value that wasn’t the one wanted | Perhaps nobody |

The third looks like the kindest and is the most expensive. But a default value isn’t always bad. To decide, ask: **if the default value isn’t the one that was needed, does anyone notice?**

At the club, lending for 15 days instead of 20 gets noticed and corrected. With the database it’s different. If the path is missing and the program creates and uses just any database, the page works, shows an empty list and accepts loans that end up in another file. That’s why the days can be missing and the database can’t.

A badly written value deserves the same treatment as a missing one. `ocho` (eight) instead of a port has to stop the start and name the variable.

## The path that depends on where you’re standing

`telescopios.db`, with no folder, is a **relative path**: it’s looked for in the folder the program is run from. The same value opens one file or another depending on where the terminal is. A **full path**, such as `/srv/club/telescopios.db`, always names the same one. In Python, `Path(texto).is_absolute()` says whether it’s full.

## Reading a value isn’t using it

Fictional case. The club adds `CLUB_DIAS_DE_PRESTAMO` to `leer`, with its checks. The configuration says 20. The page keeps lending for 15, because the function that records the loan has had a `15` written in it since the first day.

Looking at the dictionary isn’t enough. You have to look at **the effect**: borrow a telescope and read the return date.

In the practice, one effect you’re going to look at is a **cookie**: a piece of data that the server sends in the `Set-Cookie` header and the browser sends back in each request. The application uses it to recognise whoever has already signed in. If it carries the `Secure` attribute, the browser sends it only over HTTPS, the encrypted connection. That’s a good idea when there’s HTTPS. On your machine there isn’t, and there the browsers don’t agree: according to MDN, there’s an exception for `localhost`, and Safari doesn’t have it. With `Secure` on, you may be able to sign in with one browser and not with another.

That’s why it’s configuration. And to check it without depending on the browser, Flask has a **test client**: it makes requests to the application without starting a server.

```python
cliente = app.test_client()
respuesta = cliente.post("/entrar", data={"usuario": "…", "clave": "…"})
print(respuesta.headers["Set-Cookie"])
```

You have to test **both values**. A test that only looks for `Secure` when it’s asked for also passes if the program always puts it there.

## To complete

Fictional case: a rehearsal room emails a notice for each booking, and on the test computer it doesn’t want to send anything. The function is called “yes or no”, and its message says that the variable has to be true or false. Think about what goes in each `…` and why. The first reason is written.

```python
def si_o_no(entorno, nombre):
    texto = entorno.get(nombre, "")
    if texto not in (…):
        sys.exit(f"{nombre} tiene que ser true o false.")
    return texto == …
```

1. In the first gap goes `"true", "false"`, because they’re the only two texts that are accepted: if the variable is missing, `texto` is `""` and it stops too.
2. In the second goes …, because the function has to return …
3. With `return bool(texto)`, `SALA_AVISOS=false` would make …

> **Source:** the cookie options and the prefix, from [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), and the test client, from [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). `Secure`, `localhost` and Safari, from “Block access to your cookies”, in [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/); the Spanish edition doesn’t mention that exception. Changes: translation, summary and our own examples. The cases are our own.
