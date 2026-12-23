---
original: 47d672f57f38
---
# A small network that can be checked · local practice

For class 15 of Data networks. These are two separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `red.py`, `red.txt`, `ejemplo/`, `casos/`, `informe/`, `plantillas/`, `preparar.sh` and `check.sh` | The required practice: networks, tables and rules written as text | On any computer with Python 3.9 or later, with no network and as your regular user |
| `laboratorio.sh` | The three networks and their router, with network namespaces | Only on your own Linux virtual machine, with `sudo` |

## With text files

```sh
bash preparar.sh           # sets up trabajo/ with the templates, without overwriting another
bash check.sh tabla        # compares trabajo/tabla.txt with the meeting notes
bash check.sh reglas       # compares trabajo/reglas.nft with your own table
python3 red.py revisar ejemplo/red.txt ejemplo/tabla.txt ejemplo/reglas.nft
python3 red.py probar  ejemplo/red.txt ejemplo/reglas.nft clienta sierra tcp 8080 ipv4   # what whoever asks sees
python3 red.py mirar   ejemplo/red.txt ejemplo/reglas.nft clienta sierra tcp 8080 ipv4   # what is seen on the router
python3 red.py decide  ejemplo/red.txt ejemplo/reglas.nft clienta sierra tcp 8080 ipv4   # which rule decided
```

A dash on its own, instead of the rules file, is the router with no filter at all. Write your prediction before running each command. `check.sh` says what isn’t met, not how to fix it, and exits with 0 only if everything is right. It’s for practicing, not for proving who wrote it.

**How a network is written.** One thing per line:

```text
interfaz servicios 10.51.20.1/24 2001:db8:51:20::1/64     # a network, with the router’s address on it
equipo sierra servicios 10.51.20.30 2001:db8:51:20::30    # name, network and addresses
escucha sierra tcp *:8080                                 # * is IPv4 and IPv6; 0.0.0.0 and [::] are just one
```

There are two faults that can be added: `sin-router-ipv4` or `sin-router-ipv6` at the end of a machine, if it’s missing its default route, and `router no-reenvia ipv4` or `ipv6`.

**How a table is written.** Eight columns separated by `|`: number, from, to, protocol, port, families, whether it’s allowed and why. The source is a network or a machine. The destination can also be `router`. The protocol is `tcp`, `udp`, both (`udp tcp`), `ping` or `vecinos` (neighbors), and these last two have a dash as the port. The families are `ipv4`, `ipv6` or both (`ipv4 ipv6`). Whether it’s allowed is `si` (yes) or `no`. A “yes” row allows the request, its replies and the ICMP notices that talk about it. **The source is the interface the request comes in on**, not the address the packet states.

**Which rules it understands.** A small part of the `nft` language:

- `ip`, `ip6` and `inet` tables; filter chains `input`, `forward` and `output` (this last one is read and not used);
- `iifname`, `oifname`, `ip` and `ip6` with `saddr` and `daddr`, `tcp`, `udp` and `th` with `sport` and `dport`, `icmp type`, `icmpv6 type`, `ct state`, `meta l4proto` and `meta nfproto`, with `!=`, `{ }` sets and port ranges;
- `accept`, `drop`, `reject`, `counter` and `comment`.

If something isn’t in that list, it names the line and stops. It doesn’t understand `flush ruleset`, and ports are written as numbers: `22`, not `ssh`. To empty the simulated router there is `laboratorio.sh`. With several chains in the same place, it goes through them in the order they are written, not by priority: that changes who decides, not whether the packet gets through.

**What it tests and what it doesn’t.** `revisar` takes the values that appear in your rules and in your table, and tests one example of each kind of request they tell apart: TCP, UDP, `ping`, another ICMP message and GRE, from each network, to each machine and to the router. Over IPv6 it also tests with a link-local address (`fe80:`), as the source and as the router’s address: every interface has one. It’s a sample, not everything that can cross a network. Also:

- it looks only at the rules: the network’s faults are seen by `probar` and `mirar`;
- it accepts, without requiring a row, the neighbor and router advertisement messages your rules let in;
- it doesn’t look at what the router itself creates, or test with source addresses from outside the three networks, or with multicast or broadcast destinations, except the neighbor ones;
- if neighbor questions and answers don’t get in on an interface, both those sent from a link-local address and those sent from a global one, it takes the whole of IPv6 on that network as cut off. On a real network it may take a while to notice.

It doesn’t open connections, it doesn’t look at your computer’s network and it doesn’t use `nft`: it accepting a file doesn’t mean `nft` will.

**The program’s output is in Spanish:** `ve` is “sees,” `contesta` is “it answers,” `sin respuesta` is “no reply,” `rechazada` is “refused,” `el pedido` is “the request,” `la respuesta` is “the reply,” `un aviso de rechazo` is “a refusal,” `nada` is “nothing,” `por donde entra` is “where it comes in” and `por donde sale` is “where it goes out.” In the checks, `fila` is “row,” `nota` is “note,” `tiene que pasar y no pasa` is “it has to get through and doesn’t,” `no tiene que pasar y pasa` is “it must not get through and does,” `de más` is “beyond the table,” `y otros puertos` is “and other ports,” `regla` is “rule” and `política` is “policy.” `La tabla se cumple, y no pasa nada más de lo que este programa prueba` is “the table is met, and nothing else gets through among what this program tests.” `con una dirección link-local` is “with a link-local address,” and `router, por su dirección link-local` is “router, through its link-local address.” `Las reglas no cumplen la tabla` is “the rules don’t meet the table.” `no llega a forward: el router no reenvía` is “it doesn’t reach `forward`: the router doesn’t forward.”

About your table it may say: `la tabla está vacía`, “the table is empty”; `falta el porqué`, “the reason is missing”; `hay algo que necesita y tu tabla no lo permite`, “it needs something and your table doesn’t allow it”; `permite algo que ninguna nota necesita`, “it allows something no note needs”; `es un pedido que no se concede, y falta la fila que lo prueba`, “it’s a request that isn’t granted, and the row that tests it is missing”; `faltan filas que tengan que fallar: van cuatro pedidos distintos o más, a un puerto donde algo escucha, y no todos desde la misma red`, “rows that have to fail are missing: there should be four different requests or more, to a port where something listens, and not all from the same network”; `dicen lo contrario sobre un mismo pedido`, “they say opposite things about the same request”; `origen y destino están en la misma red`, “source and destination are on the same network”; `en esa red nadie escucha ahí. La fila vale, pero no cuenta entre las cuatro`, “on that network nobody listens there; the row is fine, but it doesn’t count among the four”; and `La tabla dice lo que piden las notas`, “the table says what the notes ask for.” An error that says `no conozco` means “I don’t know,” and `no se entiende`, “it can’t be understood”: check the line it names.

The names of the networks are `trabajo` (work), `servicios` (services) and `invitados` (guests). The folder with your answers is also called `trabajo/`.

## With network namespaces

**It hasn’t been run on a virtual machine yet.** It was written from the manual pages, and no rules file has been loaded with `nft`. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar                       # can be repeated: deletes its own and sets it up again
sudo bash laboratorio.sh cargar trabajo/reglas.nft   # checks the file and loads it on the simulated router
sudo bash laboratorio.sh sin-reglas                  # empties the simulated router, for the control test
sudo bash laboratorio.sh ver                         # shows it
sudo bash laboratorio.sh borrar                      # deletes it
```

You need `iproute2`, `nftables`, `procps`, `curl`, `tcpdump` and `python3`, using Debian’s package names. Installing them may need the internet once. The namespaces are `rd15-trabajo`, `rd15-servicios`, `rd15-invitados` and `rd15-r1`, and nothing is connected to the machine’s network. Each of the first three acts as all the machines on its network. The rules are loaded and emptied only on `rd15-r1`. If you already use one of those names for something else, don’t run it: `armar` and `borrar` delete them. Read the script before giving it `sudo`.

It doesn’t set up DHCP, IPv6 advertisements, DNS or HTTPS: that’s for your project.

## Maintenance

`bash probar.sh`, as a regular user, checks the results the class cites, good and bad tables and rules against the checkers, more than forty one-at-a-time changes to a good set of rules, rules that confuse link-local addresses with neighbor messages and forty thousand random requests against a list written by hand. For `laboratorio.sh` it only looks, with a fake `ip`, at whether the commands name those four namespaces, the addresses are the ones in `red.txt`, it can be repeated and it doesn’t empty the rules if the new ones have an error. CI doesn’t set up the real network: `laboratorio.sh` has to be tested on a virtual machine, and that hasn’t been done yet.
