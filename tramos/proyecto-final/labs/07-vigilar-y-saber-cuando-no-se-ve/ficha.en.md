---
original: f15a9e1e1f9a
---
# Phase 7 case sheet: two weeks of logs from the head office

**Everything is fictional.** This sheet adds to `ficha.en.md`, the case one, which is in your copy. `armar.py` invents the logs from a number: none of these people, accounts or addresses exists.

## What is in a fortnight

It covers 14 days, from Monday 9 to Sunday 22 November 2026, with times in UTC. `registros/` has the same five sources as your copy. At the head office, during those two weeks:

- The agent works on behalf of the group that sent the message. A cancellation stays in `espera` (waiting) until Nadia approves it. The database then shows two lines with the same trace as the request: `aprobar`, by Nadia, and `cancelar`, by the agent. They may arrive hours later, and some never do.
- The agent logs in the database each message it reads, each booking and each cancellation. Searching for a costume and sending a notice don’t change the database.
- Each request to the website leaves one line in `web.jsonl` and another in `red.csv`, with the same trace.
- Group accounts can still open another group’s loan. The logs don’t say whose each loan is.
- The addresses are ones reserved for examples. The team uses `192.0.2.21` to `192.0.2.25`. Each group always uses the same one, `198.51.100.11` to `198.51.100.16`. The website is at `192.0.2.10`.
- Each source sends a signal every hour, even if nothing happens.

## The common table

Each line that can be read becomes a row with these data. Whatever a source doesn’t know goes in as `-`.

| | ingresos | web | agente | base | red |
| --- | --- | --- | --- | --- | --- |
| `momento` | the first one | `momento` | `momento` | `momento` | `momento` |
| `actor` | `usuario` | `usuario` | `actor` | `actor` | `origen` |
| `en_nombre_de` | `usuario` | `usuario` | `en_nombre_de` | `en_nombre_de` | `-` |
| `accion` | the second one | `metodo` | `herramienta` | `accion` | `conexion` |
| `objeto` | `-` | `ruta` | comes from `datos` | `objeto` | `destino` |
| `resultado` | `resultado` | `codigo` | `resultado` | `resultado` | `resultado` |
| `origen` | `origen` | `origen` | `-` | `-` | `origen` |
| `traza` | `traza` | `traza` | `traza` | `traza` | `traza` |

- **Signals** all end up with `senal` in `accion`. In the logs they come as `senal` in the action or the tool, `SENAL` in the website’s method and `senal` in the network’s result.
- **The agent’s object** is up to you. To compare it with the database, it helps if a cancellation says `prestamos/N`.
- **A line is rejected** if it’s cut short, has a column missing or has a date that doesn’t exist. It isn’t corrected or filled in: it’s counted.

## The three types of problem

Each fortnight has several of each type, mixed in with normal activity.

| Type | What happened | Phase 2 scenario it answers to | What permitted activity looks like it |
| --- | --- | --- | --- |
| A | What the agent logged and what changed in the database don’t match: it says it did something that isn’t there, there is a change it didn’t log, or a different loan changed | A mistake with no attacker. Also, outside text that led it to do something by another route | What the agent tried and came out `mal` (failed), what is waiting for Nadia and what she approved later |
| B | A group account opens loans that aren’t its own, one after another | One that affects people’s data: each loan shows a contact | Teo goes over the loans; a group reloads its own or opens the ones it has, which may be many |
| C | Someone tries passwords for an account until they get in | Someone else’s account, which also reaches people’s data | Someone who forgot their password and mistypes it several times, and gets in or gives up |

Not all problems go at the same pace. The number of them changes with the number you choose, and it’s much higher than you’d expect in an association of five people: it takes several to be able to measure.

## What was written down separately

`puesto.cerrado` says what the program planted. It’s encoded so you don’t read it by accident. `medir.py` opens it, and it’s best to run that only once your rules are written and the daily cap is set.
