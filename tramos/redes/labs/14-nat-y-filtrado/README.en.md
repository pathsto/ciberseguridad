---
original: e4424c0840c2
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
bash check.sh reglas       # tests trabajo/reglas.nft with 34 cases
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

If something isn’t on that list, it names the line and stops.

**What it doesn’t do.** It doesn’t open connections, look at your computer’s network or use `nft`: a file it accepts isn’t necessarily one `nft` accepts. It doesn’t follow the order of TCP’s numbers or expire entries over time. It doesn’t know whether a program is listening on a port. It doesn’t test what the router itself creates. If two machines choose the same port, it takes the first free one from 1024 up; Linux picks one at random.

The program’s output is in Spanish: `por dentro` is “on the inside,” `por fuera` is “on the outside,” `estado` is “state,” `decide` is “decided by,” `regla` is “rule,” `política` is “policy,” `PASA` is “goes through,” `NO PASA` is “doesn’t go through,” `y sale por` is “and leaves on,” `sin cambios` is “unchanged,” `lo recibe el router` is “the router receives it,” `Falta que un programa escuche ahí` is “a program still has to be listening there,” `ida` is “way there,” `vuelta` is “way back,” `con respuesta` is “replied to” and `todavía sin respuesta` is “no reply yet.” In your round’s answers, write `politica` when the policy decides.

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
