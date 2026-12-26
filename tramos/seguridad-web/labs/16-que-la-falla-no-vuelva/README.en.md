---
original: 8ecb916a2909
---
# Keeping the flaw from coming back

The lab for class 16 of Web and application security: a fictional repair workshop, in Flask, with one cause repeated in several routes. You need Python 3.10 or later and a connection once, to install Flask. No `sudo` is needed. The accounts and the data are fictional. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller16`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. `python3 -m unittest discover -s pruebas` runs all the tests.
4. `python3 buscador.py` reads the code and flags places to look at. It does not need Flask.
5. With the environment active, `sh check.sh FOLDER` reviews your application, your searcher and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.
6. From your folder, `python3 fallas.py poner NEW_FOLDER --en` sets up the rehearsal in part 5, and `python3 fallas.py comparar FOLDER` shows the answers. In both commands, write this lab’s path in front of `fallas.py`.

`banco.py`, `registro_nuevo.py` and `probar.py` have the answers: do not open them before you finish.

The tests and the checker use Flask’s test client: they do not open any port. This copy has flaws on purpose: do not publish it on the internet.

The checker works on a temporary copy and with its own databases. Each line starts with `bien` (fine) or with `FALLA` (fails):

- **The application** (`La aplicación`): each account reaches what is its own and gets 404 for what is not, with nothing changing in the database. Exporting may reject the request or show only the account’s own repairs.
- **The searcher** (`El buscador`): it gives it a sample with six functions and looks at which ones it names.
- **Your tests** (`Tus pruebas`): they have to pass with your application. Then it breaks the application in twelve ways, one at a time, and with each one some test has to fail. There are eleven if you have not added the invoice yet.

A “Todo bien” (all good) does not check your table, your notes or your verdict, and it does not say there are no other flaws.

`fallas.py` chooses five flaws out of ten for the class. With `--evaluacion` it chooses five out of another eight and puts together a log with statements to decide on. It takes your tests and your searcher to the new folder, not your application. The `.fallas` file keeps which ones came up, encoded so that you do not read them by accident; it is not a secret.

What this copy includes: passwords, sessions, account recovery, permissions by role, photos, security headers, an origin check, a simulated agent, prices from a simulated supplier and a log. The emails and the suppliers never leave your machine. The cookie goes without `Secure` only in the tests, because there is no HTTPS there.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs and checks that `check.sh` and `fallas.py` accept correct versions and reject the ones that do not comply.
