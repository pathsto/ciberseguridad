---
original: 6d34c36c4b5d
---
# On the server, and on every request

## A button that isn’t there closes nothing

On a booking’s page there’s a “Confirm” button. Bands can’t confirm, so someone removes it from their page. Is that enough?

A button is a convenient way to send a request, for example `POST /reservas/40/confirmar`. It isn’t the only one. Any program can send the same request, with the same session and without opening the page. If the server receives it and doesn’t ask, it confirms.

What’s decided in the browser tidies the page: it doesn’t offer what’s going to fail. What’s decided **on the server** is what counts. And it’s decided **on every request**, not once at sign-in: the session says who they are, not what they may do with booking 40.

## What to answer when it’s a no

HTTP has a code for “I understood the request and I’m not going to fulfil it”: **403** (*Forbidden*). Repeating it as is changes nothing.

But a 403 tells something too. If a band asks for booking 41, which belongs to another one, and gets a 403, it finds out that 41 exists. The standard provides for that case: a server that wants to hide that something exists may answer **404**.

Here the choice depends on what the person asking can **view**:

| The person | Code | Why |
| --- | --- | --- |
| Can’t view that booking | 404 | That it exists is already information |
| Views it and can’t confirm it | 403 | They already know it exists; a 404 would confuse them |
| Hasn’t signed in | 303 to `/entrar` | First we have to know who they are |

The 303 is this application’s choice for its pages: it sends the browser to the sign-in page (`entrar` means sign in).

The order comes from the table: first “may they view it?”, then “may they do this?”. In the code, `pedir_reserva` fetches a booking, `buscar` looks it up and `numero` is its number.

```python
def pedir_reserva(persona, accion, numero):
    reserva = buscar(numero)
    if reserva is None or not puede(persona, "ver", reserva):
        abort(404)
    if not puede(persona, accion, reserva):
        abort(403)
    return reserva
```

Look at the first `if`. The booking that doesn’t exist and someone else’s leave **through the same line**. If they left through two, with different texts such as “It doesn’t exist” and “It isn’t yours”, the code would be the same and the text would give the secret away.

The 404 doesn’t hide everything. If the numbers are consecutive and a band gets 40 and 42, it can suppose there was a 41. It doesn’t know whose it is or what it says.

## A list is viewing too

The page that shows all the bookings has to ask about each one. It’s easy to protect `/reservas/41` and forget that the title of 41 is in `/reservas`.

## To complete

Fictional case: a pottery workshop. Each student sees their own pieces; whoever fires the kiln sees all of them and writes down when they come out. In the code, `pieza` is piece and `anotar_salida` is to write down when it came out. `persona_actual()` (current person) returns who has signed in, or `None`. Think about what goes in each `…` and why. The first reason is written.

```python
@app.post("/piezas/<int:numero>/salida")
def anotar_salida(numero):
    pieza = buscar(numero)
    if pieza is None or not puede(persona_actual(), …, pieza):
        abort(404)
    if not puede(persona_actual(), "anotar_salida", pieza):
        abort(…)
    …
```

1. In the first gap goes `"ver"`, even though the request is to write something down: the 404 depends on whether they may view it.
2. In the second goes … because, if they got that far, that person …
3. In the third goes whatever changes the database. It can’t go higher up, because …

To compare: the second is 403, because that person can already view the piece. The third goes last, because higher up it would save before asking.

> **Source:** checks in the browser help but don’t decide, adapted from “Verify that Authorization Checks are Performed in the Right Location”, and checking on every request, from “Validate the Permissions on Every Request”, in OWASP’s [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The 403 and the option of the 404, from [RFC 9110, §15.5.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), which is only linked. Changes: translation, summary and our own examples.
