---
original: 8e33c1207e34
---
# Choose what to defend first

The lab for phase 2 of the Integrative final project. It has the case sheet with the 40 hours, the cost of twelve measures and what the team told you; the submission templates, and two programs. You need Python 3.10 or later, the copy of La Percha Andariega and your phase 1 submission. It doesn’t open the website, doesn’t use the network and doesn’t change your copy. Everything is fictional.

1. Read `ficha.en.md`. The same costs are in `medidas.csv`.
2. `plantillas/en` has the files you submit, empty.
3. `python3 ordenar.py PHASE_2` turns your ranges into hours a year and sorts them. With `--cambiar E3 veces 3 12` it shows the order if that range were different, without touching your files.
4. `sh check.sh YOUR_COPY PHASE_1 PHASE_2` reviews the submission. Without `sh`, for example on Windows: `py comprobar.py YOUR_COPY PHASE_1 PHASE_2`.

The checker looks at whether the pieces fit together:

- there are six scenarios or more, with the four conditions, and each piece of evidence starts with a file from your copy or from phase 1, or with this phase’s case sheet;
- each range has a minimum that isn’t above the maximum;
- the plan adds up to 40 hours or fewer, has six defences from four groups and the agent’s limits, and each measure answers a scenario that exists;
- each scenario has a decision, and what is postponed or accepted says who and until when;
- `plan.md` has its four parts written.

A line that starts with `AVISO` doesn’t stop the submission: it asks you to look at something again. It accepts tables separated with a comma, a semicolon or a tab, columns in any order and numbers with a comma or a point. It doesn’t know whether a range is reasonable or whether the decision is good: you validate that with the practice’s checklist.

Maintenance: `sh probar.sh` builds a copy of the case, runs what the class publishes, compares the outputs and checks that there is more than one possible plan and that `check.sh` accepts correct submissions and rejects those that don’t comply. It has answers for this phase: don’t use it as a reference for the exercise.
