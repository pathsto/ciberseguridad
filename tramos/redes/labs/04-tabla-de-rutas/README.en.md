---
original: 560ba8a803f6
---
# Routing tables · local practice

For class 4 of Data networks. These are two separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `rutas.py`, `redes/`, `preparar.sh` and `check.sh` | The required practice: tables in text and the longest-prefix rule | On any computer with Python 3.9 or later, with no network and as your regular user |
| `laboratorio.sh` | Two networks joined by a router, with network namespaces | Only on your own Linux virtual machine, with `sudo` |

## With tables in text

```sh
python3 rutas.py elegir redes/central.txt central 172.16.0.77
python3 rutas.py recorrer redes/imprenta-a.txt caja plotter
bash preparar.sh     # sets up a random round in trabajo/, without overwriting another
bash check.sh        # reviews trabajo/respuestas.txt; exits with 0 if all six are right
```

Write your prediction before running each command. A network is a text file: `equipo` (machine) or `router` and a name, its `interfaz` (interface) lines and its `ruta <destination> via <router>` (route) lines. The difference between `equipo` and `router` is that the second one forwards. The row of each connected network isn’t written: it comes from the interface.

The program doesn’t open connections or look at your computer’s network. Nor is it a complete simulator: it doesn’t trace the way back if the request doesn’t arrive, and it has no filters, error notices, timings or machines that are off. `check.sh` calculates the answers with the same rule. It’s for practicing, not for proving who wrote them.

The program’s output is in Spanish: `la incluye` is “covers it,” `usa` is “uses,” `conectada` is “connected,” `IDA` is “way there,” `VUELTA` is “way back,” `LLEGA` is “arrives,” `NO LLEGA` is “doesn’t arrive,” `ninguna fila incluye a` is “no row covers,” `no está en una red conectada a` is “isn’t in a network connected to” and `el pedido no llegó, así que … no contesta` is “the request didn’t arrive, so … doesn’t reply.”

## With network namespaces

**It has not been run on a virtual machine yet.** It was written from the manual pages. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar     # can be repeated: it deletes its own and sets it up again
sudo bash laboratorio.sh ver       # shows it
sudo bash laboratorio.sh borrar    # deletes it
```

You need `iproute2`, `iputils-ping`, `procps` and `tcpdump`, the package names in Debian. Installing them may need the internet once. The three machines are the namespaces `rd4-caja`, `rd4-r1` and `rd4-plotter`, and nothing connects to the machine’s network. If you already use any of those names for something else, don’t run it: `armar` and `borrar` delete them. Read the script before giving it `sudo`.

## Maintenance

`bash probar.sh`, as a regular user, checks the rows chosen, the traces and twenty random rounds, solved another way. For `laboratorio.sh` it only checks, with a fake `ip`, that the commands name those three namespaces and that it can be repeated. In CI the real network can’t be set up: `unshare -Urn` answers `Operation not permitted`.
