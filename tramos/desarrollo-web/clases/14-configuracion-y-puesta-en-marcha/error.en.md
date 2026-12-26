---
original: 84cf9cba4aef
---
# The installation note

Fictional case. Dante prepared the repairs application as in the practice, with `ARREGLOS_COOKIE_SECURE` limited to `true` or `false`, `/estado` reading the `arreglos` table and `*.db` in `.gitignore`. They leave this note for whoever installs it. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d do and what you expect to see. For the correct ones, write what supports them.

> **Note for installing the repairs**
>
> 1. The variables you set with `export` hold in that terminal and in whatever you start from it.
> 2. If you change `ARREGLOS_PUERTO` with the server running, the server moves to the new port.
> 3. If `ARREGLOS_DATABASE` is missing, the server stops before handling the first request.
> 4. In `servir.py`, `host` is unnecessary: by default, Waitress listens only on `127.0.0.1`, as we want.
> 5. `git clone` doesn’t copy your `arreglos.db`: you have to run `crear_base.py` in the clone.
> 6. A README is tested if it’s enough in a new clone, even if you use your usual terminal.
> 7. That `/estado` answers 200 doesn’t guarantee that a new repair can be stored in the database.
> 8. Two instances with different databases can use the same code, without changing anything in it.
> 9. With the database renamed, the 500 error page doesn’t say what the file was called.

Whoever installs the application will follow this note to the letter: what you don’t correct, they’ll do.
