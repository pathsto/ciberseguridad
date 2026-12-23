---
original: 05461a875316
---
# How far the agent’s host gets

The practice adds up to 155 minutes in five parts. You can stop at the end of any of them: the note “To pick up again” says what to save. If you do it in two sessions, the best place to stop is at the end of part 3.

**Help allowed: documentation** in parts 1 to 4: the class’s texts, the lab’s `README.en.md` and the NIST guide. It’s for looking up how something is written, not for being given the finished count. In part 5, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have it, download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the terminal, go into the folder with `cd`, which changes folder. If the .zip ended up in Downloads and you unzipped it there, for example:

```sh
cd ~/Downloads/ciberseguridad-main/tramos/seguridad-redes/labs/02-separar-la-red
python3 alcance.py
```

The second command runs the class’s program without asking it for anything, and shows how it’s used. On Windows, type `python` instead of `python3` in every command.

`alcance.py` (reach) reads zones and rules written in a file and repeats the count from reading 1. **It calculates, it doesn’t observe:** it doesn’t open connections or look at your computer’s network. Next to each result write “calculated by a program.” Its files and output are in Spanish; `README.en.md` translates them.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from [python.org](https://www.python.org/downloads/). If you can’t, do everything on paper: the solution has the real output to compare with.
- If it says it couldn’t read a file, check with `pwd` that you’re in the lab folder.
- If it names a line, that line is badly written. `README.en.md` shows the form.

## 1. Being on the network doesn’t give trust (20 min)

1. Open NIST’s [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf) and read §2.1, “Tenets of Zero Trust”: pages 6 and 7 of the document, 15 and 16 in the PDF viewer. A *tenet* is a principle, and an *asset* is, here, a host or a service of the organization’s.
2. Answer with the text in front of you:
   - In point 2, what requirements does a request that comes from inside the network have to meet?
   - In point 3, what happens with the other resources when you’re let into one?
   - In point 5, what can be done with a host found to be taken over by someone else (*subverted*)?
   - What does the first paragraph say about meeting all the tenets at once?
3. Fictional case, the one for the whole practice. In a sound archive, a library of recordings, someone says: “the `admin` laptop is on the work network, so the server can believe it.” Which point contradicts that? What would the server have to look at?

If the page doesn’t open, do point 3 with reading 3 and note that it wasn’t checked against the source.

**To pick up again:** save your answers.

## 2. Counting by hand (35 min)

The sound archive digitizes old tapes. An agent reads listeners’ messages and proposes changes to the catalog. The hosts are in `inventario.txt`, and today’s network, in `redes/antes.txt`. Open both with a text editor; `README.en.md` says what each host is. This is how the network is read:

| Line | What it says |
| --- | --- |
| `zona sala: cabina` | In the zone `sala` (room), which is a subnet, is `cabina` (booth) |
| `permite cabina -> archivo 445` | `cabina` can open a connection to `archivo`, port 445 |
| `permite admin -> servidores 22` | If a zone’s name is used, it holds for all its hosts |

Whatever isn’t allowed between zones, the router drops.

1. Draw the zones and the arrows on paper.
2. **The prediction.** Complete the table from `agente`, by hand:

   | Host | Directly, through another or no | Path and reason |
   | --- | --- | --- |
   | `oficina` | directly | same subnet |
   | `impresora` | | |
   | `admin` | | |
   | `catalogo` | | |
   | `archivo` | | |
   | `copias` | | |
   | `cabina` | | |

3. Compare. `recorrer` (walk through) takes a file and the host you start from:

   ```sh
   python3 alcance.py recorrer redes/antes.txt agente
   ```

   If a row doesn’t match, look for whether you missed a rule, a host in the same subnet or one more step.
4. The two shortest paths from `agente` to `copias` have two steps. Write them down. If you cut only one, what happens?
5. **The same subnet.** Make a copy of `redes/antes.txt` named `redes/mia.txt` and put `#` at the start of each line that begins with `permite`. That cancels them. Predict how many hosts can now be reached from `agente`. Run `recorrer` with `redes/mia.txt` and explain the result in one sentence.
6. Predict the count from `cabina` in today’s network, and check it.
7. The sound archive has three subnets. What did that number tell you about what the agent reaches?

**To pick up again:** save the drawing, the table and the answers.

## 3. A network you don’t know (20 min)

1. Run `bash preparar.sh`. It sets up a random network and saves it in a new folder, `trabajo/`. If you don’t have Bash, for example on Windows, run `python alcance.py preparar`.
2. Read `trabajo/ronda.txt`. By hand, fill in `trabajo/respuestas.txt`: after the colon write `directo` (directly), `indirecto` (through another) or `no`.
3. Write down how many you expect to have right and run:

   ```sh
   bash check.sh ronda
   ```

   Without Bash, `python alcance.py comprobar ronda`. It says which rows to look at again, without giving the answer. If you can’t find the reason for one, run `recorrer` with `trabajo/ronda.txt`.
4. Which mistake did you make most: skipping a host in the same subnet, reading an arrow backwards or stopping too soon? If you made none, which was the hardest row?

For another round, rename `trabajo/`.

**To pick up again:** save the `trabajo/` folder and your answer to point 4.

## 4. Sharing out into zones (45 min)

The goal: that from `agente` **`copias` can’t be reached, either directly or through others**, and that **all the tasks still work**.

1. Read `tareas.txt`. The first eight are connections that are needed. The two that begin with `copia` (backup) allow both directions: the server sending the backup or `copias` fetching it.
2. Look at today’s network with the tasks:

   ```sh
   python3 alcance.py tareas redes/antes.txt
   ```

   What fails: the work or the reach?
3. **On paper**, write down which pairs of hosts don’t share any task. Build the zones and the rules. Next to each rule, which task needs it. If none needs it, remove it.
4. Move your plan into `trabajo/plan.txt`. It already has today’s zones, for you to change, and no rules. **Before checking**, do the count by hand from `agente` and write down the list.
5. Run `bash check.sh plan`, or `python alcance.py comprobar plan`. Each line with `REVISAR` (look again) is a task that was cut off or a path to `copias`.

   Correct **one thing at a time**. If a path appears, follow it with your finger and ask yourself which of its arrows is a task and which one can be turned round. If after three tries it’s still the same, go back to “Who opens the connection,” in reading 2.
6. When it says “Todo bien” (all good), compare your list with the line that begins “Con estas tareas” (with these tasks): it’s the minimum that can be reached. If your plan reaches more, decide whether you shrink it or why you accept it. There are many plans that work. The program only warns you if a rule joins hosts in the same zone. If another one isn’t needed, it doesn’t say so: check that each one has its task next to it.
7. Repeat the count from `copias`:

   ```sh
   python3 alcance.py recorrer trabajo/plan.txt copias
   ```

   What happens if someone takes over that host? Who can get to it in your plan? What would you do so that a ruined recording doesn’t overwrite the good backup?
8. One of the paths that remain, `agente -> catalogo -> archivo`, is two tasks. You can’t cut it with zones. Propose another control for `catalogo` or for `archivo`.

**What this result doesn’t show:** that a router has those rules loaded, or that the backups are safe from everything. Write in your own words what it does show.

**To pick up again:** save `trabajo/plan.txt`, your count and the answers.

## 5. The ringed birds (35 min)

On paper and with **no help**. Don’t run anything until the end. Fictional case.

A bird ringing station keeps records of birds. It has seven hosts: `agente`, where an agent reads messages from observers; `tableta` (tablet), for entering each bird; `camara` (camera), which sends photos; `base` (database), with the records; `mapas` (maps), a web server; `guarda` (warden), for administration, and `copias`.

The necessary tasks:

```text
agente -> base 443
tableta -> base 443
mapas -> base 5432
camara -> mapas 443
guarda -> base 22
guarda -> copias 22
a backup of base every night, in either direction, over port 22
```

There are two plans. In both, the router drops whatever isn’t written.

```text
Plan A
zona agente: agente
zona campo: tableta, camara
zona datos: base
zona web: mapas
zona copias: copias
zona guarda: guarda
permite agente -> base 443
permite tableta -> base 443
permite mapas -> base 5432
permite camara -> mapas 443
permite guarda -> base 22
permite guarda -> copias 22
permite base -> copias 22
```

```text
Plan B
zona trabajo: agente, tableta
zona servidores: base, mapas, camara
zona reserva: copias, guarda
permite agente -> base 443
permite tableta -> base 443
permite guarda -> base 22
permite copias -> base 22
```

This is the report going round:

1. “Plan A protects the backups better: it has twice as many zones.”
2. “In plan B, the agent doesn’t get to the tablet: no rule allows it.”
3. “In plan A you delete the rule `base -> copias` and that’s it: the backups can’t be reached and everything still works.”
4. “In plan B, according to what’s written, the agent has no path of connections to the backups.”
5. “The router is already applying plan B.”

Submit:

- the count from `agente` in each plan, with its paths;
- a verdict on each point: **correct** if what’s written here shows it, **wrong** if it contradicts it, **unsupported** if it neither shows nor contradicts it;
- which of the two you would choose today and why, if what matters most is not losing the records;
- a plan C that reaches less than both without cutting off a task, and its count;
- the count from `camara` in plans A and B. Does it change your choice?
- what you can’t know from this.

Only then compare. The plans and the tasks are in the lab:

```sh
python3 alcance.py tareas redes/anillado-a.txt tareas-anillado.txt
python3 alcance.py tareas redes/anillado-b.txt tareas-anillado.txt
```

To test plan C, make a copy of one of the two files and change it.

**To pick up again:** save your verdict before opening the solution.

> **Source:** part 1 reads §2.1 of [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), by Scott Rose, Oliver Borchert, Stu Mitchell and Sean Connelly, NIST, public domain in the United States. The cases, the networks, the tasks and the program are our own.
