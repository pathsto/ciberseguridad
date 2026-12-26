---
original: 4ae55cccfb26
---
# Solution: the notes for whoever comes next

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. It gives 403, not 404.** Renata sees repair 7: hiding that it exists makes no sense. **Evidence:** in the table, the row `vive`, `cambiar_estado`, `propio` says 403, and in `pedir_arreglo` the first question, whether they may view it, comes out as yes. **Smallest test:** `python pedir.py rsolis POST /arreglos/7/estado estado=cerrado`. **What it took:** separating “can’t view it” from “views it and can’t change it”.

**5. The check lets it through.** It looks at whether the route is listed and the person has signed in. The action `ver` is in `SOBRE_UN_ARREGLO`, so it leaves the question to the route, and that route doesn’t ask. **Evidence:** no repair appears in `controlar`. **Smallest test:** add a route that fetches the repair with `base.filas`, put it in `RUTAS` with `ver` and request number 13 with Renata’s account: a 200 arrives. Afterwards, delete it. **What it took:** asking what the check knows at that moment.

**7. It tests the function, not the application.** If the route doesn’t call `puede`, `test_funcion` passes all the same. **Evidence:** at the end of part 3, `test_funcion` passed and someone else’s repair could still be seen: it’s one of the ten rows that failed in part 4. **Smallest test:** in `ver_arreglo`, change `pedir_arreglo(persona, "ver", numero)` to `base.filas("SELECT * FROM arreglos WHERE id = ?", (numero,))[0]` and run the tests. `/arreglos/13` shows Renata Ismael’s repair and `test_pedidos` fails; `test_funcion` still passes. **What it took:** noticing which code each test runs.

## The right ones that look like them

- **1** is right and looks like 2: both talk about Renata and a 404, but Renata can’t view 13. The two 404s come from the same line.
- **3** is right: the last line answers for what nobody named, and the check asks the function about `listar`.
- **4** looks like 5 and is right: it talks about a route that **isn’t** listed. There the check asks nothing further.
- **6** is right: the server decides. An extra form is a nuisance, but it opens nothing.
- **8** is right: with no matching route, `request.endpoint` is `None` and the check lets Flask answer.
- **9** is right: `ver_formulario` and `cargar_arreglo` are already listed with `cargar`. What changes is who can do that action: `puede` and its row in the table, which now says yes and 303.

The shortcuts don’t work: 5 and 7 aren’t next to each other, there are similar ones where both are right, such as 3 and 4, and the wrong ones are neither the longest nor the shortest.

> **Source:** what happens when `before_request` returns `None`, from Flask’s [API](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The case is our own, and the three smallest tests were run in the lab’s test.
