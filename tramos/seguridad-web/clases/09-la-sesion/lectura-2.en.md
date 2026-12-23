---
original: 8e4f6a8244c3
---
# When it starts, when it changes and how long it lasts

## What the table keeps

The browser receives an **identifier**: 32 random bytes, written as text. The database keeps this:

| Column | What it is |
| --- | --- |
| `huella` | The SHA-256 hash of the identifier |
| `cuenta_id` | Whose it is, or empty if nobody has signed in yet |
| `destino` | The page they wanted to see before signing in |
| `creada`, `usada` | When it was created and when the last request arrived |

Why the hash and not the identifier? Because whoever reads the table, in a backup for instance, cannot use what they see: the server expects a text whose hash gives that. A fast hash is enough. A password needs a slow one because a person chose it and it can be guessed by trying. A text of 32 random bytes cannot.

The hash protects the **table**. It is no use against whoever copied the cookie, who has the whole identifier.

## It starts earlier than it seems

Look at `cuenta_id`: it can be empty. Someone without an account asks for repair 1, and the application sends them to sign in. To take them to that page afterwards, it opens a session and notes the destination. **There is already a cookie, and nobody has signed in yet.**

When the person types their password correctly, the shortest thing to do is fill in that row with their account. That is what the table you will receive does, and it has a problem:

1. Someone uses the computer at the counter, without an account, and keeps a copy of the cookie.
2. Later, Ana signs in from that computer. The row becomes Ana’s.
3. The copy has the same identifier. Now it is Ana’s too.

Nobody stole the cookie of a person who had signed in. They knew the identifier **from before**, and the sign-in gave it value. When someone sets that up on purpose it is called **session fixation**.

**At sign-in, the identifier is changed and the previous one stops existing.** The rule applies to any change in what that session can do: a sign-in, a new password, a different role.

## Two clocks

Some sign-outs never happen: the person shuts the lid and leaves. That is why each session has two limits, and ends with whichever is reached first.

- **For lack of use** (*idle timeout*): how long since the last request. It covers the computer that was left alone.
- **For total time** (*absolute timeout*): how long since they signed in, whether they use it or not.

The second looks redundant and is not. Whoever has a copy can use it every ten minutes, and each request sets the first clock back to zero. Against that, only the total counts.

How long? It depends on what is being protected and on how people work. As examples, OWASP gives between 15 and 30 minutes without use for low-risk applications, and between 4 and 8 hours in total if it is used all working day. It makes clear that they are examples and not limits. The workshop chose 30 minutes and 8 hours.

Both clocks go **on the server**. A cookie can also carry an expiry date, but the browser is the one that honours it. Whoever has a copy has no obligation to.

## Testing eight hours without waiting

The application does not call the system time directly. It uses `AHORA` (now), a function it receives in its configuration. In the test it is given another one, a **simulated clock**, which is moved forward with one line:

```python
taller.reloj.adelantar(31 * MINUTO)
```

With two clocks, each test has to let only one act. If you move forward nine hours at once, both expire and you do not know which one closed the session.

## To complete: the library

In a library’s application, a session lasts 10 minutes without use and 2 hours in total. One part is missing. `vigente` means still valid:

```python
SIN_USO = 10 * 60
TOTAL = 2 * 3600


def vigente(fila, ahora):
    return ahora - fila["usada"] <= SIN_USO and ____
```

Think about what goes in the gap, and what would change if it said `or` instead of `and`.

> **Source:** keeping the hash of a random identifier, changing it at sign-in and destroying the previous one, the two timeouts, their ranges and that they are enforced on the server, adapted from “Server-Side Session Token Storage”, “Renew the Session ID After Any Privilege Level Change” and “Session Expiration” in [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own examples. The programs are our own.
