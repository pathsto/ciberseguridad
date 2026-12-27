---
original: dfa265718d45
---
# Reviewing costs too: how many alerts fit in a shift

Fictional case. At Termas del Tatú Azul, a hot springs resort, Elsa Barrios has 480 minutes per shift for alerts. An agent leaves her a proposal for each one: all of them have to be reviewed and one in five redone. You’ll work out how many fit, how far it holds and what to do on the day 300 arrive. **There’s no model:** a program makes the alerts, always the same ones, and the minutes and prices are invented. No program connects to anyone.

You need Python 3.9 or later. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tested it there.

## The files

| File | What it is |
| --- | --- |
| `cuentas.py` (counts) | The three calculations and the rule you complete |
| `revisar.py` and `check.sh` | They test what you wrote with numbers from another invented place |
| `correr.py` | Runs the days of the case through your calculations |
| `comun.py` | The case’s numbers and the alerts. You don’t need to change it. Reading it before part 5 tells you which alerts were a problem |

`probar.sh` and `probar.py` are for whoever maintains the class: leave them for the end.

## What each function has to do

- **`por_alerta(revisar, a_mano, cada)`** (per alert) returns the minutes each alert takes with the agent: reviewing it, plus its share of redoing one in `cada`.
- **`tope_revisar(turno, llegan, a_mano, cada)`** (review limit) returns how many minutes reviewing can take, at most, for them all to fit. If it’s less than zero, return it like that.
- **`no_cierran(dias)`** (don’t balance) returns a list with the number (`dia`) of each day that doesn’t balance, with no repeats and in any order. If they all balance, the empty list. A day doesn’t balance if:
  - `esperaban + entraron` (waiting + came in) isn’t equal to `atendidas + cerradas + quedan` (handled + closed + left), or
  - `esperaban` isn’t equal to `quedan` of the previous day in the list. This isn’t asked of the first one.
- **`regla(alerta)`** (rule) returns a value, and the alert with the smallest goes first. It can be a number, a text or several values in parentheses, always in the same form. If two tie, the one that arrived earlier goes first. Any order is valid, if it always gives the same for the same alert and doesn’t change with `texto`.

Don’t round the minutes: two decimals are accepted, fewer aren’t.

Each alert is a dictionary with `id`, `dia` (day), `hora` (time), `equipo` (machine), `importancia` (importance), `repetida` (repeated), `tipo` (type) and `texto` (text). `importancia` goes from 1 to 3, and 3 is the highest. `repetida` is how many that machine has had that night, counting this one.

## What `correr.py` shows

| Command | What it shows |
| --- | --- |
| `python3 correr.py en` | An ordinary day, by hand and with the agent, and the two limits |
| `python3 correr.py en cuenta 150 2` | The same with other alerts per day and other minutes of review |
| `python3 correr.py en pico` | The day with 300 and the three ways out |
| `python3 correr.py en cola` | Where the peak’s problems end up with your rule |
| `python3 correr.py en cola caja` | The same, if the noise targets another machine: `bar`, `caja`, `consultas`, `contable`, `correo`, `lavadero`, `recepcion` or `spa` |
| `python3 correr.py en tope` | The peak day with three spending caps |
| `python3 correr.py en tope 600` | The same, with the cap you choose |

Without `en`, the output is in Spanish.

The program assumes that every alert takes the average, that the 300 are already there when the shift starts and that the agent makes its proposals in your rule’s order. On a real day none of that is so even.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Use `cd` to enter this lab’s folder.
- **“isn't written yet”** or **“it returned nothing”**: the function has no `return`, or you didn’t save the file.
- **`IndentationError` or “cannot be loaded”**: a line has the wrong indentation. Inside a function it’s four spaces, and four more for each `for` or `if`.
- **`KeyError`**: a name in square brackets doesn’t exist. They go in quotation marks and with no accents.
- **`TypeError` with `None`** in `no_cierran`: the first day has no previous day. Ask `if anterior is not None` first.
- **“the values can't be compared”**: the rule sometimes returns a number and sometimes a text. It always has to be the same form.
- **The usage message appears**: a name is misspelled or there’s a number too many.
- **You want to start again**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs the code the solution publishes in a temporary folder, in both languages, and compares the outputs with those in the practice. It also tests other correct versions, versions that have a mistake and the solution’s three rules. It reads `clases/12-revisar-tambien-cuesta`. It runs as a regular user and with no network.
