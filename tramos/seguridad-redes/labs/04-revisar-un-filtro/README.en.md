---
original: 17e81eede3aa
---
# Reviewing a filter · local practice

For class 4 of Network security and monitoring. These are two separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `revisar.py`, `veleria/`, `criadero/`, `hielo/`, `preparar.sh` and `check.sh` | The required practice: networks, tables and rules written as text | On any computer with Python 3.9 or later, with no network and as a regular user |
| `laboratorio.sh` and `conectar.py` | The sail loft’s router, with network namespaces | Only on your own Linux virtual machine, with `sudo` |

The three networks, their counters and their traffic are made up. `veleria/` (sail loft) is the case in the practice; `criadero/` (trout farm), the one in the readings and the planted error; `hielo/` (ice), the one in part 5.

## With text files

```sh
bash preparar.sh           # sets up trabajo/ with the sheet and a copy of the rules, without overwriting another
bash check.sh revision     # checks trabajo/revision.txt
bash check.sh reglas       # compares trabajo/reglas.nft with veleria/permisos.txt
python3 revisar.py probar veleria                                # the list of connections, with today’s rules
python3 revisar.py probar veleria trabajo/reglas.nft             # the same list, with yours
python3 revisar.py decide veleria veleria/actual.nft oficina 10.47.10.22 10.47.30.40 22    # which rule decides one
```

`decide` takes the case, the rules file, the interface it comes in through, the source, the destination and the TCP port. It always tests a new connection. Write your prediction before running each command. `check.sh` says what isn’t met, not how to fix it, and exits with 0 only if everything is right. It’s for practising, not for proving who wrote it.

**Which rules it understands.** A small part of the `nft` language:

- `flush ruleset`; `ip`, `ip6` and `inet` tables; `prerouting`, `input`, `forward` and `output` filter chains (the last one is read and not used);
- `iifname`, `oifname`, `ip` and `ip6` with `saddr` and `daddr`, `tcp`, `udp` and `th` with `sport` and `dport`, `icmp type`, `icmpv6 type`, `ct state`, `meta l4proto`, `meta nfproto` and `fib saddr . iif oif missing`, with `!=`, `{ }` sets and ranges;
- `accept`, `drop`, `reject`, `counter`, `log` and `comment`; `limit rate` only in a rule that logs and doesn’t decide.

If something isn’t on that list, it names the line and stops. Common forms from the manual are left out, such as `vmap`, named sets, `define` and `jump`.

**How it checks the rules.** It takes the addresses and ports your rules and the table name, and builds an example of each kind of connection they distinguish, from each interface, including with a source that doesn’t belong there. With that it looks at whether:

- each row of the table gets through, with its response and the ICMP messages about it, and the router receives IPv6 neighbor messages;
- no new connection gets through without a row that asks for it;
- each rule that accepts or drops decides something;
- each rule that names an interface, an address or a port has `motivo` (reason), `dueño` (owner) and `revisar` (review), separated with `;`, in no more than 128 bytes, and with a date between 19 March 2027 and 18 March 2028. `reason`, `owner` and `review` are valid too.

**What it doesn’t look at.** `ping`: it accepts your allowing it or not. The packets of an already open connection with an impossible source. Whether the reason is true. It doesn’t know whether `nft` accepts the file, and this program accepting it doesn’t mean `nft` will.

## With network namespaces

**It hasn’t been run on a virtual machine yet.** It was written from the manual pages. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar                       # can be repeated: it deletes its own and builds it again
sudo bash laboratorio.sh cargar trabajo/reglas.nft   # checks the file and loads it into the simulated router
sudo bash laboratorio.sh guardar                     # copies what is loaded to trabajo/antes.nft, without overwriting another
sudo bash laboratorio.sh volver                      # loads that copy again
sudo bash laboratorio.sh probar                      # tries the connections on the list, except those with an impossible source
sudo bash laboratorio.sh ver                         # shows the rules and the counters
sudo bash laboratorio.sh borrar                      # deletes it
```

You need `iproute2`, `nftables`, `procps` and `python3`, with Debian’s package names. The machines are the namespaces `sr04-oficina`, `sr04-taller`, `sr04-servidores` and `sr04-r1`, and nothing connects to the machine’s network. The rules are loaded only in `sr04-r1`. If you already use any of those names for something else, don’t run it: `armar` and `borrar` delete them, along with the programs running inside.

## Maintenance

`bash probar.sh`, as a regular user, checks the class’s numbers, valid sheets and rules written in several ways, invalid rules, and the commands `laboratorio.sh` would give, with a fake `ip`. If the machine has `nft`, it asks it to check the files with `-c`, without loading them and without `sudo`, inside an empty network of its own. Where the system doesn’t allow creating that network, it says which part wasn’t tested.
