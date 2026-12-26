---
original: 7dfae48088f8
---
# A change nobody expected: La Percha Andariega

The lab for phase 5 of the Final integrating project. It works on the `proyecto` folder you built in phases 1 to 4. You need Python 3.10 or later and nothing else: no `sudo`, no connection, no model. Git is needed to save the state before the news; the practice says what to do without it. The website opens on `127.0.0.1` only.

**Don’t open the `noticias` folder ahead of time:** `noticia.py` picks one piece of news at random and shows it to you.

All the programs run from `proyecto`, and their messages are in Spanish:

1. `python3 todo.py percha` runs everything your project knows how to test: normal use, your phase 3 tests, the phase 4 scripts and this phase’s tests. It ends with a summary (`resumen`). It also works on another copy, such as `ensayo`.
2. `python3 noticia.py etapa-5 --idioma en` opens the news. First it asks for a commit and for `antes.txt`. It leaves the news sheet in `etapa-5`, along with `antes/`, a duplicate of your copy. With `--menos modelo` that one is left out of the draw, and with `--cual copias` you choose it yourself.
3. `sh check.sh percha etapa-5` checks the submission. Without `sh`, for example on Windows: `py comprobar.py percha etapa-5`. It takes less than a minute.

`modelo_nuevo.py` goes with one of the news items: its sheet explains how to use it. `medidas.csv` repeats the hours in the four sheets. `plantillas/en` has the submission files.

The checker works on duplicates: your copy doesn’t change. It checks:

- that there are assumptions from all four phases, at least one of them fallen, and that the file where each one was written exists;
- that the hours are 8 or fewer, match the sheet and include the review;
- that `decision.md` has its five sections;
- that everything still works in your copy, except the tests you marked as `dropped`;
- that, if you changed the program, some new test fails in `antes/` and passes now;
- that the inventory, the arrows, the scenarios and the decisions still fit together;
- that `vuelta.txt` shows the same passing as before the news.

A line starting with `mirá` (look at this) doesn’t stop you. The checker doesn’t know whether you found the assumption that matters most or whether your decision is good: that is validated with the checklist in the practice.

Maintenance: `sh probar.sh` builds a project with the published solutions of phases 1 to 4, applies this phase’s four solutions, compares their output and checks that `check.sh` accepts other correct submissions and rejects the ones that fall short. `armar.py` and `probar.py` contain answers: don’t use them as a reference.
