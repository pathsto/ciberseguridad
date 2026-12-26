---
original: 83072f671122
---
# Investigate, contain and recover: La Percha Andariega

The lab for phase 8 of the Integrative final project. It builds an invented incident in a separate copy of the fictional organization from phase 1, in `../01-conocer-la-organizacion`. You need Python 3.10 or later and nothing else: no `sudo`, no connection. The programs’ messages are in Spanish.

1. `ficha.en.md` says what is known at the start, what each log can see and what each word in the submission means.
2. `python3 armar.py --numero 27 --destino caso` builds the incident. The same number gives the same case. If the folder exists, it leaves it alone; `--forzar` deletes it and builds it again.
3. `plantillas/en` has the five tables and the notice you’re going to fill in.
4. `python3 huellas.py FOLDER` writes the SHA-256 of each file. With `--comparar huellas.txt` it says what changed.
5. `python3 juntar.py FOLDER` shows the five logs in a single list, with the file and the line. It takes `--desde` (from), `--hasta` (until) and `--con` (containing). With `--horas` it says in which hours each source’s signal is missing.
6. `python3 consultar.py DATABASE` checks a database on a duplicate and counts its rows. With a query in quotes, it answers it.
7. `python3 cortar.py PERCHA clave ACCOUNT` sets a new password; `python3 cortar.py PERCHA secreto`, a new secret. `python3 cortar.py PERCHA probar ACCOUNT --evidencia EVIDENCE` says whether the earlier session and password still get in.
8. `python3 recuperar.py PERCHA recuperacion.csv --ensayo` shows what it would change in the database. Without `--ensayo`, it changes it.
9. `sh check.sh CASE EVIDENCE SUBMISSION` checks everything. Without `sh`, for example on Windows: `py comprobar.py CASE EVIDENCE SUBMISSION`.
10. `python3 respuesta.py CASE SUBMISSION` tells you what the program put in and compares it with yours. **It shows the answer**: run it at the end.

The checker looks at whether:

- the evidence matches its hashes and is the case as it was when built;
- every file and line you cite exists, and the one for a fact is from the moment the row says;
- the hours in which a source didn’t log have a “not known” row;
- there are three explanations, one verdict per statement, and complete decisions and notice;
- the database has what you expected, nothing else changed and normal use passes. That runs on a duplicate, with the website on `127.0.0.1`.

It doesn’t say whether you understood what happened. `respuesta.py` shows that, and what no program can see is validated with the checklist in the practice.

`armar.py` and `resumen.py` contain how each incident is built. If you’re doing the phase, don’t open them until you finish.

`para-profundizar/` is optional. It has a text that imitates a suspicious program. It isn’t a program: there is nothing to run.

Maintenance: `sh probar.sh` builds the reference submission with the tables from the solution, compares the published output, tests the cut-off and the recovery with other numbers, and checks that `check.sh` accepts other valid submissions and rejects the ones that don’t meet the requirements.
