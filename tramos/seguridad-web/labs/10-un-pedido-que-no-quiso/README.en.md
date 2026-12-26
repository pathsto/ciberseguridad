---
original: 5d54d86243a9
---
# Two defences against another page’s request

The lab for class 10 of Web and application security: a fictional repair shop, in Flask, that changes an account’s email and notices without looking at which page the request came from. You need Python 3.10 or later, a browser and a connection once, to install Flask. No `sudo` needed. The accounts and the data are fictional.

1. Copy `inicial/` to a folder of your own, for example `taller10`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. The practice says what each file does. The defences go in `taller/proteccion.py`.
4. With the environment active, `sh check.sh FOLDER` reviews your application and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

`servir.py` listens only on `127.0.0.1:8018`, and `otra_pagina.py`, only on `127.0.0.1:8019`. This copy isn’t to be published on the internet: it has flaws on purpose. The other page sends requests only to that shop and doesn’t look at the cookies it receives. The tests and the checker use Flask’s test client and open no port.

The checker works on a temporary copy and with its own databases. Each line starts with `bien` (fine) or `FALLA` (fails):

- **The application:** no `GET` changes data. A request with the correct token is rejected if `Sec-Fetch-Site` isn’t `same-origin`, or if it’s missing and `Origin` isn’t the shop’s. One from the application’s own page is rejected with no token, or with an empty, old or altered one, or one from another account or another session. The shop’s forms have to keep working. It accepts any name for the field and any way of making the token, if it behaves like that.
- **Your tests:** they have to pass with your application. Then it makes eleven changes to it, one at a time, and with each one at least one has to fail.

It doesn’t open a browser or look at your tables.

What this copy has and hasn’t: accounts sign in with a random password, and sessions are in the database, with their expiry times. Changing the email doesn’t ask for the password again: in a real application it would be advisable, and here it’s left like that so as to look at one thing only. Signing out closes only that browser’s session. It has no comments, files or account recovery.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs and checks that `check.sh` accepts correct versions and rejects those that don’t comply. If it finds `chromedriver` or `geckodriver`, it also sends the requests from Chrome and from Firefox, with no window. It takes about six minutes, because it waits over two in each browser. It has the answers: don’t use it as a reference for the exercise.
