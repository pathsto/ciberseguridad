---
original: 77d5bc263710
---
# Who can get this far?

An invented case. You read an organization's permissions, draw who can act as whom, complete a program that walks through that drawing and cut the paths that lead to people's data. Everything is files: the program doesn't connect to anything or need an account.

You need Python 3.9 or later. Nothing is installed, and no internet or special permissions are needed. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows.

## The files

| File | What it is |
| --- | --- |
| `red/nube.json` | The ten identities of the Red de Bibliotecas Populares Calafate, with their permissions. |
| `parque/nube.json` | Those of the new case (park). |
| `astillero/nube.json` | Those of the report with errors (shipyard). |
| `piezas.py` | What comes already done for your program: it decides a request and looks for the other steps. You can read it. |
| `caminos.py` | Prepares the practice and runs your walk. |
| `revisar.py` | Checks what you wrote. It has the answers: open it after you finish. |
| `inicial/` | The program with its three gaps. |
| `solucion/` | The complete program, the tables and the corrected cloud. For afterwards. |

`python3 caminos.py preparar en` creates `trabajo/` (work) in English, with `recorrido.py` (walk), `nube.json` (cloud: a copy of the Red's, for you to correct), `dibujo.csv` (drawing), `llega.csv` (who reaches) and `parque.csv`. Without `en`, it prepares them in Spanish. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 caminos.py preparar en
python3 caminos.py lineas red
python3 revisar.py dibujo
python3 revisar.py programa
python3 caminos.py tabla red
python3 caminos.py ver red user/teo
python3 revisar.py llega
python3 caminos.py tabla trabajo
python3 caminos.py flechas trabajo
python3 revisar.py corte
python3 revisar.py parque
python3 revisar.py
```

`lineas` shows the lines, `tabla` the table, `ver` one identity and `flechas` the arrows. `corte` checks the cut. The last command checks everything together. `bash check.sh` does the same. To start again, rename `trabajo/`.

## The tables

They are separated with commas or semicolons. If a text has commas, it goes in double quotes. Identities are written like `user/teo`; `teo` is also valid.

- **`dibujo.csv`:** one row per arrow. `step` takes `take`, `open`, `key`, `machine` or `write`. `lines` takes the `Sid` that allows the step; in `machine` there are two, those of whoever creates it. In `write`, `to` takes `any permission`. The arrows of `user/nahuel` aren't needed: if you add them, they aren't read.
- **`llega.csv` and `parque.csv`:** `reaches` takes `directly`, `by steps` or `no`. If it is by steps, `path` takes the identities in order: `user/a > role/b`. Any path that can be followed is valid, not only the shortest. If you predicted something else, don't change it: write in `explanation` what you missed.

## What it reads, and what it doesn't

It reads `Effect`, `Principal`, `Action` and `Resource` with `*` and `?`, and the conditions `StringEquals`, `StringLike`, `StringNotEquals`, `ArnEquals` and `ArnLike`, within a single account. For anything else it answers “I can't evaluate this” and says on which line.

It looks for **five steps**: taking a role, opening its trust policy, creating a key for another identity, creating a machine with a role, and writing permissions. In a real account there are more: other services that also receive a role, groups, shared policies, console passwords, or getting into a machine that is already running. It doesn't read bucket policies either; in this case there are none. And it follows one identity at a time: it doesn't see what two people could do by agreement. It assumes that every role that trusts EC2 is already in an *instance profile*, the wrapper AWS uses to attach it to a machine; the console creates it for you.

That is why “no” means “it doesn't get there with these five steps”. It is for studying: don't use it to decide about a real account.

## If something fails

| What you see | What to do |
| --- | --- |
| `python3: command not found` | Try `python` or `py`. If that doesn't work either, Python 3 has to be installed. |
| `can't open file` | You aren't in this folder. Go into it with `cd` and repeat. |
| `trabajo/ already exists` | You have already prepared it. Carry on with those files or rename the folder. |
| `Gap … still has to be completed` | There is a `raise NotImplementedError` left in `recorrido.py`. |
| `can't be loaded` | There is a typing error in `recorrido.py`. The message says on which line. Look at the colons and the spaces at the start. |
| `Your program stopped at line…` | The program started and failed there. What follows is Python's message. |
| `Your walk doesn't end` | Gap 2 adds identities it has already visited. |
| `nube.json is badly written` | A comma or a quote is missing or extra near that line. If you can't find it, copy `red/nube.json` again and redo the changes. |
| `I can't evaluate this` | The line it names uses something the program doesn't read. Write it with what it does read. |

If you can't solve it, compare your file with the one in `solucion/`: write down which line changed and go on.
