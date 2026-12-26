---
original: 35f142686284
---
# The news: the component that makes the backups stops getting fixes

**Everything here is fictional.** In the case, today is Monday 11 January 2027.

`copias/copiar.py` wasn’t born in the association. Years ago, Simón downloaded it from the page of a person who publishes it for free. Today that page says:

> On 31 January 2027 I stop maintaining this program. I won’t send any more fixes. As far as I know, it works well.

## What you have

- The `copiar.py` in your copy is no longer the published one: you changed it in phase 3, and that fix stayed in your project only.
- No flaw is known in the published version.
- The program uses a single outside component, Python’s `sqlite3` module. Python and SQLite keep getting fixes.
- `copiar` and `abrir_copia`, in `conexion.json`, say which programs run. If you switch programs, change that line and the tests use the new one.

## What can be done with 8 hours

| Measure | Hours | What it is |
| --- | --- | --- |
| `revisar-la-copia` | 2 | A separate program that opens the latest backup and warns if it is no good |
| `hacerla-propia` | 4 | Keep `copiar.py`: write down where it came from, what you changed, who maintains it and what to check when Python changes |
| `reemplazarla` | 6 | Write another program and stop using this one |
| `seguir-igual` | 0 | Wait without changing anything, with a date to look at it again |
| `revisar-todo` | 2 | Run everything again and correct the paperwork. **Always included** |

A measure of your own counts if you justify its cost in section 2 of `decision.md`, by name.

## What isn’t known

- Whether anyone will carry on maintaining the program.
- Whether a flaw ever appeared and was fixed without saying so.
- When something will change in Python or SQLite that breaks it.
