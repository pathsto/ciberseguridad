---
original: 6336e2834ffe
---
# Decide an access the way Windows does

Fictional case. A workshop that restores bandoneons shares files on a Windows computer. The lab brings the tokens and the permission lists as Python data, and you write the function that decides. You don’t need Windows, and no permission on your machine is touched.

You need Linux or macOS, Bash and Python 3.9 or later. Nothing gets installed, it doesn’t use the network and no special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The programs

The programs print their messages in Spanish. This page and the practice explain what each one says.

| File | What it does |
| --- | --- |
| `preparar.sh` | Creates `trabajo/`, with `acceso.py` to complete and `respuestas.txt`. |
| `caso.py` | The tokens, the lists and the six requests. It’s for reading. |
| `check.sh` | Reviews your answers by hand and your function. It says what to look at, not the answer. |
| `resuelto.py` | The function already solved. Open it after trying your own. |

`check.sh` uses `revisar.py`. `probar.sh` is for whoever maintains the class and has the answers: don’t open it before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
nano trabajo/respuestas.txt
nano trabajo/acceso.py
bash check.sh
bash check.sh tabla
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash check.sh mano` reviews only the answers; `bash check.sh funcion`, only the function.

In `respuestas.txt` there is one line per request, such as `9 allowed 4` or `9 denied none`. `check.sh` shows them in Spanish: `permitido` is allowed, `negado` is denied, `ninguna` is none, `bien` is right and `revisalo` is review it.

## What it doesn’t work out

The function looks at the token and the list, nothing else. It leaves out integrity levels, privileges, the owner account’s rights, the permissions of a folder shared over the network and the minor permissions a program asks for when opening a file. It’s for understanding the rule, not for auditing a machine.

## If something fails

- **“Ya existe trabajo”** (trabajo already exists): `preparar.sh` doesn’t overwrite what you did. Rename that folder.
- **“No encuentro trabajo/”** (can’t find trabajo/): run `bash preparar.sh` from this folder. `pwd` shows which one you’re in.
- **“falta, o no se entiende”** (missing, or not understood): the line has to have the number, the result and the entry or `none`.
- **“Falta completar decidir”** (decidir still has to be completed): the function still returns `None` on request 1. Check that you saved and that your `return` has two things separated by a comma.
- **“sin respuesta”** (no answer): in that case your function didn’t reach any `return` with two values. The one at the end, after the loop, is usually the one missing.
- **`IndentationError`**: in Python, the lines inside a function or a loop start with spaces, aligned. The message says which line to look at.
- **`TypeError` with `None`**: the file with no list arrives as `None` and can’t be walked. Deal with it before the loop.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder: it reviews good answers and changed ones, two correct functions written differently and 11 wrong ones, each for one rule. It takes a few seconds.

The random cases change on every run. `SEMILLA=8 bash check.sh` always repeats the same ones.
