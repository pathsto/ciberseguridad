---
original: e74298d6b204
---
# The repairs form, in Flask

Fictional case. A small application for a housing cooperative: whoever lives there asks for a repair with a form, and it’s kept in an SQLite database. It comes without rules: it saves whatever arrives. You write ten submissions, a program that sends them, the rules and the response.

You need Python 3.10 or later, a browser and the Internet to install Flask once. No special permissions or accounts are needed. The server listens only on `127.0.0.1`. The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The version you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `laboratorio.py` | Builds your copy and checks your submissions, your rules, your route, your program and your table. |

In your copy, `trabajo`:

| File | What it is |
| --- | --- |
| `app.py` | The application. In part 4 you change `guardar`. |
| `reglas.py` | The areas, `limpiar` and the place for your function `revisar`. |
| `envios.py` | Your ten submissions. |
| `enviar.py` | The program that sends them without opening the page. You complete `mandar`. |
| `envios.txt` | Your table: what you expected, what arrived and what stopped each one. |
| `base.py` | The tables and the queries. `python base.py crear`, `contar` and `ver`. There’s no need to change it. |
| `templates/`, `static/` | The three pages and the style sheet. You change `nuevo.html`. |
| `requirements.txt` | Flask and its packages, with the version and the hashes, the fingerprints of each published file. |

`preparar.sh` and `check.sh` do the same as `laboratorio.py preparar` and `laboratorio.py revisar`, for those who use Bash. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and solve the practice: don’t open them before you finish.

## Using it

From this folder, on Linux or macOS:

```sh
python3 laboratorio.py preparar en
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python base.py crear
python -m flask --app app run --host 127.0.0.1 --port 8057
```

On Windows, the environment is created with `py -m venv .venv` and activated with `.venv\Scripts\activate`.

The server is closed with Ctrl-C. In another terminal, in `trabajo` and with the environment activated:

```sh
python enviar.py
python base.py contar
python ../laboratorio.py revisar
```

`en` leaves the table and the messages in English; without it, they come out in Spanish.

## If something fails

- **`No module named flask`** or “This Python doesn’t have Flask”: the environment isn’t activated in that terminal. Activate it again.
- **`No matching distribution found`** when installing: your Python may be older than 3.10. Check with `python --version`. If you have a newer one, delete `.venv` and create the environment with that one; if not, carry on with the saved output.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the system package `python3-venv` is missing. Installing it requires administrator permissions. If you don’t have them, carry on with the practice’s saved output.
- **On Windows, PowerShell won’t run `activate`**: there’s no need to activate it. Type `.venv\Scripts\python` instead of `python` in each command.
- **`pip` says that the packages don’t match the hashes** (`DO NOT MATCH THE HASHES`): the file that arrived isn’t one of those in the list. Don’t install it some other way. Try on another network and, if it happens again, carry on with the saved output.
- **`Address already in use`**, or on Windows an error accessing the port: another program is using 8057, or an earlier server was left open. Close it, or change the number in the command and in `DIRECCION`, at the beginning of `enviar.py`.
- **`no such table: arreglos`**: the database hasn’t been created. With the server closed, `python base.py crear`, in `trabajo`.
- **“Is the server running?”**: `enviar.py` found nobody at that address. Start the server in another terminal.
- **`NotImplementedError: mandar`**: you haven’t written that function in `enviar.py` yet.
- **You changed a file and everything is still the same**: close the server and start it again.
- **A 500 after adding your rules**: the cause is in the server’s terminal, on the last line of the error. `IntegrityError` means that something the database doesn’t accept reached it. `UndefinedError` and `TemplateSyntaxError` are about the template.
- **The row count doesn’t add up**: you may have sent the batch twice, or one on its own. Close the server, rename `arreglos.db`, run `python base.py crear` and repeat that part.
- **On Windows, it won’t let you rename `arreglos.db`**: some program has it open. Close the server.
- **You want to start over**: rename `trabajo` and run `preparar` again. In the new folder you have to create the environment and the database again.

## Maintenance

`bash probar.sh` needs Linux or macOS, the Internet and port 8057 free: it builds an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It tests the checker with valid and invalid versions and compares the practice’s saved output with the run’s. If it finds `chromedriver` or `geckodriver`, it sends the ten submissions from Chrome or Firefox, without a window; if not, it says so and carries on.

The hashes in `requirements.txt` are the ones PyPI publishes for the files of those versions, without the ones that are only for Python 3.9.
