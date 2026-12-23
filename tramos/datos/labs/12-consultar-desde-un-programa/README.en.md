---
original: c9070d759ddd
---
# Querying from a program

The lab for class 12 of Data and databases. You need Python 3.10 or later, with SQLite 3.37 or later, which comes inside it. No `sudo`, no connection and no database to install. The case and the data are fictional. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy the programs in `inicial/` to a folder of your own, for example `datos12`, and work there. The practice says what each one does.
2. `python3 crear_base.py` builds `agrupacion.db` from scratch in that folder. If it already existed, it replaces it.
3. Once you have the six functions of `prestamos.py`, run `sh check.sh FOLDER`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What it expects from `prestamos.py`:

- `abrir(ruta)`: a connection with foreign keys turned on.
- `buscar_socio(con, apellido)`: a list of `(id, nombre, apellido)` with that exact surname, ordered by `id`.
- `registrar_prestamo(con, socio_id, equipo_id, nota)`: saves the loan and subtracts one, or saves nothing and lets `IntegrityError` out. It returns the loan’s `id`.
- `abrir_solo_lectura(ruta)`: a connection that cannot write.
- `equipos_disponibles(ruta, minimo)`: a list of `(nombre, disponibles)`, ordered by name.
- `socios_ordenados(con, columna)`: a list of `(id, nombre, apellido)`, by `nombre` or by `apellido` and, in a tie, by `id`. With any other text, `ValueError`.

The checker uses its own databases, in a temporary folder. If you left loose lines in `prestamos.py`, outside the functions, they run too and may change your database: remove them first. Each line starts with `bien` (good) or `FALLA` (fails). “Todo bien” (all good) does not check your predictions or your explanations.

Maintenance: `sh probar.sh` takes the programs published in the class, runs them, compares their output with the solution’s and checks that `check.sh` accepts that solution and rejects twelve versions that fall short. It contains the answers: do not use it as a reference for the exercise.
