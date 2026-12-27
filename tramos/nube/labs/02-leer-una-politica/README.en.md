---
original: 3128ff45f8d2
---
# A policy evaluator

An invented case. You predict whether a request is allowed, complete a program that answers the same thing and compare the two answers. The policies are files in the AWS format: the program doesn't connect to anything and doesn't need an account.

You need Python 3.9 or later. Nothing gets installed, and you don't need internet or special permissions. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows or macOS.

## The files

| File | What it is |
| --- | --- |
| `red/` (network) | The five policies and the ten requests of the Red de Bibliotecas Populares Calafate. |
| `trampas/`, `caso/`, `vivero/` (traps, case, nursery) | The same for the four traps, the print shop and the planted errors. |
| `adjuntas.json` (attached), in each folder | Where each policy is attached: an identity or a bucket. |
| `piezas.py` (parts) | What comes ready made for your evaluator. You can read it. |
| `evaluar.py` (evaluate) | Prepares the practice, builds the tables and evaluates a single request. |
| `revisar.py` (check) | Checks what you wrote. It has the cases with their answers: open it when you have finished. |
| `inicial/` (initial) | The evaluator with the four gaps. |
| `solucion/` (solution) | The complete evaluator and the three tables. For afterwards. |

`preparar en` creates `trabajo/`, with `evaluador.py`, `diez.csv`, `trampas.csv` and `caso.csv` to complete, in English. `python3 evaluar.py preparar` prepares them in Spanish. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 evaluar.py preparar en
python3 revisar.py evaluador
python3 evaluar.py tabla diez
python3 evaluar.py tabla trampas
python3 evaluar.py tabla caso
python3 revisar.py
```

The last command checks everything. With Bash, `bash preparar.sh en` and `bash check.sh` also work. To start again, rename `trabajo/`.

To evaluate a single request: folder, who, action, resource and, if needed, the values it carries.

```sh
python3 evaluar.py pedir red role/asistente-consultas s3:GetObject \
  red-calafate-catalogo/fichas/0457.json s3:ExistingObjectTag/estado=publicado
```

With `--con-permiso` (with permission) at the end, it answers as if that identity's policy had been given an `Allow` for exactly that request.

## The tables

- `predicted` takes one of these four: `allowed`, `it is forbidden`, `there is no permission` or `I can't evaluate this`.
- `line` takes a single `Sid`, that of the line that decides. If there is no permission or it can't be evaluated, it can be empty or say whatever you like.
- `explanation` is only for where your prediction differs. A wrong prediction that is explained is fine: don't change it.

They are separated with a comma or a semicolon. If a text has commas, it goes in double quotes.

## What the evaluator reads, and what it doesn't

It reads `Effect`, `Principal`, `Action` and `Resource` with `*` and `?`, and the conditions `StringEquals`, `StringLike` and `StringNotEquals`, on S3, the file service, and within a single account. If a policy that touches the request has anything else, it answers “I can't evaluate this”, even if another line were enough to decide. The same goes for actions of another service, variables such as `${aws:username}` or a `Principal` that names a whole account.

It is for studying. It does not replace the provider's, which looks at more types of policy: don't use it to decide about a real account.

## If something fails

| What you see | What to do |
| --- | --- |
| `python3: command not found` | Try `python` or `py`. If that doesn't work either, Python 3 has to be installed. |
| `can't open file` | You are not in this folder. Go in with `cd` and repeat. |
| `trabajo/ already exists` | You already prepared it. Go on with those files or rename the folder. |
| `Gap … still has to be completed` | There is a `raise NotImplementedError` left in `trabajo/evaluador.py`. |
| `can't be loaded` | There is a writing error in `trabajo/evaluador.py`. The message says on which line. Look at the colons and the spaces at the beginning. |
| `Your evaluator stopped at line…` | The program started and failed there. What follows is Python's message. |
| `the line that decides … is missing` | “Allowed” and “it is forbidden” take a `Sid`. |
| `Notice: no policy…` | In `pedir`, a name may be misspelled. |

If you can't solve it, compare your file with the one in `solucion/`: write down which line changed and go on.
