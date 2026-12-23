---
original: 13ffc9965f06
---
# The server cannot trust the screen

The lab for class 2 of Web and application security: a fictional repair workshop, in Flask, that saves what it is sent without checking it. You need Python 3.10 or later and a connection once, to install Flask. No `sudo` is needed. The accounts and the data are fictional. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller02`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. The practice says what each file does. The flaw is in `crear`, at the end of `taller/reparaciones.py`.
4. With the environment active, `sh check.sh FOLDER` reviews your application and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

The tests and the checker use Flask’s test client: they open no port. `servir.py` is optional and listens only on `127.0.0.1:8018`. This copy is not to be published on the internet: it saves whatever arrives on purpose.

The checker works on a temporary copy and with databases of its own. Each line starts with `bien` (fine) or `FALLA` (failure):

- **The application (`La aplicación`):** it sends submissions that have to get in and submissions that must not. It accepts code 400 and code 422. A changed cost can be rejected or replaced with the correct one.
- **Your tests (`Tus pruebas`):** they have to pass with your application. Then it makes seven changes to it, one at a time, and with each one some test has to fail.

A «Todo bien» (all fine) does not check your predictions or your explanations.

What this copy has and does not have: accounts sign in with a random password, there are sessions in the database, permissions by role and security headers. It has no uploaded files and no account recovery; the `restablecimientos` table is empty. The cookie goes without `Secure` only in `servir.py` and in the tests, because there is no HTTPS on your machine.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs and checks that `check.sh` accepts correct versions and rejects those that do not comply. It has the answers: do not use it as a reference for the exercise.
