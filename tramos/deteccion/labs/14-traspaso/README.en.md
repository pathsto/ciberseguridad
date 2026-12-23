---
original: 5977134cedf5
---
# Six cases and a note

Fictional case. The Amancay Mobile Library (Biblioteca Rodante Amancay) has three people, a backup service and an AI agent. You practise deciding when a case needs someone else and writing a note that lets another person carry it on. Everything reads local files: the network isn’t used and your computer’s logs aren’t looked at.

You need Python 3.9 or later, which already comes with SQLite, on Linux, macOS or Windows. Nothing gets installed and no accounts or special permissions are needed.

## The files

| File | What it is |
| --- | --- |
| `traspaso.py` | Prepares the practice, shows the texts, queries the logs and closes the note. |
| `registros/` | Wednesday 10 March 2027, from 9 to 21 UTC: `permisos.log` (permissions), `agente.log` (agent), `lecturas.log` (file reads) and `flujos.log` (network flows). `bitacora.en.txt` holds your working notes for case E; it’s cited as `bitacora.txt`. |
| `textos/` | The library’s criteria, the six cases and the eight questions. The program shows them when it’s time: if you open them earlier, you lose the practice. |
| `revisar.py` | Checks what you wrote. It has the answers: open it after you finish. |

`preparar` creates `trabajo/`, with four files to complete: `criterios.txt`, `casos.csv`, `nota.txt` and `respuestas.txt`. The `.en.txt` texts are the same ones in English: `python3 traspaso.py preparar en` prepares the practice in that language.

`probar.sh` and `probar.py` are for whoever maintains the class: don’t open them before you finish.

## Using it

From this folder:

```sh
python3 traspaso.py preparar en
python3 revisar.py criterios
python3 traspaso.py criterios
python3 traspaso.py casos
python3 revisar.py casos
python3 traspaso.py pausar 14:33
python3 traspaso.py bitacora
python3 traspaso.py consulta "SELECT id, hora, actor, accion FROM eventos WHERE fuente = 'permisos'"
python3 revisar.py nota
python3 traspaso.py cerrar
python3 revisar.py respuestas
```

On Windows the command may be `py` instead of `python3`. With Bash, `bash preparar.sh en` and `bash check.sh` also work; the latter, with nothing else, checks all four. To start again, rename `trabajo/`.

## The `eventos` table

`consulta` builds it each time, with one row per line in the four logs. It has the columns used throughout the stage:

| Column | What it holds |
| --- | --- |
| `id` | The file and the line number: `agente.log:12`. It’s what you cite |
| `hora`, `hora_llegada` | When it happened and when it was stored, in UTC. A single clock sets the time for everything |
| `fuente`, `equipo` | Which log it’s from and which machine sent it |
| `actor`, `en_nombre_de` | The account that acted and the permission number, if the line says so |
| `accion`, `objeto`, `resultado` | What it did, to what and how it went. The hourly signal is one more row, with `accion` «señal» |
| `origen` | The address the action came from, if the line says so |
| `original` | The line as it was |
| `repite` | If it’s the same as an earlier line from the same source, leaving out the arrival time, the `id` of the first |

What the line doesn’t say stays as `NULL`. `flujos` has no account: it records which address connected with which.

## What `revisar.py` checks

- **`criterios`:** that there’s one per topic, with its arrow and a person. It has no opinion on your ideas.
- **`casos`:** the decision, the criterion that is met, who gets called and what is paused.
- **`nota`:** that the seven parts are there, that the lines cited exist, that someone is responsible and that the review comes in time.
- **`respuestas`:** that each one matches the logs **and** can be found in the note and its lines.

It looks for words and numbers. It doesn’t read the rest of the text: you compare that with the solution.

## If something fails

- **“can’t open file”** or **“No such file or directory”**: you aren’t in the lab folder. `pwd` shows where you are.
- **«No encuentro trabajo/»** (I can’t find trabajo/): you still have to run `preparar en`.
- **“trabajo/ already exists”**: `preparar` doesn’t overwrite what you did. Rename the folder.
- **“First write your criteria…”**: the cases are shown after running `python3 traspaso.py criterios` with yours complete.
- **“separate two criteria with a space”**: in `casos.csv`, the comma separates columns. Write `1 4`, not `1,4`.
- **“SQLite couldn’t run the query”**: the end of the message says near which word. Texts go in single quotes, `'agente'`, and the whole query, in double quotes.
- **“The note has a heading I don’t know”**: the seven headings go in square brackets, as in the template.
- **“the line that shows it is missing”**: that item under “known” doesn’t cite any. Write it like `lecturas.log:25`.
- **“If you wrote it from memory, it was missing”**: the answer is right and isn’t in the note, or it’s in another part. What isn’t known goes under “not known”; what must not be done, and what time it would happen by itself, under “do not touch”; the action, who takes it and the time, under “next step”. Correct it, run `cerrar` and check again.
- **“it doesn’t match the logs”** and you think it’s right: write the answer with the question’s words, numbers as figures and times like this: `14:21`.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, in under a minute. It uses the note and the table of cases published in the solution, tries other valid ones and rejects those with the mistakes you’d expect. It also checks that the output published in the class, in both languages, is what comes out. It doesn’t touch `trabajo/`.
