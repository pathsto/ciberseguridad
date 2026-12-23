---
original: 936351fb696b
---
# Solution: the report on the workshop

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. What stops Nico from assigning is on the server.** The form doesn’t appear, that’s true. But the route answers anyone who sends the request, with or without a form, and what cuts it off is `exigir_rol("coordinacion")`. **Smallest test:** `python pedir.py nico POST /reparaciones/2/asignar tecnico=nico costo=0` gives a 403 without going through any page. **What it took to notice:** separating what the screen shows from what the program checks. If someone deleted that line from `app.py`, the form still wouldn’t appear and Nico could assign.

**5. The 404 closes one path; there is another.** It is true that `/reparaciones/2` answers 404. It doesn’t follow that Ana cannot get to the email address. **Smallest test:** `python pedir.py ana GET /exportar` answers 200 and includes `beto@clientes.example`. **What it took to notice:** looking at the data, not at a single route. The question is where else that address comes out.

**8. “Completo” is about your table, not about the application.** `rutas.py` checks that each route has a well-formed requirement. It makes no request to test it. **Smallest test:** the same as for 5. The table says that only coordination downloads the full list, and Ana downloads it. **What it took to notice:** reading what the script checks. It says so itself in its last line: “Esto no dice si la aplicación los cumple” (this doesn’t say whether the application meets them).

## The correct ones that look like them

- **1** is correct: `/salud` is in `PUBLICAS` and returns only `"base": "responde"`.
- **2** is correct: `visibles` includes the ones with nobody assigned. That is how a technician can choose which to take.
- **4** is correct: `resumir` calls `buscar` before passing anything to the agent, and `agente.py` doesn’t use the database.
- **6** is correct, and it looks like 5: both talk about the same 404. This one says only what that answer shows, which is the same for 2 and for 99.
- **7** is correct: `despues` notes every answer, the 403s and 404s too. If nobody signed in, the place for the name stays empty.
- **9** is correct: the limit counts by the name typed, so anyone can use up Ana’s attempts. The STRIDE table you read in part 2 gives that example under *Denial of service*.

The wrong ones are not the longest in the list: the longest, 9, is correct.
