---
original: 056fef7c3d18
---
# One table and one rule

## The till and the plotter

Fictional case. A neighborhood print shop has two networks. At the counter, `192.168.10.0/24`, is the till (`caja`). In the workshop, `192.168.20.0/24`, is the plotter, the printer for posters. Since yesterday the till can’t send it any jobs. Someone tried a `ping`, got no reply and said: “the plotter is off.”

Before believing that, you need to know which way that packet had to go. The till doesn’t decide that alone: each machine on the path decides it, in its turn, with its own **routing table**.

Two ideas for reading those tables:

- **The prefix.** In `192.168.20.0/24`, the `/24` says that the first 24 bits are fixed: the first three numbers. The addresses from `192.168.20.0` to `192.168.20.255` fall within it. The larger the number after the slash, the fewer addresses it covers: `192.168.20.128/25` is only the upper half, from `.128` to `.255`.
- **The delivery.** If the destination is in a network the machine is connected to, it sends the frame straight there. If not, it sends it to a neighboring router. In that case the frame is addressed to the router, but the packet inside still carries the IP address of the final destination.

## What each row says

This is the table of `r1`, one of the print shop’s routers. It’s an example put together for the class.

| Destination | Next hop | Interface |
| --- | --- | --- |
| `0.0.0.0/0` | `192.168.10.254` | counter |
| `192.168.10.0/24` | connected | counter |
| `10.0.0.0/30` | connected | link |
| `192.168.20.0/24` | `10.0.0.2` | link |
| `192.168.20.128/25` | `192.168.10.2` | counter |

- **Destination** is a prefix: which addresses the row applies to.
- **Next hop** is the neighboring router the packet has to be handed to. “Connected” means none is needed: the destination is in that same network.
- **Interface** is where it goes out.

The row for a connected network appears on its own when the interface is given an address and brought up. The others are added by someone, by hand or with a program.

The `0.0.0.0/0` row is the **default route**. It has zero fixed bits, so it covers every IPv4 address. On Linux it shows as `default`.

## The rule: the longest prefix

A destination can fall within several rows. There is a single rule: **of the rows that cover the destination, the one with the longest prefix is used** (longest match), the one with the most fixed bits. The order they’re written in doesn’t matter.

A solved case, with four destinations:

| Destination | Rows that cover it | Used | Why |
| --- | --- | --- | --- |
| `192.168.20.30` | `/0` and `192.168.20.0/24` | `192.168.20.0/24`, via `10.0.0.2` | 24 is more than 0. It isn’t in the `/25`: 30 is less than 128 |
| `192.168.20.200` | `/0`, `192.168.20.0/24` and `192.168.20.128/25` | `192.168.20.128/25`, via `192.168.10.2` | 25 is more than 24 |
| `192.168.10.7` | `/0` and `192.168.10.0/24` | `192.168.10.0/24`, direct | It’s in a connected network |
| `198.51.100.9` | `/0` | `0.0.0.0/0`, via `192.168.10.254` | It’s the only one that covers it |

Look at the first two. They are two addresses in the same workshop network and `r1` sends them different ways. A more specific row takes a piece away from the more general one.

The method has two steps, and it’s best to always do them in this order:

1. **Mark** all the rows that cover the destination, without choosing yet.
2. **Choose** the one with the largest number after the slash.

## What the rule doesn’t do

- **It doesn’t test whether the row works.** If the longest one leads to a router that is off, the packet goes there anyway. As long as the row stays in the table, the machine doesn’t move on to the next one.
- **It doesn’t make up a path.** If no row covers the destination, there is no route. If the packet was created by that same machine, Linux returns an error to the program: `Network is unreachable`. If it came from another one, it discards it.
- **It doesn’t break ties.** Two rows can have the same prefix. Then something else decides, such as the metric (`metric`), a preference number: the lowest wins. There are no ties in this class.

In the table of `r1` neither the word “workshop” nor the name of any machine appears. The router doesn’t know whether the plotter exists: it only knows which neighbor to hand the packets for that group of addresses to.

> **Source:** the longest-prefix rule and tables with a next hop, from §§3.3.4 and 3.3.5 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie, and from §5.1 of [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html). The error the program gets when there is no route and the metric, from [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html). All of that is only linked. The case, the tables and the explanations are our own.
