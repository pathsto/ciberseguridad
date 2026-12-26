---
original: 40926ed6b780
---
# Failing without opening the door

The lab for class 15 of Web and application security: a fictional repair workshop, in Flask, that fails badly in three places and records too much. You need Python 3.10 or later and a connection once, to install Flask. No `sudo` is needed. The accounts, the passwords and the data are made up. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller15`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. The practice says what each file does. The flaws are in `permisos.py`, `trabajo.py`, `errores.py` and `registro.py`, inside `taller/`.
4. `python3 provocar.py` causes the three failures in a temporary workshop and shows what was left.
5. With the environment active, `sh check.sh FOLDER` reviews your application and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

The tests and the checker use Flask’s test client: they open no port. `servir.py` is optional and listens only on `127.0.0.1:8018`. This copy has flaws on purpose: it is not to be published on the internet.

The checker works on a temporary copy and with databases of its own. Each line starts with `bien` (fine) or `FALLA` (failure):

- **The application (`La aplicación`):** it loads lists of authorised accounts that cannot be read, makes each step of an operation fail, looks for internal data in the error pages and reads the log. It accepts other ways of meeting the rules of the practice: a transaction with `with con:` or with a single `commit`, the time ending in `+00:00` or in `Z`, or a message of your own when there are no spare parts.
- **Your tests (`Tus pruebas`):** they have to pass with your application. Then it makes eleven changes to it, one at a time, and with each one some test has to fail. If the application still has something to correct, this part waits.

A «Todo bien» (all fine) does not check your table or your explanations, and does not say that there are no other flaws.

What this copy has and does not have: accounts sign in with a random password, there are sessions in the database, permissions by role, validation when a repair is logged and security headers. It adds one table, `repuestos` (spare parts), and the `autorizadas` column in the repairs. It has no uploaded files and no account recovery; the `restablecimientos` table is empty. The cookie goes without `Secure` only in `servir.py` and in the tests, because there is no HTTPS on your machine.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs in both languages and checks that `check.sh` accepts correct versions and rejects those that do not comply. It has the answers: do not use it as a reference for the exercise.
