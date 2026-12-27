---
original: a85c0c0883db
---
# One hour of an incident, ten minutes at a time

Five invented cases. In each one you choose what to stop, what to collect and in what order, and a simulator shows what went on happening, who was left without work and which questions can no longer be answered. It is all text: no network is cut and nothing is switched off, and the program doesn't look at your computer.

You need Python 3.9 or later. Nothing gets installed, and you don't need internet, accounts or special permissions. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows or macOS.

## The files

| File | What it is |
| --- | --- |
| `simular.py` (simulate) | Prepares the practice, shows the cases and runs your plans. |
| `revisar.py` (check) | Checks what you wrote. |
| `comun.py` (common) | How each file is read. |
| `casos.py` (cases) | The five cases and what the simulator assumes about each one. It has the answers: open it when you have finished. |
| `solucion/` (solution) | The table, the plans and the log of the solution. For afterwards. |

`preparar en` creates `trabajo/` (work), with `tabla.csv` (table), `planes.txt` (plans) and `bitacora.csv` (log) to complete, in English. Without `en` it prepares them in Spanish. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 simular.py preparar en
python3 revisar.py tabla
python3 simular.py caso 1
python3 simular.py correr 1
python3 revisar.py caso 1
python3 simular.py correr reversed
python3 revisar.py reversed
python3 revisar.py
```

`caso` is case and `correr` is run. The cases go from 1 to 5. The last command checks everything. With Bash, `bash preparar.sh en` and `bash check.sh` also work. To start again, rename `trabajo/`.

## The simulator's rules

- An hour is six ten-minute turns, and in each turn **one single thing** is done. The ones you don't write are spent waiting.
- A measure takes effect at the start of its turn. Collecting something takes the whole turn, and meanwhile the damage goes on if nobody has stopped it.
- What you have already collected isn't lost. What was lost doesn't come back, even if you undo the measure.
- With the machine isolated or without outbound traffic you can go on collecting: someone is sitting at the keyboard. With the machine off, you can't.
- Each case names only the traces that matter in it.

**It is a simple version of reality.** In real life, noting the connections takes seconds and not ten minutes. In Linux, a connection that has been cut may stay on the list for some minutes, until the system stops retrying; here it disappears at once. At the radio, pausing the agent keeps what it had in memory and suspending an account also closes its sessions. In other systems it may not be like that: you have to check beforehand.

## How each thing is written

- **`tabla.csv`:** one line per measure. `what_is_lost` takes the names `connections`, `sessions`, `processes`, `tmp` and `log`, separated by spaces, or `nothing`. The rest is your own text.
- **`planes.txt`:** one line per turn. `cut outbound traffic`, `collect processes`, `undo cut outbound traffic` or `wait`.
- **`bitacora.csv`:** the nine columns explained in the third reading, with their names in Spanish: number, time it happened, time it was noted, who, type, what, reason, evidence and corrects. The types are `hecho` (fact), `decision`, `accion` (action) and `pregunta` (question). `evidencia` takes the simulator's turn, such as `c1-t1`: case 1, turn 1.

## What `revisar.py` checks

- **The damage:** that it is stopped by the end of the hour. If it can't be repaired, that you didn't let turns go by without trying to stop it.
- **What was lost:** that it was in your table from before you saw the cases, or that a log entry names it with its reason and cites a turn of that case.
- **Each measure:** a `decision` entry that cites its turn, with who authorises it, a reason and a later review time. If you took none, an entry that says so, with the same things.
- **The reversed one:** the same steps in another order, and your explanation.

`FAIL` has to be fixed. `look` is a question and doesn't stop you finishing. More than one plan passes. The program looks for words, names and times: it doesn't read whether your reasons are good. That you compare with the solution.

## If something fails

- **“can't open file”** or **“No such file or directory”**: you aren't in the lab's folder. `pwd` shows which one you are in.
- **“trabajo/ already exists”**: `preparar` doesn't overwrite what you did. Rename the folder.
- **“First complete your table”**: the cases are shown when the table has all its data.
- **“has N columns”**: a comma is missing or left over, or a text with commas isn't in double quotes.
- **“what_is_lost takes only these names”**: remove the rest of the text. With a “not” or an “except” the program doesn't know what you meant.
- **You changed your mind about the table:** you can correct `tabla.csv`, but what counts as foreseen is the earlier copy, `tabla-antes-de-los-casos.csv` (table before the cases). What you didn't foresee is explained in the log.
- **“the review time is missing”**: it has to say that it is reviewed and at what time, in UTC. For example: `Review at 14:00`.
- **A spreadsheet changed the times:** open the `.csv` files with a text editor, or choose text for every column. Commas and semicolons are both accepted.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder, in less than a minute. It uses the published solution in both languages, tries other valid submissions and rejects the ones with the foreseeable mistakes. It also compares the output the class publishes. It doesn't touch `trabajo/`.
