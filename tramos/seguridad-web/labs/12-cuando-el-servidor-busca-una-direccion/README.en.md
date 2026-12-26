---
original: 9e41ccf0c874
---
# When the server fetches someone else’s address

The lab for class 12 of Web and application security: a fictional repair workshop, in Flask, with two functions that fetch an address written by someone else. You need Python 3.10 or later and a connection once, to install Flask. No `sudo` is needed. The accounts and the data are fictional. The programs keep their names and messages in Spanish; the practice explains them.

1. Copy `inicial/` to a folder of your own, for example `taller12`, and work there.
2. In that folder, `python3 -m venv .venv`, `. .venv/bin/activate` and `python3 -m pip install -r requirements.txt`.
3. The practice says what each file does. The flaw is in `taller/enlaces.py`.
4. `python3 direcciones.py` and `python3 explorar.py ficha` (or `agente`) work without Flask.
5. With the environment active, `sh check.sh FOLDER` reviews your application and your tests. Without `sh`, for example on Windows: `python comprobar.py FOLDER`.

**Nothing connects to anywhere.** `taller/red.py` is a simulated network: it answers with fixed data and records which address the server would have connected to. It is not an HTTP client and is no use for a real one. The names end in `.example`, an ending [reserved for examples](https://www.rfc-editor.org/rfc/rfc2606.html). The public addresses are from `192.31.196.0/24` and `2620:4f:8000::/48`, which IANA registers ([IPv4](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml), [IPv6](https://www.iana.org/assignments/iana-ipv6-special-registry/iana-ipv6-special-registry.xhtml)) as reachable over the internet for a DNS service: the documentation ones give false for `is_global`.

The tests and the checker use Flask’s test client: they open no port. `servir.py` is optional and listens only on `127.0.0.1:8018`, also with the simulated network. This copy has flaws on purpose: it is not to be published on the internet.

The checker works on a temporary copy and with databases of its own. Each line starts with `bien` (fine) or `FALLA` (failure):

- **The application (`La aplicación`):** it asks for ordinary links, which have to keep working, and for links with random internal addresses, written out and behind a name. It looks at what was connected to. When each request arrives, the simulation’s clock already shows 1000 seconds, as on a server that has been running for a while. For a rejection it accepts 400, 422 or 502. If a name has public and internal addresses, it can be rejected or only the public ones used.
- **Your tests (`Tus pruebas`):** they have to pass with your application. Then it swaps the two functions for versions with one defect, thirteen in all, and with each one some test has to fail. If a test of yours also fails with the version without defects, it warns you and does not count it.

A «Todo bien» (all fine) does not check your table or your explanations, and does not say that there are no other flaws. It does not test addresses that translate from IPv6 to IPv4, such as `64:ff9b::/96`.

What this copy has and does not have: accounts sign in with a random password, there are sessions in the database, permissions by role, validation when a repair is logged and security headers. It has no uploaded files and no account recovery; the `restablecimientos` table is empty. The cookie goes without `Secure` only in `servir.py` and in the tests, because there is no HTTPS on your machine.

Maintenance: `sh probar.sh` installs Flask in a temporary environment, runs the programs published in the class, compares their outputs and checks that `check.sh` accepts correct versions and rejects those that do not comply. It has the answers, and so does `comprobar.py`: do not use them as a reference for the exercise.
