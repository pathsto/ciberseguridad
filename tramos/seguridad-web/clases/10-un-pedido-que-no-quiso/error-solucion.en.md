---
original: 77ead4475ced
---
# Solution: the notes for whoever comes next

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. The port doesn’t count for `SameSite`.** Both addresses have the same scheme and the same name, so they’re the same site. `Lax` limits requests from another site, and this one isn’t. **Evidence:** your table from part 2: the `servir.py` line says `cookie: sí` and `Sec-Fetch-Site: same-site`. **Smallest test:** open `http://127.0.0.1:8019`, send the form and read that line. **What it took to notice:** asking whether the attribute compares origins or sites. The port changes the origin.

**5. Nobody knows who answered.** The request failed for two reasons: it came from another page and it brought no token. **Evidence:** `regla-mdn-con-token.txt`. With the rule that lets the same site through, the “sin token” (no token) column gives 403 in every row. **Smallest test:** put `return True` in `origen_propio` and repeat that request: it still gives 403. The same request with the correct token changes the email, and there the flaw shows. **What it took:** counting how many reasons there were to reject it.

**8. The script is on the page where the token is.** Its being different in every session works against someone who can’t see the page. A script running in “Mi cuenta” reads it. **Evidence:** the line you typed in the console returned the token’s length, and it was code running in that page. **Smallest test:** that same line. **What it took:** asking where the script runs from. Besides, its requests go out with `same-origin`.

## The correct ones that look like them

- **1** is correct and looks like 2. The program is the same, and the browser compares the address the page was opened with. `localhost` is another site; `127.0.0.1`, the same one.
- **3** is correct: when signing in there’s no session to take a token from. `revisar` looks at the origin before asking whether there’s a session.
- **4** describes what was missing in 5. With the correct token there’s a single reason left for the rejection.
- **6** is correct: the error is about the response. The database shows it, not the message.
- **7** is correct: it’s compared with the token of the request’s session.
- **9** is correct: the tab has the previous session’s token. It’s the cost of tying it to the session.
