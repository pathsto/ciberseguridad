---
original: 2e7e65acb8c3
---
# An egress list

Fictional case. A workshop that restores trams wants its agent’s host to go out only where its tasks need. Here you have the tasks, a week of logs and a program that applies your list. Everything is a text file with made-up data: the program doesn’t open connections, doesn’t look at your network and changes nothing in it.

You need Python 3.9 or later, on Linux, macOS or Windows. There’s nothing else to install, and you don’t need Internet, accounts or special permissions. On Windows, type `python` instead of `python3`.

## The files

| File | What it is |
| --- | --- |
| `tareas.txt` | The tasks: everything the `agente` host has to do |
| `registros/semana.txt` | Where it went out during a week |
| `ejemplo.txt` | Six requests to try a list with |
| `campanas/` | The list, the log and the requests for part 6. Open them only when you compare |
| `salida.py` | The program that decides. Read it only when you finish |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `plantilla.txt` | Where `trabajo/lista.txt` comes from |
| `tinyproxy/` | The configuration for the optional part, not tested yet |

`probar.sh` is for whoever maintains the class, and it solves the practice: don’t open it before you finish.

## What the files say

The files and the output are in Spanish. This is `tareas.txt`:

1. Read customers’ messages and send quotes. Monday to Saturday. `correo.tranvias.example`, port 443.
2. Consult the model that drafts the quotes. Monday to Saturday. `api.modelo.example`, port 443.
3. Download the varnish price list and the photos of the colors. Monday, Wednesday and Friday. `precios.barnices.example`, port 8443. It downloads the photos one minute later, from another host of the same supplier. Which one still has to be written down.
4. Update the host’s programs. Every day. `paquetes.sistema.example`, port 443.
5. Download the cost index, to adjust prices. The 15th of each month. `indices.costos.example`, port 443.

It’s the complete list of its tasks. For all of that, the programs go out through the workshop’s proxy, which answers at 192.168.50.2, port 3128. They look it up by name on the workshop’s DNS server, which answers at 192.168.50.3, port 53. If that server doesn’t know a name, it asks outside and brings back the answer.

In `registros/semana.txt`, the columns are date, time, who logged it (`proxy` or `router`), form, destination, address, bytes up (`subidos`) and bytes down (`bajados`). Times are in UTC. `proxy` lines are what it asked the proxy for; `router` lines, what it sent without going through the proxy. The address is the one that name had at that moment.

In the output:

| Output | What it says |
| --- | --- |
| `PASA` / `NO` | it goes through / it doesn’t |
| `el nombre está, con otro puerto` | the name is there, with another port |
| `ese nombre no está en la lista` | that name isn’t in the list |
| `pide una dirección y la lista tiene nombres` | it asks for an address and the list has names |
| `no va al proxy ni al servidor de DNS` | it goes neither to the proxy nor to the DNS server |
| `no es el servidor de DNS de la lista` | it isn’t the list’s DNS server |
| `veces`, `días` | times, days |
| `SE CORTA` / `SE CUELA` | gets cut off / slips through |
| `bien` / `REVISAR` / `Aviso` | right / look at this again / notice |
| `hay 2 pedidos necesarios que no pasan` | 2 necessary requests don’t go through |
| `ninguna tarea necesita …` | no task needs … |
| `deja pasar nombres que ninguna tarea usa` | lets through names no task uses |
| `falta anotar, con #, qué tarea la necesita` | still to note, with #, which task needs it |
| `Todo bien` / `Quedan casos para revisar` | all good / there are still cases to look at |

## The commands

```sh
python3 salida.py resumir registros/semana.txt                            # groups the week by destination
bash preparar.sh                                                          # sets up trabajo/; doesn’t overwrite an existing one
python3 salida.py aplicar trabajo/lista.txt ejemplo.txt                   # what happens with each request
python3 salida.py por-ip trabajo/lista.txt registros/semana.txt 2026-11-02   # with that day’s addresses
bash check.sh lista                                                       # checks trabajo/lista.txt
bash check.sh ronda                                                       # checks trabajo/respuestas.txt
```

Without Bash: `python salida.py preparar`, `python salida.py comprobar lista` and `python salida.py comprobar ronda`. `check.sh` with nothing else checks both.

## How a list is written

```text
# Lo que sigue a un numeral es un comentario
permite correo.tranvias.example 443     # tarea 1
dns 192.0.2.53
```

- The first line says that whatever follows a hash sign is a comment.
- `permite NAME PORT`: the proxy accepts that name on that port. Only the name goes there, without `https://` or slashes. Upper or lower case doesn’t matter.
- `*.ejemplo.example` holds for every name that ends that way, and not for `ejemplo.example` alone.
- `dns ADDRESS`: the router lets you reach that server, on port 53, over UDP and TCP. The one in the example isn’t the workshop’s.
- Reaching the proxy is already allowed. Everything else is dropped.

## How a request is written

- `proxy CONNECT NAME:PORT`: it asks the proxy, which decides with the `permite` lines.
- `directo TCP ADDRESS:PORT` or `directo UDP ADDRESS:PORT`: it doesn’t go through the proxy, and the router decides. An IPv6 address goes in square brackets.

## What it checks and what it doesn’t

`check.sh lista` asks that everything in `tareas.txt` goes through and that no line opens anything else. The order doesn’t matter, and if a line’s reason is missing it gives a notice without failing. A wildcard is always marked: in this case all the names that are needed are known.

It doesn’t know what goes inside a tunnel, which name the DNS server is asked for, whether `tareas.txt` is complete or what a real router or proxy has loaded.

## If something fails

- **`python3` isn’t found:** Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo/»** (there’s already a trabajo/ folder): your answers are there. If you want to start again, rename it.
- **«va el nombre del servicio, no su dirección»** (the service’s name goes here, not its address): the list is made of names. Addresses go only in the `dns` line.
- **«no entiendo el destino»** (I don’t understand the destination): compare that line with the example above. The most common thing is that the port is missing.
- **«hay … que no pasan»** (some don’t go through): mark each task in `tareas.txt` with the line that covers it.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It checks lists that work and lists that don’t, and a thousand random rounds against the reference list. It doesn’t test the tinyproxy part.
