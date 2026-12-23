---
original: 1eb9a58581b6
---
# How far a compromised host gets

Fictional case. A sound archive wants its agent’s host not to reach the backups, without cutting off the work. Here you have its network as it is today, the list of tasks and a program that counts what can be reached. Everything is a text file: the program doesn’t open connections, doesn’t look at your network and changes nothing in it.

You need Python 3.9 or later, on Linux, macOS or Windows. There’s nothing else to install, and you don’t need Internet, accounts or special permissions. On Windows, type `python` instead of `python3`.

## The files

| File | What it is |
| --- | --- |
| `inventario.txt` | The inventory: the eight hosts, what they are, which subnet they’re in and who looks after them |
| `tareas.txt` | The tasks: what has to keep working |
| `redes/antes.txt` | The network today: zones and rules |
| `redes/anillado-a.txt`, `redes/anillado-b.txt` and `tareas-anillado.txt` | The two plans in part 5. Open them only when you compare |
| `alcance.py` | The program that counts |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `plantilla.txt` | Where `trabajo/plan.txt` comes from |

`probar.sh` is for whoever maintains the class, and it solves the practice: don’t open it before you finish.

## What the names mean

The files and the output are in Spanish. These are the hosts:

| Host | What it is |
| --- | --- |
| `agente` | where an agent works that reads listeners’ messages |
| `oficina` | the office computer |
| `impresora` | the printer for the box labels |
| `admin` | the laptop used to administer the servers |
| `catalogo` | the web server with each recording’s record |
| `archivo` | the server with the digitized recordings |
| `copias` | keeps the backups of `catalogo` and `archivo` |
| `cabina` | the computer connected to the recorder that plays the tapes |

In part 5: `tableta` is a tablet, `camara` a camera, `base` the database, `mapas` the web server with maps and `guarda` the warden’s laptop.

In a network file, `zona` means zone, `permite` means allow and `todo` means any port. In `tareas.txt`, these are the tasks:

| Line | Task |
| --- | --- |
| `agente -> catalogo 443` | read the records and propose changes |
| `oficina -> catalogo 443` | look up and correct records |
| `oficina -> impresora 631` | print labels |
| `catalogo -> archivo 8443` | play a recording from its record |
| `cabina -> archivo 445` | save each digitized tape |
| `admin -> catalogo 22`, `admin -> archivo 22`, `admin -> copias 22` | administer each host |
| `copia catalogo 22`, `copia archivo 22` | a backup every night, in either direction |

In the output:

| Output | What it says |
| --- | --- |
| `Desde agente se alcanzan 6 de los otros 7 equipos, con 3 zonas` | From `agente`, 6 of the other 7 hosts can be reached, with 3 zones |
| `directo: misma zona` | directly: same zone |
| `directo: regla de la línea 7` | directly: the rule on line 7 |
| `pasando por otro: …` | through another host, with the shortest paths |
| `No se alcanzan: …` | Not reached. `ninguno` means none |
| `Aviso: la regla de la línea 9 no decide nada` | Notice: the rule on line 9 decides nothing, because both hosts are in the same zone |
| `bien` / `REVISAR` | right / look at this again |
| `copias se alcanza: …` | `copias` can be reached, and by which path |
| `Con estas tareas no se puede bajar de 2: …` | With these tasks you can’t go below 2 |
| `Todo bien` / `Quedan casos para revisar` | All good / There are still cases to look at |
| `sin contestar` | not answered |

## The commands

```sh
python3 alcance.py recorrer redes/antes.txt agente    # what can be reached from a host
python3 alcance.py tareas redes/antes.txt             # which tasks work, and whether the backups are reached
bash preparar.sh                                      # sets up trabajo/; doesn’t overwrite an existing one
bash check.sh ronda                                   # checks trabajo/respuestas.txt
bash check.sh plan                                    # checks trabajo/plan.txt
```

Without Bash: `python alcance.py preparar`, `python alcance.py comprobar ronda` and `python alcance.py comprobar plan`. `check.sh` with nothing after it checks both.

## How a network is written

```text
# Whatever follows a hash sign is a comment
zona sala: cabina
zona servidores: catalogo, archivo
permite cabina -> archivo 445
permite cabina -> servidores todo
```

- Each host goes in a single zone, and each zone is a subnet. Names are in lowercase and without accents.
- `permite SOURCE -> DESTINATION PORT`: the source and the destination are a host, a zone or several separated by commas. The port is a number, or `todo`.
- Whatever isn’t allowed between zones is dropped. Replies come back on their own. Within a zone everyone reaches everyone, rule or no rule.

## What the count does and doesn’t do

One host reaches another if they share a zone or if a rule lets it open a connection, on any port. Then it repeats from each host reached, as if that one had fallen too. If there are several equally short paths, it shows them all; it doesn’t show the longer ones.

It doesn’t know whether a host has flaws, whether someone reuses passwords, whether each host has its own firewall, whether the switch isolates ports, or which rules a real router has loaded.

## If something fails

- **`python3` isn’t found:** Python is missing. You can download it from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo/”:** your answers are in there. If you want to start again, rename it.
- **“no entiendo la línea”** (I don’t understand the line)**:** compare that line with the example above. The most common cause is a missing port.
- **“no están en ninguna zona”** (they aren’t in any zone)**:** your plan has to place all eight hosts.
- **“es un equipo y también una zona con otros equipos”** (it’s a host and also a zone with other hosts)**:** the program doesn’t know which one you mean. Rename the zone.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It checks plans that work and plans that don’t, and compares 400 random networks with another way of calculating what can be reached.
