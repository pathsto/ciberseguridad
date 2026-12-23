---
original: c767b85d26df
---
# Eight tokens for one application

Fictional case. A rowing federation acts as the identity provider, and the application `botes` decides which tokens it accepts. It’s for deciding by hand, writing the check and comparing the two. Everything happens on your computer: no program opens a connection or needs an account.

You need Python 3.9.2 or later, on Linux, macOS or Windows, and the Internet just once, to install [PyJWT](https://pyjwt.readthedocs.io/en/stable/) and [cryptography](https://cryptography.io/en/stable/).

The programs and their output are in Spanish. The class explains each line you need.

## The programs

| File | What it does |
| --- | --- |
| `proveedor.py` | Creates a test key, issues eight tokens and shuffles them. It leaves them in `trabajo/`. |
| `leer.py` | Shows what the tokens say. It checks nothing. |
| `comprobar.py` | Decides whether `botes` accepts each token. Three steps are missing: you write them. |
| `check.py` and `check.sh` | Send fifteen new tokens to your `comprobar.py` and say which ones to review. |
| `comun.py` | What the others share. You don’t need to change it. |

`probar.sh` is for whoever maintains the class and it solves the practice: don’t open it before you finish. The `Dockerfile` is only for that too.

## Installing it

**On Debian 13**, with the system’s packages:

```sh
sudo apt install python3-jwt python3-cryptography
```

Where the class says `python`, type `python3`.

**On another Linux or on macOS**, from this folder, one command per line:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install --only-binary=:all: "PyJWT[crypto]>=2.10.1"
```

**On Windows**, with PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install --only-binary=:all: "PyJWT[crypto]>=2.10.1"
```

In each new terminal you have to activate the environment again with the second command.

Version 2.10.1 is the one in Debian 13. Don’t use 2.10.0: it compared the issuer wrongly, and 2.10.1 fixed it.

## The keys

`proveedor.py` saves no private key: it signs the eight tokens and forgets it. The keys use P-384 for now; it isn’t post-quantum. The tokens don’t work in any system. When you finish, delete the `trabajo` folder.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **On Debian or Ubuntu, the environment’s first command says `ensurepip` is not available**: the `python3-venv` package is missing. Install it with `sudo apt install python3-venv`, delete `trabajo/entorno` and try again.
- **`pip` says `externally-managed-environment`**: the environment isn’t activated. Repeat the second command.
- **PowerShell won’t run `Activate.ps1`**: you don’t need to activate it. Use `trabajo\entorno\Scripts\python` instead of `python` in every command.
- **`pip` says `No matching distribution found`**: look at `python --version`; you need 3.9.2 or later. If the version is enough, there may be no Internet or no ready-made installer for your machine: carry on with the route without installing.
- **“No encuentro PyJWT”** (PyJWT not found): the environment isn’t activated, or the library still has to be installed. On Debian 13, use `python3`.
- **“Faltan los tokens”** (the tokens are missing): run `python proveedor.py`.
- **“Ya hay tokens en trabajo/”** (there are already tokens): you’ve already issued them. Go on to the next step. If more than 28 days have passed, the valid ones are about to expire: delete `trabajo/intento.json` and issue others.
- **“No pude leer comprobar.py”** (comprobar.py couldn’t be read): there’s a typing mistake. The end of the message says which one and on what line. `except` and `if` lines end in a colon, and what’s inside them is indented four more spaces.
- **You want to start `comprobar.py` again**: unzip the .zip again into another folder and copy the original.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It does it twice at the same time, in two virtual environments: with the newest versions and with the ones in Debian 13. `PYTHON=/path/to/python bash probar.sh` uses a Python that already has the libraries and installs nothing. The `Dockerfile` runs it on Debian 13 with its packages and no network.
