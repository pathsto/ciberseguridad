---
original: 5c91025d5aa0
---
# Phase 6 case sheet: 6 hours for fixes

**Everything is fictional:** the people, the hours and the costs. They belong to the exercise and are no use for estimating real work. This sheet adds to `percha/ficha.en.md`, the one from phase 1.

## How much time there is

With the tests done, Olga got **6 hours** to fix whatever turns up. It’s a cap: you can use less. Each fix goes in whole or not at all.

**`volver-a-probar` (test again), 1 hour, is included whenever you fix anything.** It means repeating the four tests, normal use and the tests from earlier phases. That leaves 5 for fixes.

The hours are for fixing. Writing the rules, the tests and the findings isn’t counted here.

## What each fix costs

The cost includes making the change and running the test that found it. The first twelve are the measures from phase 2 and cost the same. You don’t need the ones you’ve already done.

| Fix | Hours | What is done |
| --- | --- | --- |
| `prestamo-del-grupo` | 4 | The website shows each loan only to its group and to the team |
| `aceptar-prestamos` | 2 | Only a Loans account can accept a request |
| `carpeta-del-equipo` | 3 | The shared folder no longer opens with group accounts |
| `revisar-cuentas` | 3 | Each account is confirmed with Olga and the one that doesn’t belong is removed |
| `busqueda-segura` | 4 | The search sends the text separately from the database query |
| `texto-escapado` | 2 | What a group writes is shown as text |
| `pedidos-propios` | 5 | The website rejects requests that come from another page |
| `copia-completa` | 5 | The backup also includes the latest things saved |
| `copia-privada` | 2 | Backups can be read only by the account that makes them, the old ones too |
| `secreto-nuevo` | 5 | The session secret is changed and kept out of the code and the notes |
| `claves-con-hash` | 8 | The database keeps a salted hash of each password, not the password |
| `reglas-de-red` | 10 | The computer at the premises accepts only the connections it needs |
| `salir-cierra-la-sesion` | 4 | “Salir” (sign out) closes the session on the server and not only in that browser |
| `tope-de-intentos` | 3 | After several wrong passwords, the account waits a while |
| `limite-del-agente` | 3 | One of the agent’s limits is added or corrected |
| `volver-a-probar` | 1 | Everything is repeated after fixing |

You can add a fix of your own if you explain why it costs what you say. Compare it with a similar one in the table.

## What doesn’t fit

Whatever isn’t fixed is accepted by someone, with their name and until when. In the association, the person who accepts a risk is Olga. It can be until a date or until an event that can be seen.
