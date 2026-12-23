---
original: acc7def49608
---
# The session: from sign-in to sign-out

The lab for class 9 of Web and application security: a fictional repair workshop, in Flask, that cannot cut off a session. You need Python 3.10 or later and a connection once, to install Flask. No `sudo` is needed. The accounts and the data are fictional. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller09`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. The practice says what each file does. `python3 momentos.py` tries a copy of the cookie at eight moments of the session.
4. With the environment active, `sh check.sh FOLDER` reviews your application and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

The tests and the checker use Flask’s test client: they open no port. `servir.py` is optional and listens only on `127.0.0.1:8018`. This copy is not to be published on the internet: its flaws are part of the class.

The checker works on a temporary copy and with databases of its own. Each line starts with `bien` (fine) or `FALLA` (failure):

- **The application (`La aplicación`):** it signs in, copies cookies, moves the clock forward, signs out and changes the password. It looks at who stays in and who does not. It accepts `SameSite` as `Lax` or as `Strict` and any cookie name that starts with `__Host-`.
- **Your tests (`Tus pruebas`):** they have to pass with your application. Then it makes thirteen changes to it, one at a time, and with each one some test has to fail. The changes use the `sesiones` table and the SHA-256 hash as they come: do not change them.

A “Todo bien” (all fine) does not check your predictions or your explanations, or what a browser does with the cookie.

What this copy has and does not have: passwords are kept with a slow hash, failed attempts have to wait, each client sees only their own repairs and there are security headers. It has no uploaded files and no account recovery. The passwords in `apoyo.py` have a fast hash, only so that the tests do not take long.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs and checks that `check.sh` accepts correct versions and rejects those that do not comply. It has the answers: do not use it as a reference for the exercise.
