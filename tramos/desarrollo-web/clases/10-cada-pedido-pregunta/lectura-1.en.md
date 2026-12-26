---
original: 9e5dc8595644
---
# Who, what and on which one

## A question with three parts

Fictional case. A rehearsal room has an application for its bookings. Each band asks for time slots and sees its own. Whoever runs the room sees all the bookings and confirms them. There’s one more account, for someone who repairs equipment, that doesn’t use anything yet.

Two different things happen when a request arrives. First, the server recognises **who** is sending it. In an application with sessions, the browser stores a piece of data in a **cookie** when the person signs in and sends it with every request; the server looks it up and finds the account. That’s already solved here.

Then it has to decide **whether they may**. That question has three parts:

- **who** it is: an account, with its role;
- **what** they want to do: view, confirm, ask for;
- **on which** piece of data: booking 40, which belongs to one band and not to another.

Without the third part, the answer comes out wrong. “Bands can view bookings” is true and isn’t enough: under that rule, each band sees everyone’s.

## The table, before the code

The table says the same as the rules, without leaving gaps. The programs in this class keep their names in Spanish: `banda` is band, `sala` is the room, `equipos` is equipment, `reserva` is booking.

| Role | Ask for | View their own | View someone else’s | Confirm |
| --- | --- | --- | --- | --- |
| `banda` | yes | yes | no | no |
| `sala` | no | yes | yes | yes |
| `equipos` | no | no | no | no |

Writing it forces you to answer what nobody said. Can whoever runs the room ask for a booking? The rules don’t say, so it’s a **no**. If it’s needed, someone decides it and it gets changed. The other way round is worse: a permission nobody decided gives no warning.

## The function

`puede` means “may” (is this allowed?), `persona` is person and `accion` action. Among the actions, `ver` is view, `confirmar` confirm and `pedir` ask for.

```python
def puede(persona, accion, reserva=None):
    if persona is None:
        return False
    if persona["rol"] == "sala":
        return accion in ("ver", "confirmar")
    if persona["rol"] == "banda":
        if accion == "pedir":
            return True
        if accion == "ver" and reserva is not None:
            return reserva["pedida_por"] == persona["id"]
    return False
```

- **It receives all three parts.** `reserva=None` means it can be called without a booking, because asking for a new time slot isn’t about any of them.
- **`persona is None`** is someone who hasn’t signed in.
- **`reserva["pedida_por"] == persona["id"]`** compares whose booking it is (`pedida_por`, asked for by) with who is asking. Both values come from the database and the session, not from something the browser sent.
- **The last `return False`** answers for everything that isn’t written: the `equipos` role, a new action, a role someone invents tomorrow.

That last line is the central idea. It’s called **deny by default**: whatever isn’t provided for isn’t allowed. The opposite version forbids cases and ends in `return True`. Both may give the same answers today. The difference shows up with the first case nobody thought of.

Having a single function matters too. If each page repeats its own condition, a change of rule has to be made in all of them, and one gets left behind.

> **Source:** denying what isn’t provided for and being able to justify each permission, adapted from “Deny by Default”; asking about the specific piece of data and not only about its type, from “Ensure Lookup IDs are Not Accessible Even When Guessed or Cannot Be Tampered With”, in OWASP’s [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary and our own example. The case and the code are our own, and the function was run in the lab’s test.
