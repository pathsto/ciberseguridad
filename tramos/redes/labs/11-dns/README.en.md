---
original: 59934f8b29ae
---
# From a name to its address · local practice

For class 11 of Data networks. These are two separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `nombres.py`, `redes/`, `preparar.sh` and `check.sh` | The required practice: zones in text and a simulated clock | On any computer with Python 3.9 or later, with no network and as your regular user |
| `laboratorio.sh` and `zonas/` | Three BIND servers and `dnsmasq`, in a network namespace | Only on your own Linux virtual machine, with `sudo` |

## With zones in text

```sh
python3 nombres.py preguntar redes/bicis.txt ns-test turnos.bicis.test A
python3 nombres.py resolver redes/bicis.txt turnos.bicis.test A
python3 nombres.py reloj redes/bicis.txt redes/bicis-dia.txt
bash preparar.sh     # builds a random round in trabajo/, without overwriting another
bash check.sh        # checks the round and trabajo/plan.txt; exits with 0 if everything is right
```

Write your prediction before running each command. `preguntar` talks to a single server; `resolver` does the walk from the root, with an empty cache, and `reloj` runs a script with several resolvers. To check only your plan, `python3 nombres.py plan trabajo/plan.txt`.

A network is a text file: `raíz` (root) and an address, `servidor` (server) with its name and address, `zona` (zone) with the SOA’s two numbers, and the records as `name TTL type value`. In a script, each line starts with the time and goes on with `RESOLVER pregunta NAME TYPE` (asks), `cambia SERVER NAME TTL TYPE VALUE` (changes), `borra SERVER NAME TYPE` (deletes), `calla SERVER` (goes silent) or `contesta SERVER` (answers again).

The program opens no connections and doesn’t query your computer’s DNS. Nor is it a complete server: it only has `A`, `AAAA` and `NS` records, doesn’t remember failures, never uses an expired answer and shows no delays or lost messages. It always asks for the whole name, and keeps the NS records given by the server above, without comparing them with the zone’s own. `check.sh` calculates the answers with the same rules. It’s for practising, not for proving who wrote them.

## With BIND and dnsmasq

**It hasn’t been run on a virtual machine yet.** It was written from the manual pages. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar                  # sets up; can be repeated: it deletes its own and starts again
sudo bash laboratorio.sh cambiar 203.0.113.80   # changes the address of turnos in the zone
sudo bash laboratorio.sh callar                 # pauses the bicis.test server
sudo bash laboratorio.sh contestar              # lets it go on
sudo bash laboratorio.sh borrar                 # deletes everything
```

It needs `iproute2`, `bind9`, `bind9-dnsutils` and `dnsmasq-base`, the package names on Debian. Installing them may need internet once. `bind9` also starts a server on the machine, which isn’t needed here: `sudo systemctl disable --now named` stops it.

Everything runs in the namespace `rd11`, with the four addresses on its `lo` interface and no connection to the machine’s network. The files go in `/var/cache/bind/rd11`, because on Debian AppArmor only lets `named` read certain folders. If you already use that namespace or that folder for something else, don’t run it: `armar` and `borrar` delete them. Read the script before giving it `sudo`.

`dnsmasq` doesn’t follow the delegation. It asks the `bicis.test` server directly and stores copies. You do the walk from the root, with `dig +norecurse`.

The `dnsmasq` changelog says, in version 2.61, that it doesn’t store answers from a server that doesn’t offer recursion. That’s why the `bicis.test` server offers it only to `10.11.0.53`, and `dnsmasq` asks from that address. `armar` checks that all four answer; if one doesn’t, it deletes everything and ends. Then it looks at whether the TTL of `ns.bicis.test` goes down in two seconds. If it doesn’t, it warns you and leaves the servers running, because the walk with `dig` doesn’t use the cache.

## Maintenance

`bash probar.sh`, as a regular user, checks the walks, the three faults and their repairs, the day’s script, several plans and random rounds solved another way. It also checks that `zonas/` says the same as `redes/bicis.txt`. For `laboratorio.sh` it only looks, with fake programs, at which commands it would give. The real network can’t be set up in CI.
