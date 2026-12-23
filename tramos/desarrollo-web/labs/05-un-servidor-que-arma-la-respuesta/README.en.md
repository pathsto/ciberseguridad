---
original: 6f53749f8a11
---
# The repair pages, in Flask

Fictional case. A small application for a housing cooperative: a list of repairs and the page of each one. You write the two routes and complete the two templates; the HTML is already made.

You need Python 3.10 or later, a browser and the Internet to install Flask once. No special permissions or accounts are needed. The server listens only on `127.0.0.1`. The commands say `python3`; on Windows, type `py`. With the environment activated, `python` on every system.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The version you start from. Don’t work here, but in the copy that `preparar` leaves. |
| `laboratorio.py` | Builds your copy and checks your application and your table. |

In your copy, `trabajo`:

| File | What it is |
| --- | --- |
| `app.py` | The application, with the place for your routes. |
| `datos.py` | The repairs, in a list. There’s no need to change it. |
| `templates/`, `static/` | The two pages and the style sheet. |
| `pedir.py` | Makes a request and shows the code and the HTML that arrived. |
| `pedidos.txt` | Your table of the six requests. |
| `requirements.txt` | Flask and its packages, with the version and the hashes. |

`preparar.sh` and `check.sh` do the same as `laboratorio.py preparar` and `laboratorio.py revisar`, for those who use Bash. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and solve the practice: don’t open them before you finish.

## Using it

From this folder, on Linux or macOS:

```sh
python3 laboratorio.py preparar en
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app run --host 127.0.0.1 --port 8051
```

On Windows, the environment is created with `py -m venv .venv` and activated with `.venv\Scripts\activate`.

The server is closed with Ctrl-C. In another terminal, in `trabajo` and with the environment activated:

```sh
python pedir.py GET /arreglos
python ../laboratorio.py revisar
```

`en` leaves the table and the messages in English; without it, they come out in Spanish.

## If something fails

- **`No module named flask`** or “This Python doesn’t have Flask”: the environment isn’t activated in that terminal. Activate it again.
- **`No matching distribution found`** when installing: your Python may be older than 3.10. Check with `python --version`. If you have a newer one, delete `.venv` and create the environment with that one; if not, carry on with the saved output.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating the environment: the system package `python3-venv` is missing. Installing it requires administrator permissions. If you don’t have them, carry on with the practice’s saved output.
- **On Windows, PowerShell won’t run `activate`**: there’s no need to activate it. Type `.venv\Scripts\python` instead of `python` in each command.
- **`pip` says that the packages don’t match the hashes** (`DO NOT MATCH THE HASHES`): the file that arrived isn’t one of those in the list. Don’t install it some other way. Try on another network and, if it happens again, carry on with the saved output.
- **`Address already in use`**, or on Windows an error accessing the port: another program is using 8051, or an earlier server was left open. Close it, or change the number in the command and add it at the end of `pedir.py`, for example `python pedir.py GET /arreglos 8052`.
- **You changed a file and the page is still the same**: close the server and start it again.
- **`500 INTERNAL SERVER ERROR`**: your program stopped. The cause is in the server’s terminal, on the last line of the error. `TemplateNotFound` and `TemplateSyntaxError` are about the template. `UndefinedError` says that the template uses a name the function didn’t pass to it.
- **`IndentationError`**: the routes go inside `create_app`, with four spaces.
- **You want to start over**: rename `trabajo` and run `preparar` again. In the new folder you have to create the environment again.

## Maintenance

`bash probar.sh` needs Linux or macOS and the Internet: it builds an environment in a temporary folder, installs what `requirements.txt` says and runs the code the class publishes, in both languages. It tests the checker with valid and invalid versions and compares the practice’s saved output with the run’s. If it finds `chromedriver`, it opens the pages in Chrome, without a window; if not, it says so and carries on. `PUERTO=8060 bash probar.sh` changes the port.

The hashes in `requirements.txt` are the ones PyPI publishes for the files of those versions, without the ones that are only for Python 3.9.
