---
original: 000000000000
---
# Solution: the guide to failures

The wrong ones are **2**, **4** and **8**.

## The three wrong ones

**2. The log tells what the server did, not what arrived.** **Evidence:** in part 3, the log has `arreglo guardado`, no failures, and the agent said “no answer”. **Smallest test:** repeat that case with `--demora 4` and look at both things, `agente.py` and `buscar.py`. **What it took:** asking where each program is looking from. The server never found out that nobody was waiting any more on the other side.

**4. The sign-in form carries the password.** **Evidence:** in part 2, `prueba-123` was in `formulario`, not in the headers. **Smallest test:** in a copy of the folder, add the form, make a mistake on purpose when signing in and look for `prueba-123` in the log. **What it took:** following each secret to the place it travels through. The cookie and the token go in headers; the password doesn’t.

**8. A 500 says that the program stopped, not at which moment.** **Evidence:** in `api_cargar`, after `guardar_arreglo` it still has to log, look up the repair and build the JSON. If any of that fails, a 500 arrives and the row is there. That’s why the agent doesn’t delete `pendiente.json` on a 500. **Smallest test:** in a copy, put `raise RuntimeError("prueba")` right after `guardar_arreglo`, run the agent and look at `filas.py`: a 500 and one repair. **What it took:** finding the `commit()` and seeing what is left after it.

## The correct ones that look like them

- **1** also talks about what doesn’t appear in the log, and it’s correct: the function handles `InternalServerError`, and a 404 isn’t one.
- **3** is correct, and differs from 4 in the route: `2026-12-05 11:40` arrived in the error’s text, without anyone logging it. It wasn’t a secret; it could have been.
- **5** is correct: without the file, the key goes with the program.
- **6 and 9** come from the same line, `UNIQUE (creado_por, clave_operacion)`, and both are correct. NULL doesn’t clash with NULL, and the account is part of what can’t be repeated.
- **7** is correct: the title, the detail and the area are compared, not the status.

Shortcuts don’t work: there’s a pair with both correct, and the wrong ones are neither the longest nor the shortest.

> **Source:** the case is our own. That a 500 can arrive with the row stored, and that the form takes the password to the log, was tested in CI with the lab.
