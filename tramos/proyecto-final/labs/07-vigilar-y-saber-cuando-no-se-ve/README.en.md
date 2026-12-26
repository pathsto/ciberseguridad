---
original: 9663a1c1e93c
---
# Watch, and know when you can’t see: La Percha Andariega

The lab for phase 7 of the Integrative final project. It builds two weeks of invented logs for the fictional organization from phase 1, in `../01-conocer-la-organizacion`, and runs the rules you write on them. You need Python 3.10 or later and nothing else: no `sudo`, no connection.

1. `ficha.en.md` says what is in the logs, which table they go into and which three types of problem to look for.
2. `python3 armar.py --numero 27 --destino quincena` builds the logs. The same number gives the same ones. If the folder exists, it doesn’t touch it; `--forzar` deletes it and builds it again.
3. `plantillas/` has what you’ll complete: `leer.py`, one reader per source; `reglas.py` and `casos.json`, with a worked example; and in `plantillas/en`, the tables and the texts.
4. `python3 vigilar.py FOLDER SUBMISSION` turns the logs into the table, counts what couldn’t be read, shows the hours with no signal and runs your rules. It also works on your copy’s logs. With `--salida FOLDER` it saves the tables.
5. `python3 casos.py SUBMISSION` runs the three cases for each rule.
6. `python3 medir.py FORTNIGHT SUBMISSION` compares your alerts with what the program planted. **It shows the answers**: run it at the end.
7. `python3 hueco.py FORTNIGHT --fuente web --desde 2026-11-12T14 --horas 5 --destino FOLDER` makes a duplicate without those hours.
8. `sh check.sh FORTNIGHT SUBMISSION` checks everything. Without `sh`, for example on Windows: `py comprobar.py FORTNIGHT SUBMISSION`.

The checker looks at:

- whether your readers reject what can’t be read, don’t reject what can, and take each item from where the case sheet says;
- whether each rule passes its three cases, and whether one depends both on what the agent said and on what changed in the database;
- whether everything runs again with another number;
- whether, with five hours of the agent or the database removed, the gap shows and no rule accuses anyone over a missing line;
- whether the cap is set and the tables and texts are complete.

It doesn’t say how often your rules are right or whether what you wrote is true: `medir.py` shows the first, and the second is validated with the practice’s checklist.

`comprobar.py` and `armar.py` contain how each line is read and how each problem is built. If you’re doing the phase, don’t open them until you finish.

Maintenance: `sh probar.sh` builds the reference submission with the solution’s code, compares the published outputs, opens the website on `127.0.0.1` to try a rule on the copy itself and checks that `check.sh` accepts other correct solutions and rejects those that don’t comply.
