---
original: b4d2f733df44
---
# Solution: notes for whoever looks after the map library

The wrong ones are **2**, **6** and **8**. The tests were run with PostgreSQL 17 on Debian 13.

## The three wrong ones

**2. The agent can’t record an already approved one either.** Its privilege to add is on two columns, `mapa` and `socio`. **Evidence:** in `\dp`, its line with `a` is in the column of per-column privileges, and only for those two. **Minimal test:** with `agente`, `INSERT INTO pedidos (mapa, socio, estado) VALUES (3, 13, 'aprobado')` gives `42501`. The same statement without `estado` gives `00000`. **What was needed:** asking whether `INSERT` was given on the table or on some columns. With `GRANT INSERT ON pedidos TO agente`, the note would be true.

**6. The privilege is there; what’s missing is the member.** The attempt got as far as the foreign key, the rule that asks for the request’s member to be in `socios`. **Evidence:** the code is `23503`, not `42501`, and the message names the constraint. **Minimal test:** with `agente`, `INSERT INTO pedidos (mapa, socio) VALUES (3, 13)` gives `00000`: the same privilege, with a member who exists. **What was needed:** reading the code before explaining the error.

**8. `GRANT` adds and doesn’t replace.** Repeating the other privileges leaves the one on `pedidos` as it was. **Evidence:** in `\dp` the line `lectura=r/propietario` is still there on `pedidos`. **Minimal test:** after repeating the other `GRANT`s, `SELECT * FROM pedidos` with `lectura` still gives `00000`. It’s taken away with `REVOKE SELECT ON pedidos FROM lectura`. **What was needed:** telling the loose `GRANT`s from the complete `permisos.sql` file. The file would work, because it starts with a `REVOKE ALL`.

## The correct ones that look like them

- **1** is correct. The view reads the table with the privileges of its owner, `propietario`.
- **3** is correct: `UPDATE 0` counts rows, and the code is `00000`.
- **4** is correct and talks about the same request as 3. The privilege is checked before looking for the row. `aplicacion` lacks `DELETE`, and that is enough for it to fail.
- **5** is correct. Only its owner and superusers act on a new table. PostgreSQL lets you change that with `ALTER DEFAULT PRIVILEGES`, and in this database nobody did.
- **7** is correct and looks like 6: both are errors that aren’t about privileges. The code is `42703`, a column that doesn’t exist.
- **9** is correct: the superuser bypasses the checks.
