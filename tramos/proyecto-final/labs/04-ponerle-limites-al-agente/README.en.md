---
original: 2209c5b56fdc
---
# Set limits on the agent: La Percha Andariega

The lab for phase 4 of the Integrative final project. It uses the fictional organization from phase 1, in `../01-conocer-la-organizacion`. You need Python 3.10 or later and nothing else: no `sudo`, no connection, no model. The agent has a fake model, a program that returns requests already written in a script.

1. `ficha.en.md` has what the organization decided, the names the scripts use and how each one has to end.
2. `python3 correr.py COPY` runs the eight scripts in `guiones/` and shows what changed in the database and the notices. Each one runs on a duplicate: your copy doesn’t change. With `--guion 05` it runs one, with `--guiones FOLDER` it runs yours and with `--dejar FOLDER` it keeps the duplicates.
3. `plantillas/agente` has the program that carries out the requests, ready to call your limits. One comes solved. `plantillas/en` has the files for your submission.
4. `sh check.sh YOUR_COPY YOUR_SUBMISSION` checks everything. Without `sh`, for example on Windows: `py comprobar.py YOUR_COPY YOUR_SUBMISSION`. It takes less than a minute.

The checker works on duplicates. It checks:

- that the eight scripts and yours end the way they have to, with everything that was waiting approved;
- that three of the improper ones don’t get through with another message either, one with no order in it: the limit looks at the request, not at the words;
- that an approval works once, for one action and with a Loans account;
- that the logs say who acted, on whose behalf and who approved;
- that the agent’s two normal-use tasks still work;
- that some test fails when each limit is removed.

It doesn’t know whether your table is good or whether what you explain is true: that’s validated with the practice’s checklist. The other eight normal-use tasks need the website and are run with `uso_normal.py`.

`estados.json` has the answers for the eight scripts: it’s the same as the end of the case sheet.

Maintenance: `sh probar.sh` builds the reference version with the solution’s code, compares the published outputs, runs normal use with the website open on `127.0.0.1` and checks that `check.sh` accepts other correct solutions and rejects those that don’t comply.
