---
original: a2ebfb9c1811
---
# Test what you defended, with authorisation: La Percha Andariega

The lab for phase 6 of the Integrative final project. It runs your tests on the initial version of the case and on your defended copy, and logs each run. You need Python 3.10 or later and nothing else: no `sudo`, no connection and no model. It works on the `proyecto` folder from the earlier phases.

**Everything happens on duplicates of your copy, with the website on `127.0.0.1`.** No program here goes through addresses or ports. Don’t point it at anything else: the authorisation in the case sheet covers only your copy.

From `proyecto`:

1. `python3 ronda.py inicial` runs `etapa-6/pruebas.py` on the initial version, freshly built with the same number as your copy. `python3 ronda.py percha` runs it on your copy. It also works with another folder, such as `ensayo`. With `--solo test_ALGO` it runs a single test, and with `--pruebas FILE`, another file.
2. `sh check.sh percha etapa-6` checks the submission. Without `sh`, for example on Windows: `py comprobar.py percha etapa-6`.

Each test ends in one of three ways: `ENCONTRÓ` (found), `nada` (nothing) or `NO CORRIÓ` (didn’t run). The third says nothing about the system: the test never got to look.

`ronda.py` adds one line per test to `etapa-6/bitacora.csv` and leaves in `etapa-6/registros` what each test wrote in the case’s five logs.

- `ficha.en.md` has the 6 hours and what each fix costs. `arreglos.csv` repeats the costs.
- `apoyo.py` is the base for your tests. It reuses `caso.py`, from phase 3.
- `ejemplo.py` and `ejemplo.en.md` are the fifth test, solved, with its finding.
- `plantillas/en` has the submission files.

The checker works on duplicates: your copy doesn’t change. It checks:

- that the rules have their seven sections;
- that there are at least four tests of the types the phase asks for, that they come from your scenarios and that today they give what the table says;
- that what `defendida` says is in the test log;
- that each test has found something at least once;
- that each finding has its five sections, names its test and has a decision;
- that the fixes fit in 6 hours and that their test no longer finds anything;
- that normal use passes.

A `mirá` doesn’t stop you. It doesn’t know whether a test fell short, whether the cause you wrote is the real one or whether you kept to the schedule: that is validated with the checklist in the practice.

Maintenance: `sh probar.sh` builds a project with the published solutions of the earlier phases, applies this phase’s solution, compares its outputs and checks that `check.sh` accepts other correct submissions and rejects the ones that don’t comply. If the phase 5 lab is there, it repeats this with each of its four pieces of news. `probar.py` contains answers: don’t use it as a reference.
