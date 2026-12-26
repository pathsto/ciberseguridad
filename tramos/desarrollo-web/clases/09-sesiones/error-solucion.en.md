---
original: 30b43578714d
---
# Solution: the note about sessions

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. `HttpOnly` is a request to the browser.** A program of your own builds the `Cookie` header like any other. **Evidence:** the whole of part 4. `pedir.py` isn’t a browser, and with `--token` it received the list. **Smallest test:** sign in, copy the token from `Set-Cookie`, which says `HttpOnly`, and run `python pedir.py GET /arreglos --token TOKEN`: 200. **What it took:** separating who can read the cookie from who can send it.

**6. The time is written on signing in.** `abrir` stores `vence_en` with the minutes that applied at that moment, and `quien` reads the row, not the configuration. New sessions last one hour; the ones already there, eight. **Evidence:** in `mirar.py`, each row has its own time. **Smallest test:** sign in, change the 480 to 60, restart and run `python mirar.py`: that row’s time is the same. To cut them off you have to change or delete the rows. **What it took:** asking when a value is calculated, as well as where it is.

**8. `SameSite=Lax` is a layer, not the whole defence.** **Evidence:** the OWASP cheat sheet says that in most applications it doesn’t replace a defence of its own, and names what it lets through: GET requests that arrive on following a link, those that come from another subdomain of the same domain and browsers that don’t enforce it. **Smallest test:** in an empty folder, save `otra.html` with `<form method="post" action="http://127.0.0.1:8091/salir"><button>See photos</button></form>` and serve it with `python -m http.server 8092 --bind 127.0.0.1`. Sign in to the application, open `http://127.0.0.1:8092/otra.html` in the same browser and click the button. The session closes, and its row is no longer in `mirar.py`, even though the form isn’t ours: for `SameSite`, another port is the same site, and the cookie travels. With `localhost` instead of `127.0.0.1` in the second address it’s already another site: the cookie doesn’t travel and the row stays. `pedir.py` isn’t enough: it isn’t a browser and doesn’t apply `SameSite`. **What it took:** not reading “protects against” as “is enough against”.

## The correct ones that look like them

- **4** talks about the same attribute as 3 and is correct: it says what the browser is asked, and nothing more. In the practice, `document.cookie` didn’t show `sesion`.
- **5** talks about expiry, like 6, and is correct: `quien` compares the time. It’s case 8.
- **1** is correct: the server calculates the hash of what arrives and looks up that value.
- **2** is correct: the `DELETE` filters by that session’s token.
- **7** is correct, and you saw it fail in part 5.
- **9** is correct: the salt makes each attempt count for a single account. It doesn’t prevent trying.

Shortcuts don’t work: 8 has no partner, and the wrong ones aren’t the longest or the only ones that name an attribute.

> **Source:** what `SameSite` lets through, from “Limitations of SameSite”, in the [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), and what the salt is for, from “Salting”, in the [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That the port doesn’t count when deciding the site, from [Site](https://developer.mozilla.org/en-US/docs/Glossary/Site), in the MDN glossary, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: translation and summary. The case is our own. The test for 8 was run in Chrome, in the lab.
