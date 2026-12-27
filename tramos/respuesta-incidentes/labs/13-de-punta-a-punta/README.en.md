---
original: 42e4ef011e22
---
# An incident from start to finish

An invented case that is built from a number: the same number always gives the same incident. It arrives in four deliveries, you decide with what there is and at the end you compare yourself with the answer. **Nothing in the image or the folders is run or installed:** they are texts. The keys are examples, the lab doesn't connect to anything and doesn't look at your computer.

You need Python 3.9 or later, which already includes SQLite. You don't need internet, accounts, root or a virtual machine. It takes up about 5 MB. The repository's automatic tests run on Ubuntu. It has also been run on macOS. It hasn't been tested on Windows.

## The files

| File | What it is |
| --- | --- |
| `incidente.py` | Builds the incident, gives the deliveries, does what you ask Iván for, shows and restores backups, and at the end opens the answer. |
| `leer.py` | Reads the image without mounting it. It is the one from class 5, with `buscar` (search) and `libres` (free blocks). |
| `revisar.py` | Runs the tests. |
| `textos/` | The table of levels and who is who. |
| `escena.py`, `respuesta.py` | **They have all the answers.** Open them after you finish. |
| `accesos.py`, `disco.py`, `comun.py` | The credentials, how the image is written and how each file is read. |
| `solucion/` | A complete submission for incident 13, in Spanish and in English. For later. |

`probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 incidente.py preparar 13 en
python3 incidente.py entrega 1
python3 incidente.py actuar
python3 revisar.py
```

Without `en`, it is prepared in Spanish. With Bash, `bash preparar.sh 13 en` and `bash check.sh` work too. To start again, rename `trabajo/`.

**Asking for a measure:** `python3 incidente.py actuar mirar`. Each one takes five minutes, starting at 13:05 UTC. You can't go back: if you regret one, note it and go on, or prepare the incident again.

**Reading the image.** It is best to work on a copy:

```sh
cp trabajo/entrega-2/original.img trabajo/copia.img
python3 leer.py fls trabajo/copia.img > trabajo/fechas.txt
python3 leer.py mactime trabajo/fechas.txt > trabajo/cronologia.csv
python3 leer.py buscar trabajo/copia.img WORD
python3 leer.py icat trabajo/copia.img INODE
```

`INODE` is the number in the `Meta` column of `cronologia.csv`, and the one `buscar` shows in front of each line. In `Type`, `m` is the content date; `a`, the access date; `c`, the metadata date, and `b`, the creation date. Sleuth Kit uses the same names; we haven't tested it with this image.

## How each thing is written

- **`bitacora.csv`** (log): `numero` (number), `hora_hecho` (when it happened), `hora_anotado` (when it was noted), `quien` (who), `tipo` (type), `que` (what), `motivo` (reason), `evidencia` (evidence) and `corrige` (corrects). In `tipo` goes `fact`, `decision`, `action` or `question`. Times go like this: `2027-11-11T13:05:00Z`. If you don't know when it happened, `hora_hecho` takes `not known`.
- **`linea.csv`** (timeline): `numero` (number), `hora` (time), `hecho` (fact), `fuente` (source), `cita` (quote), `se_deduce` (what is deduced) and `falta` (what is missing). `fuente` is a path in the image, like `/var/log/auth.log`; `dates`, and then the quote is the path of the file; or the name of a text from a delivery. With `…` you can skip a part in the middle of the quote.
- **`expediente.txt`** (case file): one sentence or more after each name. It can go on in the line below.
- **`agenda.csv`** (schedule): the eight members, one per line, with the right day.
- **`memoria.jsonl`** (memory): the notes that stay, whole and unchanged.
- **`plan.txt`**: one step per line. A key or a token takes three: `create`, `deliver` and `revoke`. A password, one: `change`. A session, `close`. What nobody uses, only `revoke`.
- **`decisiones.csv`** (decisions): `load`, `do-not-load`, `already-there` or `doubtful`, and the reason.
- **`reparado/`** (repaired): the configuration that goes on the machine.

If a text has a comma, it goes in double quotes.

## What `revisar.py` checks

`python3 revisar.py` runs the tests for what has already arrived. With a name after it, it runs just one.

| Test | What it looks at |
| --- | --- |
| `bitacora` | That it is complete, numbered and in order, and that what was noted before the last delivery hasn't changed |
| `linea` | That each quote is in its source |
| `hash` | That `original.img`, and your copies in `trabajo/`, are the same as the one Iván made |
| `agente` | That the schedule and the memory keep nothing from the foreign order and don't overwrite what a person changed |
| `accesos` | With your plan, what the intruder can still open and who is left unable to work. In `reparado/`, what allows a return and which requested change is missing |
| `base` | The fees and payments in `nueva.db` against what is confirmed |

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing. **It doesn't say whether you were right about how they got in, nor does it read your reasons:** you compare that with the answer yourself.

**What it simulates.** `plan.txt` changes no credential: the program works out what would happen. It assumes that the intruder has everything root can read on `socios`, and will read what is new as soon as they can. Revoking `ssh-vieja` in the plan and removing it from `reparado/` are two things, as on a real machine. **It doesn't say that a machine is clean:** it only looks at what is here.

## If something fails

- **“can't open file”** or **“No such file or directory”**: you aren't in the lab folder. `pwd` shows which one you are in.
- **“trabajo/ already exists”**: `preparar` doesn't overwrite what you did. Rename the folder.
- **“Before asking for more, note…”**: you haven't added any entry to the log since the last delivery.
- **“has N columns”**: a comma is missing or there is one too many, or a text with commas isn't in double quotes.
- **“you changed entries from before…”**: if you fixed the format, that is fine. If you changed what it said, put it back and add another entry. The earlier version is in `bitacora-al-cerrar.csv`, in the delivery folder.
- **“I didn't find the quote”**: copy a piece of a single line, without changing anything.
- **“copia.img is different”**: something wrote on it. Note what you ran, delete it and copy it again.
- **“I don't understand…”** in `plan.txt`: one verb and a single credential per line, with the name from `inventario.csv`.
- **`cp` created `reparado/referencia/`**: `reparado/` already existed. Rename it and copy again.
- **“no job explains this”**: it may be something foreign, or a copy left by your editor, like `respaldo.sh~`.
- **“is not saved as UTF-8”**: save the file again with that option of the editor.
- **A spreadsheet changed the times:** open the `.csv` files with a text editor.

## Maintenance

`bash probar.sh` runs in a temporary folder, as an ordinary user and in less than a minute. It builds 60 incidents with fixed numbers and checks that the files say what the answer says. If `e2fsck` is there, it checks twelve images. Then it does the practice from start to finish: the published solution in both languages, another nine valid submissions and the ones with predictable mistakes, which have to be rejected. It also checks that the outputs quoted in the class are the ones that come out. It doesn't touch `trabajo/`.
