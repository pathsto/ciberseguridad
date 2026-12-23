---
original: 8ce8a6d9fda0
---
# The switch and ARP · local practice

For class 3 of Data networks. These are two separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `red.py`, `redes/`, `preparar.sh` and `check.sh` | The required practice: a network in text and the rules of the switch and of ARP | On any computer with Python 3.9 or later, with no network and as your regular user |
| `laboratorio.sh` | Four machines and a switch, with network namespaces | Only on your own Linux virtual machine, with `sudo` |

## With the network in text

```sh
python3 red.py seguir redes/tramas.txt             # each frame, and the tables at the end
python3 red.py capturar redes/arp.txt notebook     # what is seen on one machine's cable
bash preparar.sh     # sets up a random round in trabajo/, without overwriting another
bash check.sh        # reviews trabajo/respuestas.txt; exits with 0 if all eight are right
```

Write your prediction before running each command. A network is a text file. First come the machines, one per port, and then the events, one per line:

| Line | What it does |
| --- | --- |
| `puertos 5` | How many ports the switch has. All of them have something plugged in and turned on |
| `vence switch 120`, `vence vecinos 900` | The time limits, in seconds |
| `equipo NAME puerto N ip IP/PREFIX via ROUTER` | A machine. `via` is its default gateway. `ip` and `via` can be left out. With `router` instead of `equipo`, it forwards |
| `trama SOURCE DESTINATION` | A single frame. The destination can be `todos` (everyone) |
| `enviar SOURCE IP`, `pedir SOURCE IP` | A packet, or a packet and its reply, with ARP if needed |
| `esperar SECONDS` | Time goes by with no frames |
| `mover NAME PORT` | The machine changes port without the switch finding out |
| `vaciar switch`, `vaciar NAME` | Deletes the switch table or a machine’s neighbor table |
| `apagar NAME`, `encender NAME` | The machine stops receiving, or comes back |

**The program calculates, it doesn’t observe.** It doesn’t open connections or look at your computer’s network. Nor is it a complete simulator: there is one machine per port, a single ARP question each time, and an expired entry is deleted, without the intermediate step Linux has. It doesn’t show what happens beyond the router. `check.sh` calculates the answers with the same rules: it’s for practicing, not for proving who wrote them.

The program’s output is in Spanish. The practice text has a table with what each part means.

## With network namespaces

**It has not been run on a virtual machine yet.** It was written from the manual pages. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar     # can be repeated: it deletes its own and sets it up again
sudo bash laboratorio.sh ver       # the switch table and the neighbor tables
sudo bash laboratorio.sh borrar    # deletes it
```

You need `iproute2`, `iputils-ping`, `procps` and `tcpdump`, the package names in Debian. Installing them may need the internet once. The namespaces are `rd3-switch`, `rd3-edicion`, `rd3-impresora`, `rd3-notebook` and `rd3-router`, and nothing connects to the machine’s network. If you already use any of those names for something else, don’t run it: `armar` and `borrar` delete them. Read the script before giving it `sudo`.

## Maintenance

`bash probar.sh`, as a regular user, checks the frames in each file, the two time limits and thirty random rounds, solved another way. For `laboratorio.sh` it only checks, with a fake `ip`, that the commands name those five namespaces and that it can be repeated. In CI the real network can’t be set up: `unshare -Urn` answers `Operation not permitted`.
