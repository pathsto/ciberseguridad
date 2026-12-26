---
original: e8a76ab01a8d
---
# Someone else’s text in five places

The lab for class 6 of Web and application security: a fictional repair workshop, in Flask, that shows someone else’s texts without minding the place where they land. You need Python 3.10 or later, a browser and a connection once, to install Flask. No `sudo` is needed. The accounts and the data are fictional, and the agent is simulated. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller06`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. The practice says what each file does. The flaws are in `taller/templates/reparacion.html`, `taller/templates/resumen.html`, `taller/static/pagina.js` and in `pagina` and `resumir`, in `taller/reparaciones.py`.
4. With the environment active, `sh check.sh FOLDER` reviews your application and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

The tests and the checker use Flask’s test client: they open no port. `servir.py` opens the workshop on `127.0.0.1:8018`, with a database that is deleted when you stop it. **This copy is not to be published on the internet**: it has flaws on purpose. The test texts only try to change the title on the tab.

The checker works on a temporary copy and with databases of its own. Each line starts with `bien` (fine) or `FALLA` (failure):

- **The application (`La aplicación`):** it loads texts with and without signs in each place, and looks at whether they read the same and whether the page gains no elements or attributes. In the photo, `https` and `http` are linked, and nothing else. It reads `pagina.js` and looks for functions that treat a text as HTML; it does not run it, so the comment is checked in the browser.
- **Your tests (`Tus pruebas`):** they have to pass with your application. Then it makes seven changes to it, one at a time, and with each one some test has to fail.

A «Todo bien» (all fine) does not check your predictions or your explanations.

What this copy has and does not have: accounts sign in with a random password, there are sessions in the database, permissions by role and security headers. The content policy does not limit scripts, because it would hide the class’s flaws. It has no uploaded files and no account recovery; the `restablecimientos` table is empty. The cookie goes without `Secure` only in `servir.py` and in the tests, because there is no HTTPS on your machine.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs and checks that `check.sh` accepts correct versions and rejects those that do not comply. If it finds Chrome or Firefox with their WebDriver program, it also opens each page and looks at the title; if not, it says that this part was not tested. It has the answers: do not use it as a reference for the exercise.
