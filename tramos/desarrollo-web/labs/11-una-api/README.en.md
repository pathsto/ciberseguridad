---
original: 873ebff56dfe
---
# An API for the repairs, in Flask

Fictional case. A housing cooperative’s application already has pages, accounts and permissions. You write its contract and its API, and use it from a button on the page and from a simulated agent, which uses no model.

You need Python 3.10 or later, a browser and the Internet to install Flask once. No special permissions or accounts are needed. The server listens only on `127.0.0.1`. The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system.

The application’s names and messages are in Spanish: `arreglo` is a repair, `estado` its status (`nuevo`, `en_curso`, `cerrado`: new, in progress, closed), `titulo` its title and `sector` the part of the building.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The version you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `laboratorio.py` | Builds your copy and checks the contract, the API, your tests and the clients. |

In your copy, `trabajo`, these are the ones you’ll change:

| File | Part | What it is |
| --- | --- | --- |
| `contrato.txt` | 2 | The four operations and the cases |
| `cuentas.py` | 3 | Who is asking: the session and the token |
| `permisos.py` | 3 and 4 | What each role can do, and which action each route asks for |
| `api.py` | 4 | Your four routes |
| `reglas.py` | 4 | Which data is accepted, on the pages and in the API |
| `test_api.py` | 4 | Your three tests |
| `static/estado.js` | 5 | The “Marcar en curso” (mark as in progress) button |
| `agente.py` | 6 | The simulated agent |

And these don’t need changing:

| File | What it is |
| --- | --- |
| `app.py`, `base.py`, `esquema.sql`, `templates/` | The pages and the database, already done |
| `test_contrato.py`, `prueba.py` | One test for each case in `contrato.txt`, and what the tests share |
| `pedir.py`, `nuevo.json` | A program that makes a request and shows what arrived, and a repair to send |
| `requirements.txt` | Flask and its packages, with the version and the hashes |

`preparar.sh` and `check.sh` do the same as `laboratorio.py preparar` and `laboratorio.py revisar`, for those who use Bash. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and solve the practice: don’t open them before you finish.

## Using it

From this folder, on Linux or macOS:

```sh
python3 laboratorio.py preparar en
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app crear-base
python -m flask --app app run --host 127.0.0.1 --port 8111
```

On Windows, the environment is created with `py -m venv .venv` and activated with `.venv\Scripts\activate`.

The server is closed with Ctrl-C. In another terminal, in `trabajo` and with the environment activated:

```sh
python -m unittest test_contrato
python -m unittest test_api
python pedir.py POST /api/arreglos --token --json nuevo.json
python agente.py
python ../laboratorio.py revisar
```

To run a single test, for example the one for case 9: `python -m unittest test_contrato.Contrato.test_09`.

`preparar en` leaves the contract and the checker’s messages in English; without `en`, in Spanish.

`token-agente.txt` and the passwords are made up and only work on your database. Even so, don’t upload them anywhere: it’s the habit that helps when they’re real.

## If something fails

- **`No module named flask`** or “This Python doesn't have Flask”: the environment isn’t activated in that terminal. Activate it again.
- **`No matching distribution found`** when installing: your Python may be older than 3.10. Check with `python --version`. If you have a newer one, delete `.venv` and create the environment with it; if not, carry on with the saved outputs.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the system package `python3-venv` is missing. Installing it requires administrator permissions. If you don’t have them, carry on with the practice’s saved outputs.
- **On Windows, PowerShell doesn’t let `activate` run**: there’s no need to activate it. Type `.venv\Scripts\python` instead of `python` in each command.
- **`pip` warns that the packages don’t match the hashes** (`DO NOT MATCH THE HASHES`): the file that arrived isn’t one of those on the list. Don’t install it another way. Try on another network and, if it happens again, carry on with the saved outputs.
- **`no such table`**: the database hasn’t been created, or you created it in another folder. If an empty `arreglos.db` was left behind, delete it and run `crear-base`.
- **You lost the passwords**: delete `arreglos.db` and `token-agente.txt`, and run `crear-base` again. Any repairs you added are lost.
- **`Address already in use`**, or on Windows an error accessing the port: another program is using 8111, or an earlier server was left open. Close it, or change the number in the command. For `pedir.py` and the agent, put the same one in the variables `PUERTO` and `ARREGLOS_SERVIDOR`, for example `http://127.0.0.1:8112`.
- **You changed a Python file and everything is the same**: close the server and start it again. If you changed `estado.js`, reload the page.
- **The API gives 403 to everyone**: the function’s name isn’t in `ACCIONES`, in `permisos.py`.
- **The API gives 404 to everyone**: the route didn’t end up inside `agregar_api`, or the address isn’t the one in the contract.
- **`500`**: your program stopped. The cause is in the server’s or the tests’ terminal, on the last line of the error.
- **You want to start again**: rename `trabajo` and run `preparar` again. In the new folder you have to create the environment and the database again.

## Maintenance

`bash probar.sh` needs Linux or macOS and the Internet: it builds an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It tests the checker with valid and invalid versions, and compares the practice’s saved outputs with those of the run. If it finds `chromedriver`, it tests the button in Chrome, without a window; if not, it says so and carries on. `PUERTO=8120 bash probar.sh` changes the port; the next one is for Chrome.

The hashes in `requirements.txt` are the ones PyPI publishes for the files of those versions, without the ones that are only for Python 3.9.
