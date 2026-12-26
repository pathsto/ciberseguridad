---
original: 3606086d4fcc
---
# The notes for whoever comes next

Fictional case. Someone finished the practice and left the shop with its rules: no `GET` changes data; in all other requests, `Sec-Fetch-Site` has to be `same-origin`, and if it’s missing, `Origin` has to be the shop’s; each form carries its session’s token, and the cookie goes with `SameSite=Lax`. They left these notes. **Three of the nine are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run and what you expect to see. For the correct ones, write what supports them.

> **Notes**
>
> 1. A request that comes from `localhost:8019` and one that comes from `127.0.0.1:8019` arrive with a different `Sec-Fetch-Site`, even though the program serving both pages is the same.
> 2. With `SameSite=Lax`, the form from `127.0.0.1:8019` arrives without the cookie, because the port is another one.
> 3. The sign-in form carries no token. The origin check looks after it, and that’s why that check also runs when there’s no session yet.
> 4. To test the origin check we send the other page’s request with the correct token. No other page would have it, and for this test that’s fine.
> 5. We sent the form from `127.0.0.1:8019`, with no token, and it gave 403. That proved that the origin check works.
> 6. The `fetch` button, on the page opened as `127.0.0.1:8019`, says “No pude leer la respuesta” (I couldn’t read the response). With the defences empty it said the same, and the email changed.
> 7. Bruno’s token is correct for Bruno. In a request with Ana’s cookie it’s rejected, even though it’s in the session table.
> 8. If someone manages to have a script of theirs run in “Mi cuenta”, the token stops it: the script doesn’t know it, because it’s different in every session.
> 9. If a person signs out and in again, a tab that had been left open gives 403 when it sends its form. Reloading the page fixes it.

With these notes, another person is going to add a form to change the phone number.
