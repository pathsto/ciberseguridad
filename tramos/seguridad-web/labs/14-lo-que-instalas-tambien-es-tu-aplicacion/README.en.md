---
original: bfc24e04ce7c
---
# What you install is your application too

The lab for class 14 of Web and application security: a small program that writes quotes, with four made-up packages. You need Python 3.10 or later, with `venv`. No `sudo`, no Flask and no connection are needed to install. The case, the people and the packages are fictional. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller14`, and work there.
2. The practice says what each file does. The flaw is in `requirements.txt`: it has versions and no hashes.
3. Always install with `--no-index`, in a virtual environment. On 26 December 2026 those names were not on PyPI, and someone could register them later.
4. `sh check.sh FOLDER` reviews your `requirements.txt` and your tests. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

`paquetes/` has the original wheels. `espejo/`, the mirror, has the same ones with one changed, which adds a line to the quote and does nothing else. All of them are built with `fuentes/armar.py`, which always gives the same bytes: the code they carry inside is in `fuentes/`.

The checker works in a temporary folder, offline, and does not touch your environments. Each line starts with `bien` (fine) or `FALLA` (failure):

- **The versions file (`El archivo de versiones`):** it installs with `--require-hashes` from the original packages, and `taller-plantillas` ends up in the fixed version. Then it changes the content of each package, one at a time, without changing its version: pip has to reject it. If any hash came from the mirror, it says so.
- **The application and your tests (`La aplicación y tus pruebas`):** both sheets come out right and your tests pass. Then it puts back the flaw from advisory A, with the number of the fixed version: some test has to fail. A test that looks only at the number does not notice.

A «Todo bien» (all fine) does not check your decisions or your list, and does not say that those packages have no other flaws.

Maintenance: `sh probar.sh` runs the commands published in the class, compares their outputs and checks that `check.sh` accepts correct versions and rejects those that do not comply. It has the answers: do not use it as a reference for the exercise.
