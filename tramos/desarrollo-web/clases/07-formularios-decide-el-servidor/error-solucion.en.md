---
original: 6693e66cdb78
---
# Solution: the notes for whoever comes next

The wrong ones are **3**, **5** and **7**.

## The three wrong ones

**3. Two rows are left.** The 303 makes a **reload** repeat a `GET`. Going back and pressing the button sends another `POST`, and the server has no way of knowing they meant the same thing. **Evidence:** in `guardar` there’s nothing that compares the repair with earlier ones: every submission that meets the rules reaches `base.guardar`. **Smallest test:** count the rows, run `python enviar.py 1` twice and count again: 303 both times and two more rows. **What it took:** asking what the 303 prevents, and not just that “it prevents duplicates”.

**5. Nothing is left half done.** The database accepts the whole row or rejects the whole row. **Evidence:** in part 2, the ten submissions without rules added one row for each 200; the ones that gave 500 added none. **Smallest test:** with the version without rules, count, send number 8 and count again: it’s the same. Whoever follows this note will look for broken rows that don’t exist and may delete a good one. **What it took:** telling “it failed” from “part of it was done”.

**7. Our route sets the 422, and it wouldn’t do just as well.** With `formulario[campo]`, a missing field makes Flask stop there and answer 400 with a page of its own, with no form or reason. With `get`, the field becomes `""` and the rule finds it. **Evidence:** the `422` is written in `guardar`’s `return`; in Flask’s guide, what the library answers on its own is 400. **Smallest test:** change `limpiar` to use square brackets, start the server again and send number 8: 400 arrives. Then leave it as it was. **What it took:** asking who chooses the code.

## The correct ones that resemble them

- **1** is what submission 3 and the screen gave. For `required`, a space is already something.
- **2** separates two things that often get mixed up: protecting the database and deciding what’s accepted.
- **4** is about reloading, as 3 is about going back, and it’s correct: here the `POST` is repeated, but it doesn’t meet the rules. That’s why there’s no need for a 303 after an error.
- **6** is also about rows from the earlier version, and it’s correct: adding a rule doesn’t correct what got in without it. You can see it in `sin-reglas.db`, which still has its “Terraza” row.
- **8** is the idea of the class. The page’s list is a help; the server’s, the rule.
- **9** is correct: 422 is a choice. What breaks something is changing it without telling anyone.

Shortcuts don’t work: there are pairs with both correct and others with only one, and the wrong ones are neither the longest nor the shortest.

> **Source:** that reloading after a 303 doesn’t repeat the submission, from “Temporary responses to unsafe requests”, in [Redirections in HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/); the 400 for a missing field, from “The Request Object”, in Flask’s [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The case is our own, and the three tests were run in the lab’s.
