---
original: f3c48f6445c0
---
# Notices, TTL and MTU · local practice

For class 5 of Data networks. These are two separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `avisos.py`, `redes/`, `preparar.sh` and `check.sh` | The required practice: networks in text and the rules of the class | On any computer with Python 3.9 or later, with no network and as your regular user |
| `laboratorio.sh` | The clinic’s network, with network namespaces | Only on your own Linux virtual machine, with `sudo` |

## With networks in text

```sh
python3 avisos.py mandar redes/clinica.txt recepcion placas datos=1400
python3 avisos.py trazar redes/clinica.txt recepcion placas
bash preparar.sh     # sets up a random round in trabajo/, without overwriting another
bash check.sh        # reviews trabajo/respuestas.txt; exits with 0 if all seven are right
```

Write your prediction before running each command. A network is a text file: `equipo` (machine) or `router` and a name, and its lines below.

| Line | What it means |
| --- | --- |
| `interfaz 10.5.0.1/30 mtu 1400` | Its address and the MTU of that link; without `mtu`, 1500 |
| `ruta 192.168.60.0/24 via 10.5.0.2` | A row of its table. Those of the connected networks aren’t written |
| `calla` | It doesn’t send ICMP notices of its own |
| `filtra` | It doesn’t let other machines’ notices through |

A machine that isn’t in the file is an absent machine. In the answers to the round, the numbers (`3/1`), another order of the three items and the English words `arrives`, `no-route`, `absent` and `yes` are also accepted. The meaning of the program’s Spanish output is in the practice.

**The program calculates, it doesn’t observe.** It doesn’t open connections or look at your computer’s network. It assumes that the reply to a `ping` goes out without DF, as in [the Linux 6.12 kernel](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/icmp.c), and that each router looks at the route, the TTL, the size and the neighbor, in that order. It has no timings, limits on notices, `rp_filter`, memory of the reported MTU or lost fragments. In IPv6 it doesn’t split at the source either. `check.sh` calculates the answers with the same rules. It’s for practicing, not for proving who wrote them.

## With network namespaces

**It has not been run on a virtual machine yet.** It was written from the manual pages. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar     # can be repeated: deletes its own and sets it up again
sudo bash laboratorio.sh ver       # shows it
sudo bash laboratorio.sh callar    # r1 stops sending and passing on two types of notice
sudo bash laboratorio.sh hablar    # gives them back
sudo bash laboratorio.sh borrar    # deletes it
```

It needs `iproute2`, `iputils-ping`, `iputils-tracepath`, `nftables`, `procps` and `tcpdump`, the package names on Debian. Installing them may need the internet once. The four machines are the namespaces `rd5-recepcion`, `rd5-r1`, `rd5-r2` and `rd5-placas`, and nothing connects to the machine’s network. The filter from `callar` stays inside `rd5-r1`. If you already use any of those names for something else, don’t run it: `armar` and `borrar` delete them. Read the script before giving it `sudo`.

## Maintenance

`bash probar.sh`, as a regular user, checks the four faults, the size limits, the traces and thirty random rounds, solved another way. Of `laboratorio.sh` it only checks, with a fake `ip`, that the commands name those four namespaces and that it can be repeated. In CI the real network can’t be set up: that user has no permission to create interfaces.
