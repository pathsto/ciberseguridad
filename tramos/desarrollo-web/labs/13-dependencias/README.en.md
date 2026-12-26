---
original: 8f9f7a6a1ae0
---
# The repairs application’s dependencies

Fictional case. A small Flask application for a housing cooperative: the list of repairs, a page for each one and the form to request one. It already works. You pin its dependencies, repeat the installation offline and update two packages with their tests.

You need Python 3.10 or later, Git 2.28 or later and internet to download the packages from PyPI. You don’t need special permissions or an account, and no server is started. The commands say `python3`; on Windows, type `py`. With an environment activated, `python` on every system.

**The starting versions are earlier ones on purpose**, so that you can update them. Don’t use them in another project.

## The files

| File | What it is |
| --- | --- |
| `inicial/` | The version you start from. Don’t work here, but in the copy `preparar` leaves you. |
| `laboratorio.py` | Sets up your copy, with its Git repository, and checks your work. |

In your copy, `trabajo`:

| File | What it is |
| --- | --- |
| `requirements.txt` | The list of what has to be installed. It starts with one line. You change it. |
| `en-uso.txt` | What’s installed on the cooperative’s computer, with its versions. |
| `paquetes.txt` | Your table: who requests each package and what it’s for. |
| `huellas.py` | Adds to `requirements.txt` the hash of the files in a folder. |
| `mirar.py` | Makes seven requests to the application and shows the code of each response. |
| `app.py`, `esquema.sql`, `templates/`, `static/` | The application. |
| `test_arreglos.py` | What the application promises, in six tests. |

You create `venv-1`, `venv-2`, `venv-3`, `paquetes`, `paquetes-nuevos`, `aparte`, `sin-uno.txt` and `nuevas.txt`. Git doesn’t record them: they’re in `.gitignore`.

`mantenimiento.py` and `probar.sh` are for whoever maintains the class and they solve the practice: don’t open them before you finish.

## Using it

From this folder, on Linux or macOS:

```sh
python3 laboratorio.py preparar en
cd trabajo
python3 -m venv venv-1
source venv-1/bin/activate
python -m pip install -r requirements.txt
```

On Windows, the environment is created with `py -m venv venv-1` and activated with `venv-1\Scripts\activate`. To leave, `deactivate` on every system.

At the end, in `trabajo` and with `venv-3` activated:

```sh
python ../laboratorio.py revisar
```

`preparar en` leaves the table and the notices in English. The application’s texts are in Spanish.

## If something fails

- **`No module named flask`**: the environment isn’t activated in that terminal, or you haven’t installed anything in it yet. `python -m pip list` shows what it has.
- **On Debian or Ubuntu, `ensurepip is not available`** when creating an environment: the `python3-venv` system package is missing. Installing it needs administrator permissions. If you don’t have them, carry on with the practice’s saved output.
- **On Windows, PowerShell won’t run `activate`**: you don’t need to activate it. Type `venv-1\Scripts\python` instead of `python` in each command, with the number of the environment you need.
- **`Hashes are required in --require-hashes mode`**: one or more packages on the list have no hash. In part 4 that’s what you’re after. In any other part, look at which line the message names.
- **`THESE PACKAGES DO NOT MATCH THE HASHES`**: the file isn’t the one on the list. If you’ve just changed a version, its hash still has to be changed. If you haven’t changed anything, don’t install it some other way: delete the package folder, download them again and, if it happens again, carry on with the saved output.
- **`No matching distribution found`** with `--no-index`: that package isn’t in the folder in that version, or the file is for another Python version. All three environments are created with the same Python.
- **`No matching distribution found`** when downloading, with `--only-binary`: there’s no ready-made package for your system. Carry on with the saved output.
- **`huellas.py` says there’s no file**: the version in `requirements.txt` isn’t the one of the packages in that folder.
- **`mirar.py` gives 500 for request 6 before and after**: your Python is older than 3.10.7 and doesn’t have the maximum number of digits. The rest of the practice doesn’t change.
- **`Please tell me who you are`** when making a commit: you’re in another repository. `git rev-parse --show-toplevel` has to end in `trabajo`.
- **The checker says tests fail with the commit’s code**, and they pass for you: the fix was left out of the commit or went into a later one. If you’re still in time, `git commit --amend` adds what’s staged to the last commit.
- **Git’s output ends in `:`** and you can’t type: it’s a viewer. The space bar moves forward and `q` quits.
- **You want to start all over again**: rename `trabajo` and run `preparar` again.

## What the checker looks at and what it doesn’t

It asks pip, offline, whether it accepts your two lists with the packages in `paquetes` and `paquetes-nuevos`. It runs the tests, including the original ones, with the code of the commit that updates and with `main`'s. It accepts more than one hash per package, other limits that keep the promise, and the limit in the same commit or in an earlier one. It doesn’t know whether the “what for” in your table is right, or whether your message gives the reason.

## Maintenance

`bash probar.sh` needs Linux or macOS and internet. It does the practice with the commands the class publishes, compares the saved output with the run’s and tries the checker with valid and invalid answers. It installs in environments inside a temporary folder and starts no servers. If a newer version of a package has come out, the first saved output changes: the test says so and carries on.
