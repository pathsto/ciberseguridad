---
original: 2de946f62556
---
# The notes for whoever carries on

Fictional case. Someone finished the practice with the workshop’s rules: a new identifier at sign-in, 30 minutes without use, 8 hours in total, sign-out deletes that browser’s session and the password change deletes all the account’s sessions and opens a new one. The production cookie carries `__Host-`, `Secure`, `HttpOnly`, `SameSite=Lax` and `Path=/`. They left these notes. **Three of the nine are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run and what you expect to see. For the correct ones, write what supports them.

> **Notes**
>
> 1. If Ana signs out on the laptop, the session she had open on her phone is not cut off. It is this workshop’s decision and not an oversight: another application could close them all.
> 2. The database keeps hashes, so a copy of the cookie is no longer any use for getting in.
> 3. With the signed cookie, a copy made before signing in did not work after the sign-in. With the table as it came, it did: the change to the table made that moment worse.
> 4. A copy that is used every 20 minutes does not expire for lack of use. If nobody ends the session first, the total time cuts it off.
> 5. The test for `Secure` reads the header. It does not show what a browser does with it.
> 6. At sign-out, the response deletes the browser’s cookie. That is enough for the session to end; deleting the row only saves space.
> 7. When the password changes, the browser that changed it receives a new identifier, so that a copy of the previous one does not get in either.
> 8. An expired row can stay in the table and not let anyone in: the query looks at the dates.
> 9. To test the total time I moved the clock forward 9 hours at once and Ana did not get in. If someone removes that rule, this test gives warning.

With these notes, another person is going to add a “sign out everywhere” button.
