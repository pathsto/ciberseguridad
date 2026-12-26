---
original: 51577febca28
---
# A week with the answer kept aside

The lab for the integrated review of Detection and security operations. A program builds at random a week of logs for the Amancay Mobile Library (Biblioteca Rodante Amancay), which is fictional: it plants a real problem, an allowed activity that looks like it, a rule that fails and a gap in one source. It keeps the answer aside and shows it only when you ask.

**What you need:** Linux or macOS, with Bash and Python 3.9 or later, which already brings SQLite. It doesn’t ask for `sudo`, installs nothing and doesn’t use the network. On Windows, WSL will do, the Linux that gets installed inside Windows.

```sh
cd ciberseguridad/tramos/deteccion/labs/15-repaso-integrador
bash preparar.sh 15
```

The number decides the week: the same one always gives the same week, and another one, another. It goes from 1 to 999999. If `trabajo/` already exists, `preparar.sh` doesn’t touch it: rename it with `mv trabajo semana-15`.

**Don’t open `armar.py`, `reglas.py`, `revisar.py`, `probar.py` or `probar.sh` before you finish:** they have the answers.

## What’s in `trabajo/`

| File | What it is |
| --- | --- |
| `semana.db` | The SQLite database, with the logs already normalized |
| `registros/` | The four files it came from. An event’s `id` is the file and the line |
| `reglas/` | `R1.sql`, `R2.sql` and `R3.sql`. One fails |
| `pruebas.csv` | The cases they were tested with |
| `antes.md` | What you expect to see before each step: step, what I expect, what I saw, what I changed |
| `fuentes.csv`, `unir.sql`, `casos.csv`, `cierres.csv`, `linea.csv`, `preguntas.csv`, `nota.md` | What you fill in |
| `respuesta.guardada` | The answer, in a format that can’t be read at a glance |

`nota.md` has seven headings: what is known, with its ids; what isn’t known, and why; what I did and at what time; what must not be touched; whether it’s escalated, and by which criterion; next step; who carries on and when it’s reviewed.

## The commands

```sh
python3 semana.py consulta "SELECT * FROM permisos"
python3 semana.py consulta trabajo/unir.sql
python3 semana.py alertas
python3 semana.py probar
python3 semana.py preguntas en
bash check.sh forma
bash check.sh
python3 semana.py respuesta en
bash check.sh regla
```

`consulta` runs a query and can’t change the database. `alertas` runs the rules that are in `trabajo/reglas/`. `probar` runs the tests. `check.sh forma` checks that your files can be read, without saying whether they’re right; `check.sh` compares them with the answer, and `check.sh regla` reviews the fix and the tests. A dash in a table is an empty value (NULL).

The programs’ messages are in Spanish. “bien” means right; “FALTA”, something is missing; “ojo”, a remark that isn’t a mistake; “FALLA … se espera avisa y salió no”, that test fails: an alert was expected and none came out; “Pasan todos”, all pass; “se lee”, the file can be read; “Todavía no”, not yet.

When something doesn’t match, `check.sh` adds a hint. The most frequent ones:

- **«hay N horas sin señal que no están en tu lista»:** there are N hours without a signal that aren’t on your list. Count distinct hours, not rows.
- **«tu lista tiene N horas que sí tienen señal»:** your list has N hours that do have a signal.
- **«N filas de más» / «faltan N eventos»:** the join has N extra rows, or N events are missing.
- **«junta alertas de asuntos distintos»:** that case puts together alerts about different matters.
- **«no lo cubre»:** that permission doesn’t cover it.
- **«se te escapó la conexión»:** you missed the connection that went out afterwards.
- **«la hora corregida no da»:** the corrected time doesn’t come out. If the clock runs fast, subtract.
- **«revisá si el orden es seguro o dudoso»:** review whether the order is sure or doubtful.
- **«el hueco quedó sin decir»:** the gap wasn’t stated. See whether all the signals for those hours are there.

## The tables

| Table | A row says |
| --- | --- |
| `eventos` | An event: `id`, `hora` (time), `hora_llegada` (arrival time), `fuente` (source), `equipo` (machine), `actor`, `en_nombre_de` (on behalf of), `accion`, `objeto`, `resultado`, `origen` (origin), `original`, `repite` (repeats) |
| `esperadas` | This source on this machine has to send logs |
| `identidades` | In this source, this `nombre` (name) belonged to this `identidad` between `desde` (from) and `hasta` (until) |
| `permisos` | This identity can do this action, on this machine, on this object, between `desde` and `hasta`. `destino`, if present, says where it can be sent. `anotado` is when it was written down |
| `destinos` | The library usually connects to this destination, between `desde` and `hasta` |
| `relojes` | This machine’s clock runs this many seconds fast (`adelanta`; if negative, slow), with this margin of error (`margen`) |
| `periodo` | The start and the end of the week |

- Times are in UTC, as each machine’s clock marked them. In every period, `desde` is included and `hasta` isn’t; an empty `hasta` means it’s still valid.
- **Signal:** each source on each machine sends one an hour, with `accion` «señal», even when nothing happens.
- The other actions are `ingreso` (login), `salida` (end of session), `cambiar` (change), `exportar` (export), `leer` (read) and `conexión` (connection). The results are `éxito` (success), `fallo` (failure) and `desconocido` (unknown). `socios` are the members, and `/socios/`, the folder with their records.
- `origen` is the address someone acted from, if the line states it. Flows carry no account: their name is the address, and you look it up with `COALESCE(actor, origen)`, which uses the second one if the first is empty.
- `en_nombre_de` carries the number of the permission the agent used, if the line states it.
- `repite` keeps the `id` of the first identical line, leaving aside the arrival time. It may be a batch sent twice.
- `mostrador (compartida)` is an account used by several people.

Addresses: 10.4.1.21 is `puesto-1`, where Irene Paz and the `mostrador` account work; 10.4.1.22, `puesto-2`, Rocío Vera’s; 10.4.1.23, `puesto-3`, Tomás Luna’s; 10.4.1.30, `archivos`, where the `copias` service runs; and 10.4.1.40, `agentes`, where the AI agent `asistente-catalogo` runs. The database and the record files are on `catalogo`.

## The library’s rules

- Reading or exporting members’ data needs a permission written down in `permisos`. The list is complete. A permission applies if everything matches: identity, machine, action, object, destination and time.
- **Escalate** when someone read or exported members’ data without a permission that covers it.

## The cards for the rules

They say what each rule **has to do**. The queries in `reglas/` should meet them.

- **R1, many failures and then a login.** It raises an alert for a successful login if, in the previous 600 seconds, the same account failed five times or more on the same machine. Exactly 600 seconds counts. It doesn’t matter which address the failures came from, or whether the line doesn’t state it. Repeated lines and failures with the same time as the login don’t add up; if five is only reached with them, the output is `dudoso` (doubtful).
- **R2, the agent reads many member records.** It raises an alert when the `agente` source reaches 30 distinct files from `/socios/` successfully read in 3600 seconds. Exactly 3600 seconds counts. One row is enough, at the read that reaches it. It doesn’t matter whether the reads carry a permission: that gets investigated later.
- **R3, members’ data is read and a connection goes out.** It raises an alert for a connection to a destination that isn’t usual if, from the same address and in the previous 3600 seconds, `socios` was exported or a file from `/socios/` was read, successfully. From 0 to 3600 seconds, both ends count. “Usual” means that it’s in `destinos` and was valid at that time. A repeated connection doesn’t raise another alert. It doesn’t see a read that doesn’t state which address it came from.

A rule returns two columns: `id`, that of the event it raises the alert for, and `salida`, with `avisa` (alert) or `dudoso` (doubtful).

## How to fill in each file

- **`fuentes.csv`:** one line for each stretch without a signal: `fuente,equipo,desde,hasta`. Whole hours, like `2027-03-01T14:00:00Z`; `hasta` is the first hour that has a signal again.
- **`unir.sql`:** a query that returns `id` and `identidad`, with one row for each event that isn’t a signal.
- **`casos.csv`:** `lugar,caso,alertas,motivo` (place, case, alerts, reason). In `alertas` go the `id`s, separated by spaces. Each alert, in a single case.
- **`cierres.csv`:** `caso,salida,permiso,escalar,citas` (case, outcome, permission, escalate, citations). In `salida`: `real problem`, `allowed activity`, `wrong rule` or `cannot be determined`. In `permiso`, the number of the one that covers it completely, or `none`. In `escalar`, `yes` or `no`. In `citas`, the `id`s you rely on. `real problem` means that it happened and no permission covers it: it doesn’t claim bad intent.
- **`linea.csv`:** `id,hora_corregida,orden,nota` (id, corrected time, order, note). The time can go as `14:05:00`. In `orden`, `first` on the first line and then `sure` or `doubtful`, relative to the line above.
- **`preguntas.csv`:** the answer is `yes`, `no` or `cannot be known`. In `evidencia`, an `id` or what you looked at.
- **`pruebas.csv`:** lines with the same `regla` (rule) and the same `caso` make up one test. `veces` (times) and `cada` (every) repeat the line that many times, every so many seconds, and `{n}` in `objeto` puts a different number in each one. `equipo` can be left empty. In `espera` (expected) goes `avisa` (alert), `dudoso` (doubtful) or `no`. In the tests, `habitual.example` is a valid destination, `vencido.example` was removed the month before and any other one isn’t on the list.

The programs accept commas or semicolons. If a text has commas, put it in double quotes.

## If something fails

- **“No such file or directory”:** you’re not in the lab folder. `pwd` shows which one you’re in.
- **«no encuentro semana.db» (I can’t find semana.db):** `bash preparar.sh 15` is missing.
- **«tiene 5 datos y van 4» (it has 5 values and there should be 4):** that line has an extra comma, or a text with commas isn’t in quotes.
- **«SQLite no pudo correr la consulta» (SQLite couldn’t run the query):** the message says what the problem is near.
- **«la regla tiene que devolver las columnas id y salida» (the rule has to return the columns id and salida):** check the names in the last `SELECT`.
- **`check.sh` says an alert is missing:** `casos.csv` takes the ones the rules give **as they came**. If you’ve already fixed one, don’t add the new one there.
- **You broke a rule and don’t know how to go back:** rename `trabajo/`, build the week with the same number and copy the file.

## Maintenance

`bash probar.sh` solves the practice’s week with what is published in the solution, compares the outputs published in both languages with the real ones and builds a week of each possible kind: a problem from an account or from the agent, with each way of breaking a rule. In all of them it checks that the broken rule stays silent only about what it has to, that `check.sh` accepts valid answers written in different ways and that it rejects the wrong ones.
