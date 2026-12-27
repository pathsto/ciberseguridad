---
original: c8227e9b338d
---
# Twelve credentials, and someone who already got in

An invented case. You mark which credentials were exposed, write the order for changing them and a simulator runs it while the intruder acts between one step and the next. It is all text: there are no real keys, it doesn't connect to anything and the program doesn't look at your computer.

You need Python 3.9 or later. Nothing gets installed, and you don't need internet, accounts or special permissions. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows or macOS.

## The files

| File | What it is |
| --- | --- |
| `inventario.en.csv` (inventory) | The twelve credentials, the same as in the practice. `inventario.csv` is the same table in Spanish. |
| `planes/` (plans) | The three plans that fail. The ones in English end in `.en.txt`. |
| `simular.py` (simulate) | Prepares the practice and runs a plan. |
| `revisar.py` (check) | Checks what you wrote. |
| `comun.py` (common) | How each file is read. |
| `accesos.py` (accesses) | Works out how far you can get and what each credential opens. It has the answers: open it when you have finished. |
| `solucion/` (solution) | The files of the solution. For afterwards. |

`preparar en` creates `trabajo/` (work), with `alcance.csv` (reach), `fallas.txt` (failures), `plan.txt`, `bitacora.csv` (log) and `informe.txt` (report) to complete, in English. Without `en` it prepares them in Spanish. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 simular.py preparar en
python3 revisar.py alcance
python3 simular.py correr planes/falla-1.en.txt
python3 revisar.py fallas
python3 simular.py correr
python3 revisar.py plan
python3 revisar.py informe
python3 revisar.py
```

`correr` (run) with nothing else runs `trabajo/plan.txt`. The last command checks everything. With Bash, `bash preparar.sh en` and `bash check.sh` work too. To start again, rename `trabajo/`.

## The simulator's rules

- Each step takes five minutes and takes effect as it starts. The first is at 14:00 UTC. Forty fit.
- From the start, the intruder has everything that was within reach. After each step they use whatever works, read what is in the places it opens and, if they have a password that works and no session, open one.
- `revoke` disables all the old ones and leaves the last one created. If you haven't created any, it disables the one there is.
- With `edicion` connected, the intruder reads right then whatever is created there. With `edicion` isolated, they read nothing new on that machine, and nothing can be changed from there either.
- Iván can use `servidor`'s keyboard, even if the SSH key doesn't work.

**It is a simple version of reality.** It assumes the worst: that the intruder tries everything, straight away. In reality, a step may take seconds or hours. A program sometimes has to be restarted to pick up the new key, and there are systems that don't allow two keys at once. Here, revoking an SSH key also closes what was open with it; on a real server that has to be closed separately. On some sites, changing the password does close the sessions: you have to check beforehand. Nor does it show that someone who got into `servidor` could have added a key of their own to the account `ivan`: revoking `ssh-ivan` doesn't remove it. On a real server you also check `~/.ssh/authorized_keys`, the list of keys the account accepts.

## How to write each thing

- **`alcance.csv`:** `exposed` takes `yes` or `no`. `route` takes how it is reached, with the names from the inventory, or why it isn't.
- **`plan.txt`:** `from:` and `expect:`, and below one step per line: `create`, `deliver`, `revoke`, `change` or `close`, and **one** credential with its name. Also `wait`.
- **`bitacora.csv`:** the nine columns the third reading explains. `evidencia` takes the step, such as `p03`, or several, such as `p04 to p06`.
- **`informe.txt`:** the minutes, in numbers. The rest, in your own words.

## What `revisar.py` checks

- **The reach:** that each one is classified correctly and has its route or its reason.
- **The plan:** that none of the exposed ones opens anything for the intruder, that the others stay the same and that whoever uses them works with the new ones. Any order that meets that is valid.
- **The log:** Marta's decision, the step in which each one stopped working and, if the service or the agent stopped, who decided it and why.
- **The report:** that the minutes are those of your plan and that no answer is missing.

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing. The program looks for words, names and numbers: it doesn't read whether your reasons are good. You compare that with the solution.

## If something fails

- **“can't open file”** or **“No such file or directory”**: you aren't in the lab's folder. `pwd` shows which one you are in.
- **“trabajo/ already exists”**: `preparar` doesn't overwrite what you did. Rename the folder.
- **“Before running it, complete”**: you still have to write what you expect to see.
- **“each step takes a single credential”**: write the name just as it is in the inventory, and the others on their own lines.
- **“is changed in three steps”** or **“in a single step”**: keys and tokens are created, delivered and revoked. Passwords are changed. Sessions are closed.
- **“has N columns”**: a comma is missing or left over, or a text with commas isn't in double quotes.
- **“is not saved as UTF-8”**: save the file again with that option in the editor.
- **A spreadsheet changed the times:** open the `.csv` files with a text editor.

## For your project

`accesos.py` reads any `inventario.csv` with these columns. `alcance(inventario, lugar)` says what can be reached from a place, and `Accesos` keeps which version works and does the access test. The name of each credential starts with `ssh`, `token`, `clave` (key), `contrasena` (password) or `sesion` (session): that decides how it is changed. Copy it and change the table.
