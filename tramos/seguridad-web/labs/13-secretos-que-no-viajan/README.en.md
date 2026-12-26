---
original: c1a507291ae7
---
# Secrets that do not travel with the code

The lab for class 13 of Web and application security: a script creates on your machine a Git repository with four leaked keys, and a simulated service says which ones it accepts. You need Git 2.28 or later, Python 3.10 or later and a connection once, to install Flask. No `sudo` is needed. The keys are invented and come out at random; the accounts and the data are fictional. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller13`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. `python3 preparar.py` creates `repo/`, `copia/`, `servicio.json` and `muestras.json`. The practice says what each one is.
4. With the environment active, `sh check.sh FOLDER` reviews everything. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

The simulated service does not use the network: it stores in `servicio.json` each key’s hash and whether it is valid. The tests and the checker use Flask’s test client, which opens no port. `servir.py` is optional and listens only on `127.0.0.1:8018`. This copy has flaws on purpose: it is not to be published on the internet.

The checker never shows a key. Each line starts with `bien` (fine) or `FALLA` (failure):

- **The service (`El servicio`):** the four keys that leaked are revoked, and `claves.env` has three new ones that are valid.
- **The repository (`El repositorio`):** there are no keys in today’s files or in the log, the changes are in a commit and the history has none that is still valid. The revoked ones can stay in the history.
- **Your detector (`Tu detector`):** it flags a service key in any line and does not flag ordinary lines. It is not asked to be right about every sample.
- **The application (`La aplicación`):** it works with its keys, does not show them and does not start if one is missing, empty or the example one. It can stop with any error, as long as it names which one it is.
- **Your tests (`Tus pruebas`):** they have to pass with your application. Then it adds seven flaws to it, one at a time, and with each one some test has to fail.

A «Todo bien» (all fine) does not check in what order you did things or your table, and does not say that there are no other secrets.

What this copy has and does not have: there are sessions in the database, permissions by role, validation when a repair is logged and security headers. It has no uploaded files and no account recovery; the `restablecimientos` table is empty. The cookie goes without `Secure` only in `servir.py` and in the tests, because there is no HTTPS on your machine.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs and checks that `check.sh` accepts correct versions and rejects those that do not comply. It has the answers: do not use it as a reference for the exercise.
