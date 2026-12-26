---
original: 3a131e14bd1d
---
# The note about sessions

Fictional case. Dante finished signing in and out for the repairs, just like in the practice. They leave this note for whoever comes next. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d do and what you expect to see. For the correct ones, write what supports them.

> **The repairs’ sessions**
>
> 1. There’s no token in the table: its SHA-256 is there, and that’s enough to recognise the one that arrives.
> 2. Signing in twice with the same account leaves two rows, and signing out of one session doesn’t close the other.
> 3. With `HttpOnly`, a program that isn’t a browser can’t use the cookie.
> 4. With `HttpOnly`, a browser that respects it doesn’t show the cookie to the page’s JavaScript.
> 5. An expired session doesn’t get in, even if its row is still in the table.
> 6. If we lower `MINUTOS_DE_SESION` to 60 and restart, the sessions already open go on to last one hour.
> 7. `test_salir` fails if someone replaces the `DELETE` line with `pass` by mistake.
> 8. With `SameSite=Lax`, the defence against CSRF is complete.
> 9. Whoever has a copy of the database can try common passwords against the hashes, even if each account has its own salt.

Whoever receives the application will follow this note to the letter: what you don’t correct, they will believe.
