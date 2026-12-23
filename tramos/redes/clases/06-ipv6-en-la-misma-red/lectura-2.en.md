---
original: ca1951dcd465
---
# Two addresses on the same interface

## Having more than one isn’t a mistake

In IPv4 it’s common for an interface to have a single address. In IPv6 it’s normal to have several. These are the first two to tell apart:

| | Link-local | Global |
| --- | --- | --- |
| How it starts | `fe80:` | in this class, `2001:db8:` |
| Where it comes from | the machine builds it by itself, as soon as the interface comes up | it needs a prefix: a router advertises it or someone sets it by hand |
| How far it works | its own cable or Wi-Fi: a router doesn’t let it through | it can cross routers |
| What it’s used for | talking to neighbors and to the router | talking to machines on other networks, and on its own too |

Every interface with IPv6 has its link-local address, router or no router. That’s why seeing an `fe80:` address **doesn’t prove that the network has working IPv6**. It proves that this machine has it turned on.

## Why it carries the interface

It’s the print shop from class 4, now with IPv6 and a single router. It has two networks. At the counter (`mostrador`) is the till, `caja`; in the workshop (`taller`), the `plotter`. `r1` joins them:

```text
caja ------------ eth0 r1 eth1 ------------ plotter
     mostrador                   taller
```

Both of `r1`’s interfaces have addresses that start with `fe80::`, and there may be neighbors on both cables. If someone asks `r1` to talk to `fe80::7`, which of the two cables does it use? The address doesn’t say: the same `fe80::7` can exist on both, and they’d be different machines.

So the missing piece is added, with a `%`:

```text
fe80::7%eth0
```

What comes after the `%` is the **machine’s own interface to send through**. On Linux it’s the name; on Windows, a number. It’s only good inside that machine: on the computer next to it, the same cable may be called `enp3s0`. It doesn’t travel in the packet.

A global address carries no `%`. To choose where to send there’s the routing table, just as in IPv4: the most specific row that covers the destination is used.

## Neighbors instead of ARP

To deliver a frame on its own cable, a machine needs the neighbor’s physical address (MAC). In IPv4 it finds it with ARP: it asks everyone who has that IP address, and the one that has it answers. IPv6 doesn’t use ARP. It uses two **ICMPv6** messages; ICMPv6 is IPv6’s protocol for notices:

1. **Neighbor Solicitation:** “who has `fe80::7`? Send me your physical address.” It doesn’t go to every machine, but to a group, the *solicited-node multicast* address, derived from the last 24 bits of the address being looked for. For `fe80::7` it’s `ff02::1:ff00:7`. Almost always, only the machine that has it is in that group.
2. **Neighbor Advertisement:** “I do, and this is my physical address.”

What is learned goes into a neighbor table, which on Linux you see with `ip -6 neigh`. A `REACHABLE` entry was confirmed recently. A `FAILED` one is a neighbor that didn’t answer.

This has a consequence for any filter: **in IPv6, ICMPv6 isn’t an extra**. If all of it is cut, the machines on the same cable can’t find out a new neighbor’s physical address.

## Your turn

From `caja`, with a single interface, `eth0`. The reason in the first row is written; complete the others.

| Destination | Does it arrive? | Why |
| --- | --- | --- |
| `r1`’s link-local address at the counter, with `%eth0` | yes | it’s on the same cable, and the `%` says where to send |
| the plotter’s link-local address, with `%eth0` | … | … |
| the plotter’s global address | … | … |

> **Source:** that every interface has a link-local address, that a router doesn’t forward it and the group the question goes to, from §§2.1, 2.5.6 and 2.7.1 of [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html). The `%`, from §6 of [RFC 4007](https://www.rfc-editor.org/rfc/rfc4007.html) and §1 of [RFC 9844](https://www.rfc-editor.org/rfc/rfc9844.html). The messages between neighbors, from §3 of [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html). The states in the table, from [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html). All of that is only linked. The case and the tables are our own.
