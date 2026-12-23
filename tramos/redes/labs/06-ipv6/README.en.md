---
original: cdaf460ac86c
---
# IPv6 on the same network · local practice

For class 6 of Data networks. These are two separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `red6.py`, `redes/`, `preparar.sh` and `check.sh` | The required practice: addresses and networks in text | On any computer with Python 3.9 or later, with no network and as your regular user |
| `laboratorio.sh` | The print shop with IPv4 and IPv6, with network namespaces | Only on your own Linux virtual machine, with `sudo` |

## With networks in text

```sh
python3 red6.py escribir 2001:0db8:0020:0000:0000:0000:0000:0030
python3 red6.py formar fe80::/64 mac 00:00:5e:00:53:10
python3 red6.py direcciones redes/imprenta.txt caja
python3 red6.py probar redes/imprenta.txt caja 2001:db8:20::30
python3 red6.py --sin-ipv4 pedir redes/imprenta.txt caja plotter.imprenta.test 8080
bash preparar.sh       # sets up a random round in trabajo/, without overwriting another
bash check.sh ronda    # reviews trabajo/respuestas.txt
bash check.sh red      # reviews trabajo/inmobiliaria.txt
bash check.sh          # both; exits with 0 if they are right
```

Write your prediction before running each command. **The program calculates, it doesn’t observe:** it doesn’t open connections or look at your computer’s network. Its output is in Spanish; the practice has a table with what each message means.

A network is a text file. These are its lines:

| Line | What it says |
| --- | --- |
| `equipo caja`, `router r1` | a machine starts; the router doesn’t build addresses from other machines’ advertisements |
| `interfaz eth0 mostrador 00:00:5e:00:53:10` | interface: name, cable it’s plugged into and MAC |
| `ip 2001:db8:20::30/64` | an address set by hand on that interface |
| `anuncia 2001:db8:10::/64` | the router advertises that prefix on that cable, and offers itself as the default route |
| `anuncia-dns 2001:db8:10::53` | in the same advertisement, a name server |
| `reenvia ipv4 ipv6` | what it forwards |
| `final mac`, `final estable KEY` | how the machine builds the final part: with the MAC or stable, with a key |
| `temporal 6c1e:93d7:0a5b:e248` | in addition, a temporary address with that final part |
| `ruta ::/0 via fe80::1%eth0` | a route set by hand |
| `dns 192.168.10.53` | whom it asks for names |
| `escucha :: 8080` | a program that accepts requests on that port |
| `nombre plotter.imprenta.test 2001:db8:20::30` | an address for a name |

It isn’t a complete simulator. It has no filters, timings, error notices or neighbors that are switched off. In this program, `escucha ::` accepts only IPv6; on Linux it depends on a setting and on the program. `estable` uses the idea in RFC 7217, but it isn’t Linux’s code: the numbers won’t match your machine’s. `check.sh` accepts any repair that works. It’s for practicing, not for proving who wrote it.

## With network namespaces

**It has not been run on a virtual machine yet.** It was written from the manual pages. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar          # can be repeated: it deletes its own things and sets up again
sudo bash laboratorio.sh armar opaca    # the same, but caja's final part doesn't come from its MAC
sudo bash laboratorio.sh ver            # shows addresses and routes
sudo bash laboratorio.sh sin-ipv4       # removes IPv4 from the three simulated machines
sudo bash laboratorio.sh borrar         # deletes everything the lab created
```

You need `iproute2`, `iputils-ping`, `procps`, `tcpdump` and `radvd`, the package names on Debian. Installing them may need the internet once. `radvd` is the program that sends the router’s advertisements: the lab runs its own, inside `rd6-r1`. If the package also left a service and you don’t use it, turn it off with `sudo systemctl disable --now radvd`. The lab’s own runs as root while the lab is set up. It leaves `r1`’s physical address out of its advertisements (`AdvSourceLLAddress off`), so that `caja` has to ask for it; on a real network it’s usually there.

The three machines are the namespaces `rd6-caja`, `rd6-r1` and `rd6-plotter`, and nothing connects to the machine’s network. If you already use any of those names, or the folder `/run/rd6-lab`, for something else, don’t run it: `armar` and `borrar` delete them. Read the script before giving it `sudo`.

## Maintenance

`bash probar.sh`, as a regular user, checks the calculations, the paths, twenty random rounds solved another way and several repairs of the letting agency, good and bad. For `laboratorio.sh` it only looks, with a fake `ip`, at whether the commands name those three namespaces and whether it can be repeated. The real network can’t be set up in the CI: `unshare -Urn` answers `Operation not permitted`.
