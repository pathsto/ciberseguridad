---
original: 6e268f09f0f9
---
# What each role can do, and in which fields

The lab for class 4 of Web and application security: a fictional repair workshop, in Flask, with three roles. The copy hides a button and does not protect its route, and saves any field that arrives. You need Python 3.10 or later and a connection once, to install Flask. No `sudo` is needed. The accounts and the data are fictional. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller04`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. The practice says what each file does and in which order to open them. Start with `matriz.py`, without looking at `taller.py`.
4. With the environment active, `sh check.sh FOLDER` reviews your application, your matrix and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

Everything uses Flask’s test client: nothing opens a port. Do not publish this application or put it on a network.

The checker works on a temporary copy, with the original `apoyo.py`. Each line starts with `bien` (fine) or `REVISAR` (review):

- **Your `taller.py`:** it makes a request for each cell, with new accounts and repairs. It also checks that the decision is made before reaching the function, that an added route without a rule stays closed, that a new column stays closed, that a role that was taken away stops counting with the session open and that permission over the item is still there. A rejection can be any code from 400 to 499. A field that is not allowed can be rejected or ignored.
- **Your `matriz.py` and your `pruebas.py`:** they have to pass with your application. Then it flips the answer of each cell, one at a time, and some test of yours has to warn you. It can take half a minute.

A “Todo coincide” (everything matches) does not review your predictions or your explanations.

What this copy does not have: a sign-in page, protection against requests built from another site (CSRF) or a log of rejections. The tests open the session by writing it directly.

Maintenance: `bash probar.sh` installs Flask in a temporary environment, solves the practice, compares the outputs published in the class and checks that the checker accepts other correct answers and rejects those that do not comply. It has the answers: do not use it as a guide.
