---
original: ce85aed4730d
---
# DHCP · local practice

For class 10 of Data networks. These are two separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `dhcp.py`, `redes/`, `clase/`, `preparar.sh` and `check.sh` | The required practice: DHCP messages in files and what works with what was delivered | On any computer with Python 3.9 or later, with no network and as your regular user |
| `laboratorio.sh` | A real DHCP server and client, with network namespaces | Only on your own Linux virtual machine, with `sudo` |

## With messages in files

```sh
python3 dhcp.py leer clase/mensajes.txt 4                    # reads message 4
python3 dhcp.py intercambio redes/variante-a.txt recepcion   # the exchange
python3 dhcp.py probar redes/variante-a.txt recepcion        # what it received and what it reaches
python3 dhcp.py tiempos 8h 3h 9h     # the server is silent between hours 3 and 9
bash preparar.sh                     # sets up a random round in trabajo/, without overwriting another
bash check.sh ronda                  # reviews trabajo/respuestas.txt
bash check.sh red                    # reviews trabajo/centro.txt
```

Write your prediction before running each command. `dhcp.py` builds the messages byte by byte and reads them back. **It doesn’t open connections or look at your computer’s network.** `clase/mensajes.txt` and `clase/mensajes.pcap` were built by this program: they weren’t captured on a network.

A network is a text file:

| Line | What it says |
| --- | --- |
| `red 10.40.0.0/24` | The real network |
| `equipo NAME IP MAC [reenvia]` | A machine on that network. With `reenvia` (forwards), it acts as a router |
| `cliente NAME MAC` | A machine that asks for its configuration |
| `afuera NAME IP` | A destination on another network (“outside”) |
| `nombre NAME IP` | A name and its address |
| `resuelve IP` | Who answers name lookups |
| `libres IP IP` | Between which addresses it’s known that none was set by hand (“free”) |
| `dhcp IP` | The server. Below it go `rango` (range), `mascara` (mask), `router`, `dns` and `duracion` (duration): what it delivers |
| `tiene CLIENT IP/PREFIX router IP dns IP` | What a client received earlier and is still using (“has”) |

In this program, if the `router` line is missing, the server doesn’t deliver that setting. `dnsmasq` does something else: it delivers its own address.

It isn’t a complete simulator. It has no filters or machines that are off, a client that receives nothing doesn’t give itself a `169.254.x.x` address, it assumes the way back works, and addresses are handed out in the order the clients are listed. `check.sh` is for practicing, not for proving who wrote the answers.

The program’s output is in Spanish:

| It says | It means |
| --- | --- |
| `tipo de mensaje`, `servidor`, `duración`, `máscara` | message type, server, duration, mask |
| `renovar (T1)`, `volver a pedir (T2)` | renew, ask again |
| `dirección pedida`, `datos que pide` | address requested, settings it asks for |
| `LLEGA`, `NO LLEGA` | arrives, doesn’t arrive |
| `recién entregado`, `de antes` | just delivered, from earlier |
| `está en su red: se lo entrega directo` | it’s on its network: it delivers it directly |
| `se lo da a … que lo reenvía` / `y no reenvía` | it hands it to …, which forwards it / which doesn’t forward |
| `cree que … está en su red: pregunta por ARP y no le contestan` | it believes … is on its network: it asks with ARP and gets no answer |
| `no hay ruta, el programa recibe un error enseguida` | there’s no route, the program gets an error right away |
| `le pregunta a …, que no contesta consultas de nombres` | it asks …, which doesn’t answer name lookups |
| `no recibió ninguna configuración` | it received no configuration |
| `Nadie contesta: no hay ningún servidor DHCP` | No one answers: there’s no DHCP server |
| `el rango no tiene direcciones libres` | the range has no free addresses |
| `sin respuesta, sigue usando la dirección` | no answer, it keeps using the address |
| `a su servidor`, `a todos`, `Renueva hasta` | to its server, to everyone, renews until |
| `vence. Deja de usar la dirección` | it expires. It stops using the address |
| `el rango incluye direcciones que no se sabe si están libres; se sabe de … a …` | the range includes addresses not known to be free; those from … to … are |
| `no llega a … de los destinos con lo que recibió antes` | doesn’t reach … of the destinations with what it received earlier |
| `Ojo: en «router» también se entrega …, que no cumple esa función en esta red` | Note: under `router`, … is also delivered, which doesn’t do that job on this network |
| `sin contestar`, `revisala`, `no se entiende` | not answered, check it again, can’t be understood |

## With network namespaces

**It has not been run on a virtual machine yet.** It was written from the manual pages. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar              # sets it up; can be repeated: it deletes its own first
sudo bash laboratorio.sh pedir              # the client asks for its configuration from scratch
sudo bash laboratorio.sh servidor bien      # correct server; also: servidor mal (wrong), servidor apagado (off)
sudo bash laboratorio.sh ver                # shows it
sudo bash laboratorio.sh borrar             # deletes it
```

You need `dnsmasq-base`, `dhcpcd-base`, `tcpdump`, `iproute2`, `iputils-ping` and `procps`, the package names in Debian. Installing them may need the internet once.

The machines are the namespaces `rd10-switch`, `rd10-recepcion`, `rd10-servidor` and `rd10-router`. There’s no cable to the machine’s network: the DHCP server can hear only the lab’s client. What gets written to disk is `/run/rd10-lab` and the files `dhcpcd` keeps for the interface `rd10c`. If you already use any of those names for something else, don’t run it: `armar` and `borrar` delete them. Read the script before giving it `sudo`.

**If your virtual machine already uses `dhcpcd` for its own network, don’t run it.** That program takes commands on `/run/dhcpcd/sock`, a file that a network namespace doesn’t separate: the lab’s client could pass the command on to your machine’s. The script checks this before touching anything and refuses. The path comes from [dhcpcd(8)](https://manpages.debian.org/trixie/dhcpcd-base/dhcpcd.8.en.html). The refusal is tested with a fake socket; it was not tested with a machine’s real `dhcpcd`. The message is `Esta máquina ya usa dhcpcd para su propia red` (this machine already uses dhcpcd for its own network).

**Don’t run a DHCP server on a network you share with others:** the other machines could take their configuration from it.

## Maintenance

`bash probar.sh`, as a regular user, reads the messages again with different code and checks their checksums, the variants, the renewal, forty random rounds and several repairs of the part 5 network, good and bad. For `laboratorio.sh` it only checks, with a fake `ip`, that the commands name those four namespaces, that it can be repeated and that it refuses if it finds the `dhcpcd` socket.

`python3 dhcp.py guardar redes/variante-a.txt recepcion clase` builds the files in `clase/` again. If the bytes change, the ones in part 2 of the practice have to change too.
