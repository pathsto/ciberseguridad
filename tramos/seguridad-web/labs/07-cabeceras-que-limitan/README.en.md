---
original: 6d93ed44fafa
---
# Headers that set limits on the browser

The lab for class 7 of Web and application security: a fictional repair workshop, in Flask, that shows comments without escaping and sends almost no security headers. You need Python 3.10 or later, a browser and a connection once, to install Flask. No `sudo` is needed. The accounts and the data are fictional. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller07`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. The practice says what each file does. The headers go in `taller/cabeceras.py`; the flaw is in `taller/templates/reparacion.html`.
4. With the environment active, `sh check.sh FOLDER` reviews your application and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

`servir.py` listens only on `127.0.0.1:8018`, and `otra_pagina.py`, only on `127.0.0.1:8019`. This copy is not to be published on the internet: it has a flaw on purpose. The tests and the checker use Flask’s test client and open no port.

The checker works on a temporary copy and with databases of its own. Each line starts with `bien` (fine) or `FALLA` (failure):

- **The application (`La aplicación`):** it sends thirteen requests, with 200, 303, 400, 403, 404, 405 and 500 responses, and looks at the headers of each one. In `script-src` it accepts the nonce, alone or with `'strict-dynamic'`. In `frame-ancestors` it accepts `'none'` and `'self'`. In `Referrer-Policy`, any value that does not send the path to another site. It also checks that the nonce changes, that your scripts carry it and that comments come out as text.
- **Your tests (`Tus pruebas`):** they have to pass with your application. Then it makes eight changes to it, one at a time, and with each one some test has to fail.

It does not open a browser: a «Todo bien» (all fine) does not say that the buttons work, and does not check your predictions or your tables.

What this copy has and does not have: accounts sign in with a random password, there are sessions in the database, permissions by role and validation on the server. It has no uploaded files and no account recovery; the `restablecimientos` table is empty. The cookie goes without `Secure`, because there is no HTTPS on your machine.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs and checks that `check.sh` accepts correct versions and rejects those that do not comply. If it finds `chromedriver` or `geckodriver`, it also opens the page in Chrome and in Firefox, with no window, at each stage of the practice. It has the answers: do not use it as a reference for the exercise.
