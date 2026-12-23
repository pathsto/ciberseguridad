---
original: 66bf4e9f0c94
---
# NAT and stateful filtering · local practice

For class 14 of Data networks. These are two separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `filtro.py`, `red.txt`, `reglas/`, `paquetes/`, `capturas/`, `preparar.sh` and `check.sh` | The required practice: rules and packets written as text | On any computer with Python 3.9 or later, with no network and as your regular user |
| `laboratorio.sh` | The bookshop’s router, with network namespaces | Only on your own Linux virtual machine, with `sudo` |

## With rules and packets in text

```sh
python3 filtro.py pasar reglas/orden.nft paquetes/orden.txt    # which rule decides each packet, and how it leaves
python3 filtro.py tabla reglas/nat.nft paquetes/manana.txt     # the entries that remain
bash preparar.sh           # sets up trabajo/ with a random round and a template, without overwriting another
bash check.sh ronda        # reviews trabajo/respuestas.txt
bash check.sh reglas       # tests trabajo/reglas.nft with 48 cases
```

Write your prediction before running each command. `check.sh` exits with 0 only if everything is right; with nothing else, it reviews both things. It’s for practicing, not for proving who wrote it.

**How a packet is written.** One per line; first, the router interface it arrives on:

```text
dentro tcp 192.168.30.20:51000 > 198.51.100.7:443 S
fuera udp 198.51.100.9:53 > 203.0.113.5:40500
fuera tcp [2001:db8:99::7]:443 > [2001:db8:30::20]:51000 S.
fuera icmpv6 2001:db8:77::1 > 2001:db8:30::20 packet-too-big sobre tcp [2001:db8:30::20]:51000 > [2001:db8:99::7]:443 .
```

`dentro` is “inside” and `fuera` is “outside.” In TCP, `S` is a `SYN`, `S.` a `SYN-ACK`, `.` an `ACK`, `P.` carries data, `F.` closes and `R` cuts off. What follows `sobre` (“about”) is the packet the notice talks about. A comment starts with `#`.

**Which rules it understands.** A small part of the `nft` language:

- `ip`, `ip6` and `inet` tables; filter chains `input`, `forward` and `output`, and translation chains `prerouting` and `postrouting`, these two only in a `table ip`;
- `iifname`, `oifname`, `ip` and `ip6` with `saddr` and `daddr`, `tcp` and `udp` with `sport` and `dport`, `icmp type`, `icmpv6 type`, `ct state`, `meta l4proto` and `meta nfproto`, with `!=` and sets `{ }`;
- `accept`, `drop`, `reject`, `masquerade` and `dnat to`.

If something isn’t on that list, it names the line and stops. Some common forms from the manual are left out: ranges such as `1-1023`, service names such as `ssh`, `ct state vmap` and `ip6 hoplimit`. It also stops if a rule asks for IPv4 and IPv6 at once, or for two protocols: no packet meets it.

**What it doesn’t do.** It doesn’t open connections, look at your computer’s network or use `nft`: a file it accepts isn’t necessarily one `nft` accepts. It doesn’t follow the order of TCP’s numbers or expire entries over time. It doesn’t know whether a program is listening on a port. It doesn’t test what the router itself creates: it reads an `output` chain, but if you close it, it doesn’t tell you that the router’s own neighbor messages don’t go out either. If a rule drops a reply, it doesn’t count it as a reply; Linux does. It shows a state for IPv6 too, even when no table looks at it. If two machines choose the same port for the same destination, it takes the first free one from 1024 up; Linux picks one at random.

**What the 48 cases don’t test.** They’re a sample. An extra rule can open a port that isn’t in it.

The program’s output is in Spanish: `por dentro` is “on the inside,” `por fuera` is “on the outside,” `estado` is “state,” `decide` is “decided by,” `regla` is “rule,” `política` is “policy,” `PASA` is “goes through,” `NO PASA` is “doesn’t go through,” `y sale por` is “and leaves on,” `sin cambios` is “unchanged,” `lo recibe el router` is “the router receives it,” `Falta que un programa escuche ahí` is “a program still has to be listening there,” `ida` is “way there,” `vuelta` is “way back,” `con respuesta` is “replied to” and `todavía sin respuesta` is “no reply yet.” `ninguna regla: no hay una cadena de … que mire este paquete` is “no rule: there is no … chain that looks at this packet” and `no cruza el router: origen y destino están del mismo lado` is “it doesn’t cross the router: source and destination are on the same side.”

`check.sh` says, for the round: `sin contestar`, “not answered”; `bien`, “right”; `revisalo; este paquete llega con estado …`, “look again; this packet arrives with state …”; `no se entiende …; va un número de regla o la palabra politica`, “… not understood; it takes a rule number or the word politica”; and `… de …`, “… out of ….”

For the rules, each case that fails starts with the row (`fila`) and ends with `pasa, y no tenía que pasar`, “goes through, and it shouldn’t,” or `no pasa, y tenía que pasar`, “doesn’t go through, and it should.” The packet comes on the next line. In between is what it tests:

| In Spanish | In English |
| --- | --- |
| `desde adentro` · `desde afuera` · `desde el cable de afuera` | from inside · from outside · from the outside cable |
| `un equipo de adentro abre …` | a machine inside opens … |
| `alguien de afuera abre el catálogo` · `el catálogo contesta` | someone outside opens the catalog · the catalog replies |
| `vuelve la respuesta de TCP` · `la consulta … y su respuesta` | TCP’s reply comes back · the … query and its reply |
| `SSH al router` · `a la otra dirección del router` · `al catálogo` | SSH to the router · to the router’s other address · to the catalog |
| `busca la dirección física del router` · `busca al nuestro` | looks for the router’s physical address · looks for ours |
| `le contesta al router` · `le contesta al nuestro` | replies to the router · replies to ours |
| `pide un anuncio` · `el router del proveedor manda un anuncio` | asks for an announcement · the provider’s router sends an announcement |
| `el aviso de tamaño de una conexión abierta` | the size notice about an open connection |
| `un aviso de tamaño sobre una conexión que nadie abrió` | a size notice about a connection nobody opened |
| `otro puerto del catálogo` · `otro puerto de un equipo` | another port on the catalog · another port on a machine |
| `directo a un equipo de adentro` · `de otro equipo de adentro` | straight to a machine inside · on another machine inside |
| `un paquete nuevo que sale del puerto 443` · `un UDP nuevo que sale del puerto 53` | a new packet from source port 443 · a new UDP packet from source port 53 |
| `una respuesta TCP que nadie pidió` | a TCP reply nobody asked for |
| `UDP de un equipo al que no se le preguntó` | UDP from a machine that wasn’t asked |

The last line, `… de … casos como pide la tabla`, is “… out of … cases as the table asks.” In your round’s answers, write `politica` when the policy decides.

## With network namespaces

**It has not been run on a virtual machine yet.** It was written from the manual pages, and no rules file has been loaded with `nft`. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar                       # can be repeated: it deletes its own and sets it up again
sudo bash laboratorio.sh cargar trabajo/reglas.nft   # checks the file and loads it into the simulated router
sudo bash laboratorio.sh ver                         # shows it
sudo bash laboratorio.sh borrar                      # deletes it
```

You need `iproute2`, `nftables`, `procps`, `curl`, `tcpdump` and `python3`, the package names in Debian. Installing them may need the internet once. The three machines are the namespaces `rd14-adentro`, `rd14-r1` and `rd14-afuera`, and nothing connects to the machine’s network. The rules are loaded only into `rd14-r1`. If you already use any of those names for something else, don’t run it: `armar` and `borrar` delete them. Read the script before giving it `sudo`.

## Maintenance

`bash probar.sh`, as a regular user, checks the class’s tables, that the captures come from `filtro.py`, thirty random rounds solved another way, and good and bad rules against the checker. For `laboratorio.sh` it only checks, with a fake `ip`, that the commands name those three namespaces, that it can be repeated and that it doesn’t flush the rules if the new ones have an error. In CI the real network can’t be set up: `unshare -Urn` answers `Operation not permitted`.
