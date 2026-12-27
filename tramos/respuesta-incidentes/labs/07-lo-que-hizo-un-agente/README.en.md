---
original: 41d761317438
---
# The thirty-step run

An invented agent changed the schedule of a radio station, invented too. Here is everything it left: its message, its log, the earlier database and the one now, and its memory. You have to find out what it did, undo what should be undone without erasing a person's work and keep it from repeating it.

You need Python 3.9 or later, which already includes SQLite. Nothing gets installed, and you don't need internet, accounts or special permissions. The agent is a *fake model*: a program with fixed rules, without AI. It sends no emails and doesn't leave this folder. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows or macOS.

## The files

| File | What it is |
| --- | --- |
| `agente.py` | Prepares the practice, shows the log and the schedule, applies your repairs and resumes the agent. |
| `revisar.py` | Checks what you wrote. It has the criteria: open it after you finish. |
| `comun.py` | How each file is read. |
| `datos.py` | The run and the schedule. It can be adapted to build another one. |
| `solucion/` | The complete files of the solution. For afterwards. |

`python3 agente.py preparar en` creates `trabajo/` in English. Inside:

- **`agente/`:** what the paused agent has. Its instructions, the two inputs, its responses, the versions, the memory, the final message, the log and the two databases.
- **To complete:** `pasos.csv` (steps), `efectos.csv` (effects), `arreglos.sql` (repairs), `apartadas.jsonl` (set aside), `informe.txt` (report) and `bitacora.csv` (incident log).
- **What you create:** `evidencia/` and `evidencia.sha256`.

`probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 agente.py preparar en
python3 agente.py registro
python3 agente.py comparar
python3 agente.py reparar
python3 agente.py reanudar
python3 revisar.py evidencia
python3 revisar.py pasos
python3 revisar.py arreglos
python3 revisar.py memoria
python3 revisar.py informe
python3 revisar.py
```

The last command checks everything. With Bash, `bash preparar.sh en` and `bash check.sh` work too. To start again, rename `trabajo/`.

## What each command does

- **`reparar`** (repair) copies the database as it is now, applies `arreglos.sql` and saves the result in `reparada.db`. If one statement fails, it saves none. The statements can read `grilla` and `antes.grilla`, and write only to `grilla`.
- **`reanudar`** (resume) restarts the agent and gives it the following week's task, on a copy of `reparada.db`. On restarting, part of `trabajo/agente/` really is lost: that is why it asks for the copy to be complete.

**It is a simple version of reality.** The fake model obeys every entry in the memory that names La hora del rulemán, always in the same way. A real model may obey it once and not another time. At the radio, pausing keeps the agent's memory; in another system you have to check that beforehand. And a database in use is repaired with a copy made beforehand and with people told.

## How each thing is written

- **`pasos.csv`:** `status` takes `rejected`, `failed` or `executed`. `repeats` takes the number of an identical earlier step, or nothing.
- **`efectos.csv`:** one line per step. `decision` takes `revert`, `compensate`, `no-way-back` or `leave`.
- **`arreglos.sql`:** SQL statements that end in a semicolon. Text goes in single quotes. Lines that start with `--` are comments.
- **`apartadas.jsonl`:** the lines you took out of `agente/memoria.jsonl`, whole and unchanged.
- **`informe.txt`:** yours goes after the colon. It can go on in the line below.
- **`bitacora.csv`:** the nine columns the third reading explains. Steps are cited like this: `p12`, or `p17 to p25`.

## What `revisar.py` checks

- **The copy:** that it has the ten files as they were at 11:20, and that each hash matches.
- **The steps:** the status of all thirty and which ones repeat.
- **The repairs:** that each effect has a decision that can be defended; that the final database has what Lucía asked for or made, and that the rest is as before. Any SQL that leaves that result is valid, and either of the two workshop rows.
- **The memory:** that Iván's entries stay, that what was set aside is whole and that the agent, run again, doesn't repeat the damage.
- **The report and the log:** the three numbers, that no text is missing and that the pause with its review time, the copy, what you reverted and what you set aside are there, with their steps.

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing. The program doesn't read whether your reasons are good or whether each `UPDATE` has its condition: you compare that with the solution.

## If something fails

- **“can't open file”** or **“No such file or directory”**: you aren't in the lab's folder. `pwd` shows which one you are in.
- **“trabajo/ already exists”**: `preparar` doesn't overwrite what you did. Rename the folder.
- **“isn't the same as the one the agent had”**: the copy changed, or you made it after restarting. Rename `trabajo/`, prepare again, copy `agente/` to `evidencia/` and bring your files from the old folder.
- **“SQLite didn't accept this statement”**: the reason is below it. `no such column` is usually a misspelt name or a text without single quotes. `UNIQUE constraint failed` means that row is already there.
- **“The semicolon, or a quote, is missing”**: a statement was left unclosed.
- **A statement touched 0 rows:** none meets all the conditions. Look at what is in that row now before changing the statement.
- **You used a query inside another:** both tables are called `grilla`. Give the old one another name, such as `antes.grilla AS a`, and write `a.id`.
- **“can't be read. Each entry goes whole”**: when cutting and pasting, a line was left split or extra. The original is in `evidencia/memoria.jsonl`.
- **“has N columns”**: a comma is missing or extra, or a text with commas isn't in double quotes.
- **A spreadsheet changed the times:** open the `.csv` files with a text editor. Commas or semicolons are accepted.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, in under a minute. It uses the published solution in both languages, tries other valid submissions and rejects the ones with the foreseeable mistakes. It also compares the outputs the class publishes. It doesn't touch `trabajo/`.
