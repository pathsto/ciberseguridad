---
original: b561c1ce49a6
---
# Solution: the notes of whoever closed the routes

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. The rule takes care of one route, and the data is written from two.** `editar` also saves to the table of repairs, and customers can use it. With `tecnico_id` among their editable fields, Alma assigns through there. **Evidence:** `REGLAS["editar"]` includes customers, and `COLUMNAS` accepts `tecnico_id` if it is a number. **Smallest test:** add `"tecnico_id"` to the customer’s fields and run the tests. `asignar` with a customer stays green, and `campo='tecnico_id', rol='cliente'` fails: the database changed. **What it took to notice:** asking which routes write that data, not what the function is called.

**5. A table compared with itself does not contradict itself.** If someone writes by mistake that `tecnico` sees the costs, the application allows it and the matrix expects it. **Evidence:** what is expected and what the application does come from the same place. **Smallest test:** build the matrix from `REGLAS`, add `"tecnico"` to the rule for `costos` and run the tests: they all pass. With the matrix written separately, `ruta='costos', quien='tecnico'` fails. **What it took to notice:** seeing that maintaining a single table is convenient, and that warning about a mistake in it needs another one. The first half of the note is reasonable; the promise at the end is not kept.

**8. The signature says nobody touched it, not that it is still true.** The role in the cookie is the one from the moment of sign-in. **Evidence:** in part 5, with the role taken from the session, Cora got `200` after it was taken away from her. **Smallest test:** open a session, change the role in the database and repeat the request with that same session: `403` reading the database, `200` reading the session. **What it took to notice:** looking for a case where the two values differ. With freshly opened sessions they always match, and the two versions look the same.

## The correct ones that look like them

- **1** and **2** describe the same function from two sides, and both are true. In 1, denying by default makes no exceptions. In 2, the response goes out before reaching `asignar`.
- **4** separates permission over the function from permission over the item. Note 3 also talks about two places, but it assumes that one takes care of what the other does.
- **6** is correct: they are two different questions, and each half says what gets in if one is missing.
- **7** is correct and is the other side of 8: the session is still open, and what changed is the role that is read.
- **9** is correct: `cambia` says whether the value changed in the database. Rejected or ignored, it does not change.
