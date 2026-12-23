---
original: a2ff3cdfafa2
---
# The route that forgot to ask

## A function nobody called

The rehearsal room’s function is fine. One Friday, someone adds a route to see the bands’ phone numbers (`telefonos`):

```python
@app.get("/telefonos")
def ver_telefonos():
    return render_template("telefonos.html", bandas=todas_las_bandas())
```

It works. It also works for someone who hasn’t signed in. `puede` denies what isn’t provided for, but **only if someone calls it**, and this route doesn’t. Writing “remember to ask” in a guide doesn’t fix it: that’s exactly what gets forgotten.

## A check that runs first

Flask lets you register a function that runs **before every request**, whatever the route. `RUTAS` means routes, `PUBLICA` public and `controlar` to check:

```python
RUTAS = {
    "entrar": PUBLICA,
    "ver_reserva": "ver",
    "confirmar_reserva": "confirmar",
}


@app.before_request
def controlar():
    if request.endpoint is None:
        return None
    if request.endpoint not in RUTAS:
        abort(403)
    if RUTAS[request.endpoint] != PUBLICA and persona_actual() is None:
        return redirect("/entrar", 303)
    return None
```

- **`before_request`**: if the function returns something, that’s the response and the route doesn’t run. If it returns `None`, the request carries on.
- **`request.endpoint`** is the name Flask knows the route by. Unless another is given, it’s its function’s name. It’s `None` when no route matches: there’s nothing to protect there, and Flask answers its 404 or its 405.
- **`RUTAS`** is a list written by hand. `PUBLICA` marks what can be asked for without signing in.

`ver_telefonos` isn’t listed, so it gives everyone a 403. Forgetting is still possible, but now forgetting **closes**. Whoever wrote it notices right away, because their page doesn’t work, and has to decide who sees it.

The styles folder is a route too, `static`, which Flask adds on its own. If it isn’t on the list, the pages come out without styles.

## What the check doesn’t know

The check knows which route it is and who is asking. **It doesn’t know whose booking 41 is.** If tomorrow `imprimir_reserva` (print a booking) is in `RUTAS` with the action `ver`, and its function looks up the booking without asking, the check lets it through.

That’s why both things are needed. The list makes sure no route is left undecided. The function, called from the route, looks after each piece of data.

## Tests that come from the table

The table already says what has to happen in each case, so each row is a test. Three things to take care of:

- **The rows that say no get tested too.** Testing only that the room confirms says nothing about the rest.
- **What’s expected is written by hand.** A test that works out what’s expected by calling `puede` compares the function with itself. It always passes, even when the function is wrong.
- **You test the request, not only the function.** A perfect function that the route doesn’t call passes all the function’s tests.

## To decide without help

Fictional case: a community library uses the same check. For each change, decide whether something is left open and which test would show it. The reading doesn’t solve it.

- They add `/socios/exportar` (export the members) and forget to put it on the list.
- They add `/prestamos/<int:numero>/recibo` (a loan’s receipt), list it with the action `ver`, and the function fetches the loan and shows it.
- They rename the function `ver_prestamo` to `mostrar_prestamo` and don’t touch the list.

## To take with you

- A permission has three parts: who, what and on which piece of data. It’s decided on the server and on every request.
- What isn’t provided for is denied. In the function, with the last line; in the routes, with the list.
- If they can’t view it, 404, the same as if it didn’t exist. If they view it and can’t change it, 403.
- The check looks after the routes; the function, each piece of data. A route that’s listed still has to ask.

> **Source:** that a single missed check is enough, and that one configuration for the whole application is better, adapted from “Validate the Permissions on Every Request”; testing permissions automatically, from “Create Unit and Integration Test Cases for Authorization Logic”, in OWASP’s [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). `before_request`, from Flask’s [API](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Changes: translation, summary and our own examples. What the check answers was verified in the lab’s test.
