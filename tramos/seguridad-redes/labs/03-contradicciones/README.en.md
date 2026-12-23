---
original: 5df0fe97e1f3
---
# Who is who on the workshop’s network

Fictional case. A kite workshop saved three captures of its network and has a list of the hosts it expects to find. Here are the files and a program that shows them and checks your answers.

Everything is invented. The captures were built by a program: they weren’t taken from a network. Nothing in this lab opens connections, looks at your network or sends packets, and it doesn’t explain how to do that either.

You need Python 3.9 or later, on Linux, macOS or Windows. There’s nothing else to install, and you don’t need Internet, accounts or special permissions. On Windows, type `python` instead of `python3`.

## The files

| File | What it is |
| --- | --- |
| `equipos.txt` | The list: expected hosts, planned changes and what each service has to hand out |
| `capturas/arp.pcap` | Part 2: ARP questions, replies and announcements |
| `capturas/dhcp.pcap` | Part 3: three hosts ask for an address |
| `capturas/anuncios.pcap` | Part 3: IPv6 router advertisements |
| `hallazgos.txt` | The switch’s table and what was found by following the cables. Open it only in part 5 |
| `capturas.py` | The program that shows the captures and checks |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `plantillas/` | Where the files in `trabajo/` come from |

`armar.py` and `probar.sh` are for whoever maintains the class and have the answers: don’t open them before you finish.

## What the list says

The files and the output are in Spanish. These are the lines of `equipos.txt`:

| Line | What it is |
| --- | --- |
| `router` | the way out to the Internet |
| `reparto` | hands out addresses over DHCP and answers names |
| `respaldo` | backup router: it also advertises the prefix |
| `planos` | keeps the designs; it has a single network card |
| `costura` | the sewing room’s computer |
| `mesa` | the design computer; the captures were taken here |
| `catalogo` | the sales computer |
| `plotter` | cuts the fabric |
| `cambio plotter` | planned change: 2026-03-03, new network card, done by Nilda |
| `dhcp` | what an offer has to carry: server, router, DNS and who sends it |
| `anuncio` | what an advertisement has to carry: the prefix and who sends it |

The random round has its own list. In it, `fotos` keeps the photos, `ventas` is where the capture was taken, `deposito` is the storeroom’s computer and `camara` watches the door and has a planned change of card.

## The commands

```sh
python3 capturas.py ver capturas/arp.pcap    # shows the packets, numbered
bash preparar.sh                             # sets up trabajo/; doesn’t overwrite an existing one
bash check.sh casos                          # checks trabajo/casos.txt
bash check.sh ronda                          # checks trabajo/ronda.txt
bash check.sh medida                         # checks trabajo/medida.txt
```

Without Bash: `python capturas.py preparar` and `python capturas.py comprobar casos`, or `ronda`, or `medida`. `check.sh` on its own checks all three.

## How a packet is read

```text
 2  09:00:00.001  00:00:5e:00:53:10 > 00:00:5e:00:53:20
    ARP respuesta: 192.168.70.10 está en 00:00:5e:00:53:10
```

Above: the number, the time in UTC, the sender’s MAC and the receiver’s. Below: the IP addresses, if there are any, and what the packet says. `ff:ff:ff:ff:ff:ff` is for everyone, and the ones that start with `33:33` are for an IPv6 group. In DHCP, `xid` is the number that ties a request to its replies.

| In the output | What it means |
| --- | --- |
| `ARP pregunta: ¿quién tiene A? Pregunta B, que está en M` | ARP question: who has A? Asked by B, which is at M |
| `ARP pregunta: ¿alguien usa A? Pregunta M, todavía sin dirección` | ARP question: does anyone use A? Asked by M, which has no address yet |
| `ARP respuesta: A está en M` | ARP reply: A is at M |
| `ARP aviso para todos: A está en M` | ARP announcement to everyone: A is at M |
| `ping, pedido` / `ping, respuesta` | ping request / ping reply |
| `para M, dirección A, servidor S, router R, dns D` | for M, address A, server S, router R, DNS D |
| `pide A, al servidor S` | asks for A, from server S |
| `pregunta qué routers hay` | asks which routers there are |
| `anuncio de router: prefijo P, sirve como router N s` | router advertisement: prefix P, works as a router for N seconds |
| `pregunta quién tiene A (comprueba que esté libre)` | asks who has A (checking that it’s free) |

## How answers are written

In `casos.txt` and `ronda.txt` there are two lines per capture:

```text
arp paquetes: 4, 7
arp mac: 00:00:5e:00:53:c0
```

- **paquetes** (packets): the numbers of the ones that contradict the list. One is enough; if you put several, all of them have to be right. One that only shows a consequence isn’t counted as a mistake, but it isn’t enough on its own.
- **mac**: that of whoever sent that packet. The last two digits are accepted.
- If nothing contradicts the list, `ninguna` (none) on both lines.

In `medida.txt`, ports are separated by commas, and whatever is left empty isn’t used:

| Line | What it is |
| --- | --- |
| `aislar` | ports that can’t talk to each other |
| `dhcp solo desde` | the only ports from which the switch accepts DHCP replies |
| `anuncios solo desde` | the only ports from which it accepts router advertisements |
| `vigilar` | a program warns when something doesn’t match the list, and someone reads it: `si` (yes) or `no` |

## What the check says

- `bien` is right and `REVISAR` is something to look at again. `coincide` means it matches.
- `no contradice la lista`: that packet doesn’t contradict the list. `muestra una consecuencia, no quién lo dijo`: it shows a consequence, not who said it.
- `falta el paquete…`: the packet that contradicts the list is missing. `esa no es la MAC…`: that isn’t the MAC in the packet you chose. `sin contestar`: not answered.
- In `medida`: `frenada` (stopped), it doesn’t reach the three desk computers; `vigilada` (monitored), it arrives and someone is watching; `REVISAR … nadie se entera`, it arrives and no one finds out. `se cortó`: that task was cut off. `sigue todo`: everything keeps working.

## The findings

Read this only in part 5. This is what `hallazgos.txt` says.

<details>
<summary>hallazgos.txt, in English</summary>

**The switch’s address table**, read on 2026-03-03 at 09:15 UTC: port 1, `:01`; port 2, `:02`; port 3, `:10`; port 4, `:11`; port 5, `:20`; port 6, `:31`; port 7, `:77`; port 8, `:88`; port 9, `:03`; port 10, `:21`.

**What Nilda found by following the cables, at 09:30:**

- **Port 7.** The computer that acted as `planos` until January. It has 192.168.70.10 set by hand, from when it was the server. Its log says it started at 09:08. Ramiro says he turned it on to look for an old design.
- **Port 8.** A home router, with no label. It hands out 192.168.8.x addresses and advertises 2001:db8:99::/64. It’s behind a cupboard. No one says they plugged it in.

The change log mentions neither of them.

</details>

## What the calculation does and doesn’t do

`comprobar` compares each capture with the list: the IP and MAC pair, the server, router and DNS in each offer, and who advertises and with which prefix. It doesn’t check your explanations: compare those with the solution.

`medida` applies three rules: two isolated ports don’t talk to each other, an offer or an advertisement only comes in through the chosen ports, and monitoring stops nothing. It doesn’t test a real switch, which may have faults or different options, and it only looks at whether the message reaches `mesa`, `costura` and `catalogo`.

## If something fails

- **`python3` isn’t found:** Python is missing. It can be downloaded from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo/”** (there’s already a `trabajo/` folder): your answers are there. If you want to start again, rename it.
- **“no entiendo…”** (I don’t understand) **or “falta el renglón…”** (the line is missing): some line lost what comes before the colon. Compare it with the file in `plantillas/`.
- **“no es una captura de esta clase”** (it isn’t a capture from this class): `ver` only reads the lab’s `.pcap` files.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It checks that the saved captures are the ones `armar.py` builds, tries answers that are valid and that aren’t, and goes through 600 random rounds. If `tcpdump` is there, it also checks that it reads them without reporting errors.
