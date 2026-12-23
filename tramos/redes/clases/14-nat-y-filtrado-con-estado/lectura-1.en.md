---
original: 994eec8e0536
---
# Two addresses for the same connection

## The bookshop and its only address

Fictional case. A neighborhood bookshop has three machines: the `caja` (till, `192.168.30.20`), a `tableta` (tablet, `192.168.30.21`) and the `catalogo` (catalog, `192.168.30.80`), a web server for looking up whether a book is in stock. Its provider gives it **a single** public address, `203.0.113.5`, and the router has it.

Addresses that start with `192.168.` are **private**: they can be repeated in any home or office, and so there is no path to them on the internet. If the `caja` writes to a server with its private address as the source, the reply has no way back.

The router solves this by changing addresses: **NAT** (*Network Address Translation*). Since three machines share one address, it needs something else to tell them apart: the **port**.

Two things you have already used, recalled in one line. A connection is identified by five pieces of data: protocol, source address and port, destination address and port. And TCP begins with a `SYN` packet, which is answered with a `SYN-ACK`; `tcpdump` writes them `[S]` and `[S.]`.

## One request, seen from both sides

The `caja` opens a connection to `198.51.100.7`, port 443. This is the same packet before and after the router:

| | Source | Destination |
| --- | --- | --- |
| Way there, inside | `192.168.30.20:51000` | `198.51.100.7:443` |
| Way there, outside | **`203.0.113.5:51000`** | `198.51.100.7:443` |
| Way back, outside | `198.51.100.7:443` | **`203.0.113.5:51000`** |
| Way back, inside | `198.51.100.7:443` | `192.168.30.20:51000` |

On the way there, the **source** changes. On the way back, the **destination** changes. The server never knows: as far as it’s concerned, `203.0.113.5` wrote to it.

How does the router know, on the way back, that it was for the `caja`? Because it wrote it down. With the first packet it creates an **entry** in a table:

| Inside | Outside | Who it’s talking to |
| --- | --- | --- |
| `192.168.30.20:51000` | `203.0.113.5:51000` | `198.51.100.7:443` |

The rest of the packets in that connection, in both directions, use that entry.

## When two choose the same port

The `tableta` also opens a connection to `198.51.100.7:443`, and its system happened to choose port 51000. If the router left it as is, both replies would arrive at `203.0.113.5:51000` and there would be no way to separate them. So it changes the port too:

| Inside | Outside | Who it’s talking to |
| --- | --- | --- |
| `192.168.30.20:51000` | `203.0.113.5:51000` | `198.51.100.7:443` |
| `192.168.30.21:51000` | `203.0.113.5:1024` | `198.51.100.7:443` |

Linux tries to keep the port and changes it if it has to, to another free one it picks at random. Other routers always change it. So the port seen outside **doesn’t say** which port the machine used, or which machine it was: that’s only in the table.

A `ping` has no ports. Its identification number plays the same role.

## What starts outside

Someone outside wants to open the `catalogo`. They write to `203.0.113.5:443`. It isn’t a reply to anything, so the table has no entry. For it to arrive, someone had to write a fixed rule beforehand: “whatever arrives at `203.0.113.5`, port 443, is for `192.168.30.80`.” In that case the destination changes first and, on the way back, the source.

And if there is no entry and no fixed rule? The packet says `203.0.113.5`, which is the address **of the router itself**. There is nothing to translate: it’s for the router. The router doesn’t pass it on to any of the three.

## That isn’t a filter

In class 6 you separated two questions: whether a machine can be named and whether it’s let in. NAT affects the first.

It looks like protection, and it half is. Look at what produces it: the router doesn’t know whom to give the packet to. No one decided that it shouldn’t go through. That’s why it fails as soon as something changes:

- **The packet already says whom.** A machine connected to the same outside cable, for example the provider’s, can send the router a packet with destination `192.168.30.20`. There is nothing to translate and the router knows how to get there. If no rule stops it, the router forwards it.
- **The entry is open to more than one.** Linux looks for all five pieces of data: only whoever was already in the conversation gets in. Other routers, with UDP, let anyone write to a port that is in use.
- **It doesn’t look at what goes out.** It translates any connection that starts inside.

NIST’s guide on firewalls puts it like this: NAT should be thought of as a form of routing, not as a type of firewall. The same guide recognizes what NAT does provide, that someone outside can’t start a conversation, and says a stateful filter achieves the same. What decides what goes through is a filter, and that’s the topic of the next block.

## Entries expire

The table doesn’t keep everything forever. In Linux, according to its documentation, a UDP entry with no reply is forgotten after 30 seconds, and the one for an open TCP connection after 5 days without use. Other routers use other times. If an entry expired, or the router restarted, whatever arrives from outside for that conversation no longer has anyone to go to, even if both programs are still waiting.

> **Source:** the way there and back, `ping`, and that what has no entry is taken as addressed to the router, from §2.2 of [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html). Private addresses, from §3 of [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html). The different ways of accepting what arrives at a port in use, from §5 of [RFC 4787](https://www.rfc-editor.org/rfc/rfc4787.html). That NAT isn’t a firewall, from §§2.4 and 3.2 of NIST’s [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf). How Linux chooses the port, from [`nf_nat_core.c`](https://github.com/torvalds/linux/blob/v6.12/net/netfilter/nf_nat_core.c), in Linux 6.12. The times, from the [kernel documentation](https://docs.kernel.org/networking/nf_conntrack-sysctl.html). NIST’s guide is in the public domain; the rest is only linked. The case and the tables are our own.
