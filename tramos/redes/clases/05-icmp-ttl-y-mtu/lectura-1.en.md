---
original: 453b027d2356
---
# Who sends the notice, to whom and what it says

## The front desk and the X-rays

Fictional case. A veterinary clinic has two networks joined by two routers. One has `recepcion`, the front desk computer. The other has `placas`, the server that stores the X-rays.

```text
recepcion ---------- r1 ------------ r2 ---------- placas
192.168.50.20        .50.1           10.5.0.2      192.168.60.30
                     10.5.0.1        .60.1
```

`recepcion` sends everything that isn’t for its own network to `r1`. `r1` has a row for `192.168.60.0/24`, towards `r2`, and no default route. `r2` has a row to get back to `192.168.50.0/24`. One idea about routing tables that you need: each machine chooses only the next hop, and the reply makes its own trip.

IP doesn’t promise that a packet will arrive. When a machine discards one, it can report it with another protocol: **ICMP** (Internet Control Message Protocol). `ping` is ICMP too: it sends an echo request and waits for an echo reply.

Three things are worth reading in each notice:

- **Who sends it:** the machine that couldn’t go on. Its address is the source of the notice.
- **To whom:** to the source of the discarded packet. Nobody else has to find out, not even the destination.
- **What it says:** a **type** and a **code**. It also carries the beginning of the discarded packet, so that whoever sent it knows which one it’s about.

## Four faults, four notices

`recepcion` sends four packets and none of them arrives:

| What it sends | Who notices, and how | What the notice says | Type and code |
| --- | --- | --- | --- |
| To `192.168.70.9` | `r1`: no row covers that destination | *Net unreachable*: there is no route | 3 and 0 |
| To `192.168.60.99` | `r2`: it’s connected to that network, asks for the address and nobody answers | *Host unreachable*: the machine is missing | 3 and 1 |
| To `placas`, with TTL 2 | `r2`: the TTL runs out there | *Time exceeded*: the TTL ran out | 11 and 0 |
| To `placas`, 1428 bytes that can’t be split | `r1`: the next link allows 1400 | *Fragmentation needed*: it doesn’t fit | 3 and 4 |

All four notices go to `recepcion`. The fourth fault is for the next reading. Let’s look at the other three.

## No route isn’t the same as absent

The first two get mixed up because both say *unreachable*. They happen at different moments:

- **No route.** `r1` looks for a row and finds none. It doesn’t know who to hand the packet to. The fix goes in **a table**, the one on the machine that sent the notice, if that network exists at all.
- **Absent.** `r2` did find the row: it’s its connected network. To deliver a frame, it asks on that network who has `192.168.60.99`. That question is called **ARP**. Nobody answers. The table is fine: you have to look **on the destination’s side**, at whether the machine is on, connected and using that address.

The notice says what that machine noticed, not the cause. A *host unreachable* can also come from a router in the middle, if the one that doesn’t answer is the next router.

And if the missing machine is in your own network? `recepcion` sends to `192.168.50.99`. No router takes part: it’s `recepcion` that asks and gets no answer. The error comes from **its own system**. `ping` writes it with the same words, *Destination Host Unreachable*, but the address shown as the sender is its own. The same happens if it’s the one missing the route: the error is immediate and nothing goes out. That’s why the first thing to read is **who** sent the notice.

## TTL: how many more routers

Every IPv4 packet carries a number, the **TTL** (Time to Live). Linux starts it at 64, unless it’s changed. Each router that forwards the packet takes one off. If it reaches zero, the router discards the packet and sends a notice. In IPv6 the field is called *Hop Limit* and works the same way.

The worked case, from `recepcion` to `placas`:

| Leaves with | `r1` | `r2` | Result |
| --- | --- | --- | --- |
| TTL 1 | 1 − 1 = 0 | — | `r1` sends the notice |
| TTL 2 | 2 − 1 = 1, passes it on | 1 − 1 = 0 | `r2` sends the notice |
| TTL 3 | 3 − 1 = 2, passes it on | 2 − 1 = 1, passes it on | Arrives: `placas` receives it and takes nothing off, because it doesn’t forward it |

What is it for? If two routers point at each other, a packet would go back and forth between them forever. The TTL stops it. So if a packet that left with 64 comes back with a *time exceeded*, it isn’t enough to think “the destination is far away”: it pays to look for a loop first.

> **Source:** the types, the codes, who the notice goes to and which copy it carries, from “Destination Unreachable Message” and “Time Exceeded Message,” in [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html). When a router says that the network is missing and when the host is, and that each one takes at least one off the TTL, from §§5.2.7.1 and 5.3.1 of [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html). The value 64, from `ip_default_ttl` in the [Linux kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). *Hop Limit*, from §3 of [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html). The text shown by `ping`, from its [code](https://github.com/iputils/iputils/blob/20250605/ping/ping.c). All of that is only linked. The case and the tables are our own.
