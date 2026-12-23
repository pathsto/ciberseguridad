---
original: 9542ddc4c984
---
# Integrative review · local practice

For class 16 of Data networks. It runs on any computer with Python 3.9 or later, with no network, with nothing to install and as your regular user.

**The program calculates, it doesn’t observe.** It reads a network written in a text file and applies protocol rules. It doesn’t open connections, it doesn’t capture and it doesn’t look at your computer’s network.

```sh
bash preparar.sh           # copies the two networks to trabajo/, without overwriting any that are there
bash check.sh              # compares trabajo/aeroclub.txt with its permission table
bash check.sh refugio      # the same with the rehearsal’s network
```

| `diagnostico.py` command | What it shows |
| --- | --- |
| `pedir NETWORK HOST URL` | what a program that requests that page sees; with `-4` or `-6` at the end, it tries only that version |
| `nombre NETWORK HOST NAME` | what DNS answers to that host |
| `ping NETWORK HOST ADDRESS` | whether the reply comes back, and with what TTL |
| `conectar NETWORK HOST ADDRESS PORT` | whether a TCP connection opens |
| `capturar NETWORK HOST ADDRESS PORT POINT` | that same attempt, seen from one point |
| `intentos NETWORK POINT` | the shipyard capture |
| `mostrar NETWORK HOST` | the configuration of a single host |

A point is a host, such as `planes`, or one of the router’s interfaces, such as `r1:oficina`.

## What its output means

The program writes in Spanish:

| It says | It means |
| --- | --- |
| `conexión rechazada`, `rechazada` | connection refused |
| `sin respuesta` | no reply |
| `sin ruta: Network is unreachable` | no route |
| `aviso: Host unreachable` | a notice arrived: host unreachable |
| `abre` · `contesta, ttl 64` | it opens · it answers, with TTL 64 |
| `(no pasó nada por ahí)` | nothing went by there |
| `NXDOMAIN: ese nombre no existe` | that name doesn’t exist |
| `el servidor DNS no contestó` | the DNS server didn’t answer |
| `200 OK. Contestó …` | 200 OK. The one that answered was … |
| `certificado rechazado: no conozco la autoridad que lo firmó` | certificate rejected: I don’t know the authority that signed it |
| `certificado rechazado: no vale para el nombre que pedí` | certificate rejected: it isn’t valid for the name I asked for |
| `certificado rechazado: venció` | certificate rejected: it has expired |
| `No se cumple la fila 1, desde oficina.` | Row 1 isn’t met, from `oficina`. |
| `Pasa algo que ninguna fila permite: entra por visitas.` | Something no row allows gets through: it comes in on `visitas`. |
| `se cumplen todas las filas y no pasa nada de más` | every row is met and nothing extra gets through |
| `Cambió algo que no se toca` | something you must not touch has changed |

## How a network is written

Each host starts with `equipo` (host) or `router`, and what follows below belongs to it:

```text
equipo planes
    interfaz equipos 10.112.40.26/24                 # the network it connects to, its address and its prefix
    ruta default via 10.112.40.1                     # a route; “ruta 10.9.0.0/16 via …” also works
    dns 10.112.40.53                                 # who it asks for names
    confia Autoridad del aeroclub                    # which authority it trusts when it requests over HTTPS
    escucha *:9443 https                             # listens; * is IPv4 and IPv6; 0.0.0.0 and [::] are one each
    certificado a.test, b.test | Autoridad | 2027-03-31
    registro a.test A 10.112.40.26                   # a record; only on the host that answers DNS
```

The router also has `politica drop` or `politica accept`, and one `regla` (rule) per line. It’s a small part of the `nft` language: `iifname`, `oifname`, `ip` and `ip6` with `saddr` and `daddr`, `tcp`, `udp` and `th` with `sport` and `dport`, `ct state`, `meta l4proto` and `meta nfproto`, with `!=`, sets `{ }` and port ranges; at the end, `accept`, `drop`, `reject` or `reject with tcp reset`. If something isn’t on that list, the program names the line and stops. That it accepts a rule doesn’t mean `nft` accepts it.

## What it simplifies

- `pedir` tries IPv6 first and IPv4 afterwards. If both fail, **it reports only the last one**. Real programs vary in the order and in what they show.
- ARP and neighbor replies that do arrive aren’t shown. You see only the question nobody answers.
- It shows a single attempt. In `intentos`, a SYN with no reply is repeated after one second and after three, with the initial wait and the doubling in RFC 6298. A current Linux may repeat at other times.
- The rules are those for what **crosses** the router. No filter is applied to what is addressed to the router itself.
- There are no stored DNS copies, no losses and no maximum sizes. The sequence numbers in `capturar` are examples.
- With a bad certificate it names a single fault, in this order: authority, name, date.

## What the checker looks at

It makes the table’s requests, over IPv4 and over IPv6 where applicable, from each network’s host and from two more that it adds on the same network. Then it tries a sample of what no row allows. **“From” is the interface the request comes in on**, not the address the packet states.

It says which row isn’t met, or on which interface something extra comes in. It doesn’t say where the fault is. It accepts any repair that meets the table without changing the hosts, the networks, the router’s addresses, the ports and services or the authorities each one trusts. `ping` may get through or not: the table doesn’t mention it.

A good result means the network meets the table in what was tested. It doesn’t review whether each value is the tidiest one.

## Maintenance

`bash probar.sh`, as your regular user, checks the output the class quotes, the step-by-step repair, other repairs that are valid and a list of repairs that aren’t.
