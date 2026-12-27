---
original: c35b46b1a5ac
---
# Two trees and four backups

An invented case. You separate what someone asked for from what the intruder left, close the entry point, choose a backup of the database and load the legitimate operations again. **Nothing in the trees is run or installed:** they are texts. The keys are examples, the lab doesn't connect to anything and doesn't look at your computer.

You need Python 3.9 or later, which already includes SQLite. You don't need internet, accounts or special permissions. In the case, the machine is reinstalled with Debian 13; the lab installs nothing. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows or macOS.

## The files

| File | What it is |
| --- | --- |
| `equipo.py` (machine) | Prepares the practice and tries each way back on a tree. |
| `base.py` (database) | Shows a backup and restores one into a new database. |
| `revisar.py` (check) | Checks what you wrote. It has the criteria: open it when you have finished. |
| `comun.py` (common) | How each file is read. |
| `datos.py` (data) | Builds the trees, the backups and the texts. It has the answers: for afterwards. |
| `solucion/` (solution) | The files of the solution, in Spanish and in English. For afterwards. |

`preparar en` creates `trabajo/` (work), with this inside:

| Folder or file | What it is |
| --- | --- |
| `referencia/` (reference), `sospechoso/` (suspicious) | The configuration of `tienda`: the one stored in March and the one from the disk copy |
| `copias/` (backups) | Four daily backups of the database |
| `caso/` (case) | The timeline, the credentials, the jobs, the scope, the dates, the price list, the log and the confirmations |
| `cambios.csv`, `copias.csv`, `decisiones.csv`, `informe.txt`, `bitacora.csv` | To fill in: changes, backups, decisions, report and incident log |

`python3 equipo.py preparar` prepares it in Spanish. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 equipo.py preparar en
python3 revisar.py cambios
python3 equipo.py regresos sospechoso
cp -Rp trabajo/referencia trabajo/reparado
python3 equipo.py regresos reparado
python3 revisar.py primera
python3 base.py ver copia-14
python3 revisar.py copias
python3 base.py restaurar copia-NN
python3 revisar.py base
python3 revisar.py
```

The last one checks everything. With Bash, `bash preparar.sh en` and `bash check.sh` work too. Without `diff`, `python3 equipo.py comparar` shows the lines that differ. To start again, rename `trabajo/`.

## How each thing is written

- **`cambios.csv`:** one line per change. `file` takes the path, like `/etc/hostname`. `job` takes its code or `nobody`.
- **`copias.csv`:** `opens` and `usable` take `yes` or `no`.
- **`decisiones.csv`:** `load`, `do-not-load`, `already-there` or `doubtful`, and its reason.
- **`informe.txt`:** `radio:` and `club:` start with `clean` or `reinstall`. `to_open:` takes at least three conditions separated by semicolons. `watch_until:` takes a date like `2027-08-20T12:00Z`.
- **`bitacora.csv`:** the nine columns the practice explains. `tipo` (type) takes `hecho` (fact), `decision`, `accion` (action) or `pregunta` (question).

If a text has a comma, it goes in double quotes.

## What `revisar.py` checks

- **The changes:** that each file that differs is there, with the jobs that explain it, and with `nobody` if something is left unexplained.
- **The machine:** it tries five routes back in `reparado/`. Then it checks that each file is the reference plus what the jobs say. Comments, spaces, the order of the keys or of `avisos_a`, and whether the two `sudo` commands go in one rule or in two don't matter. No file that no job explains can be left, even if it does nothing.
- **The backups and the database:** it compares rows, prices and total.
- **The report and the log:** it looks for keys, numbers, names and dates.

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing. **It doesn't read whether your reasons are good:** you compare that with the solution.

**It doesn't say the machine is clean.** It looks only at those trees and that database. On a real machine there are more places where someone can leave something, and you also have to look at the owner and permissions of each file, which aren't compared here.

## If something fails

- **“can't open file”** or **“No such file or directory”**: you aren't in the lab folder. `pwd` shows which one you are in.
- **“trabajo/ already exists”**: `preparar` doesn't overwrite what you did. Rename the folder.
- **`cp` created `reparado/referencia/`**: `reparado/` already existed. Rename it and copy again.
- **“there is a file left that no job explains”**: it may be something foreign, or a copy your editor left, like `respaldo.sh~`.
- **“has N columns”**: a comma is missing or left over, or a text with commas isn't in double quotes.
- **“is not saved as UTF-8”**: save the file again with that option in the editor.
- **`find` shows nothing**: when `trabajo/` is copied somewhere else the dates may be lost. Prepare it again.
- **A spreadsheet changed the times:** open the `.csv` files with a text editor.

## For your project

`armar_copias()`, in `datos.py`, makes the backups from a list of operations and another of changes made directly in the database. `regresos()`, in `equipo.py`, tries the five ways back on any folder with these same files. Copy them and change the data.
