---
original: 000000000000
---
# Signing in and recovering the account

The lab for class 8 of Web and application security: a fictional repair workshop, in Flask, that says who has an account, lets anyone try passwords without limit and sends weak recovery links. You need Python 3.10 or later and a connection once, to install Flask. `sudo` is not needed. The accounts and the data are fictional.

1. Copy `inicial/` to a folder of your own, for example `taller08`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. The practice says what each file does. The flaws are in `taller/cuenta.py`.
4. With the environment active, `sh check.sh FOLDER` checks your application and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

The tests and the checker use Flask’s test client: they open no port. `servir.py` is optional and listens only on `127.0.0.1:8018`. Messages are written to a file: no email is sent. This copy is not to be published on the internet: it has flaws on purpose.

The checker works on a temporary copy, with databases and clocks of its own. Each line starts with `bien` (fine) or with `FALLA` (failure):

- **The application** («La aplicación»): it compares what is seen with an account that exists and with one that does not, and tries the limit and the links. It looks at the cost of each hash, not only at how many there are. It accepts any notice text, any way of storing the token that does not leave it in plain view, and either rejecting or ignoring a name changed in the form.
- **Your tests** («Tus pruebas»): they have to pass with your application. Then it makes fifteen changes to it, one at a time, and with each one at least one test has to fail.

A «Todo bien» (all fine) does not check your predictions or your explanations.

What this copy has and what it does not: there are sessions in the database, permissions by role, form validation and security headers. It has no uploaded files, no account creation and no second factor. The cookie goes without `Secure` only in `servir.py` and in the tests, because there is no HTTPS on your machine.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs and checks that `check.sh` accepts correct versions and rejects the ones that do not comply. It contains the answers: do not use it as a reference for the exercise.
