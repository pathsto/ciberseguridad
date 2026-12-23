---
original: 78e52b0e6237
---
# When data becomes a command

The lab for class 5 of Web and application security: a fictional repair workshop, in Flask, with five functions that join data to a command. You need Python 3.10 or later and a connection once, to install Flask. No `sudo` is needed. The accounts and the data are fictional. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller05`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. The practice says what each file does. The flaws are in `taller/consultas.py` and in `taller/etiquetas.py`.
4. `python3 explorar.py` shows the command each function builds. It does not need Flask.
5. With the environment active, `sh check.sh FOLDER` reviews your application and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

The tests and the checker use Flask’s test client: they open no port. `servir.py` is optional and listens only on `127.0.0.1:8018`. This copy has flaws on purpose: it is not to be published on the internet. The test texts change how many rows come back or create an empty file in a temporary folder.

The checker works on a temporary copy and with databases of its own. Each line starts with `bien` (fine) or `FALLA` (failure):

- **The application (`La aplicación`):** it sends ordinary data, which has to keep working, and data that must not change the command. An unknown order can be rejected, with 400 or 422, or replaced with one of your own. The label program is called without a shell.
- **Your tests (`Tus pruebas`):** they have to pass with your application. Then it makes nine changes to it, one at a time, and with each one some test has to fail. On Windows there are eight: the `shell=True` one is skipped.

A «Todo bien» (all fine) does not check your table or your explanations, and does not say that there are no other flaws.

What this copy has and does not have: accounts sign in with a random password, there are sessions in the database, permissions by role, validation when a repair is logged and security headers. It adds one table, `filtros`. It has no uploaded files and no account recovery; the `restablecimientos` table is empty. The cookie goes without `Secure` only in `servir.py` and in the tests, because there is no HTTPS on your machine.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs and checks that `check.sh` accepts correct versions and rejects those that do not comply. It has the answers: do not use it as a reference for the exercise.
