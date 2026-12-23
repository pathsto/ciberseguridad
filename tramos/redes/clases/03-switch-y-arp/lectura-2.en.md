---
original: 80fe8b0978b4
---
# ARP: who it gets handed to now

## One address is missing

`edicion` wants to send a photo to the printer. It knows its IP address, `192.168.30.30`. To build the frame it needs something else: the destination Ethernet address.

It finds it out with **ARP** (Address Resolution Protocol). There are two messages, and they travel in different ways:

1. **The question goes to everyone.** `edicion` sends a broadcast: “who has `192.168.30.30`? Tell `192.168.30.20`.” It can’t send it just to the printer, because the printer’s Ethernet address is exactly what it doesn’t know.
2. **The reply goes to one.** The question reaches everyone, but only the machine that has that IP address replies. And since the question carried the Ethernet address of `edicion`, the reply goes straight to it.

`edicion` stores the pair in its **neighbor table**, also called the ARP table, and only then sends the packet. Next time it doesn’t ask.

The printer also stores the pair for `edicion`: it was the one being asked, so it will probably have to reply. `notebook` and `router` heard the same question. If they already had `edicion`, they update the entry; if not, they don’t add anything.

Look at what each one sees. Whoever captures on `notebook` sees the question and **doesn’t see the reply**: the switch already knew which port `edicion` was on.

## Who to ask about

ARP works within one local network. A broadcast doesn’t cross the router. So before asking, the machine decides who it’s going to hand the packet to:

- If the destination **is in its network**, it hands it over directly. It asks about the destination’s IP address.
- If the destination **is in another network**, it hands it to its router. It asks about the **router’s** IP address.

To know whether it’s in its network, it uses its **prefix**. `edicion` has `192.168.30.20/24`: the `/24` says that the first three numbers are the network. `192.168.30.30` starts the same way, so it’s inside. `198.51.100.7` isn’t.

A solved case. `edicion` has `192.168.30.1` as its **default gateway**, the router it uses by default. These are the frames that carry its packets:

| Final destination | Asks about | Destination Ethernet address | Destination IP address |
| --- | --- | --- | --- |
| `192.168.30.30`, the printer | `192.168.30.30` | `impresora` | `192.168.30.30` |
| `198.51.100.7`, a server in another network | `192.168.30.1` | **`router`** | **`198.51.100.7`** |

The second row is the heart of this class. The frame goes to the router and the packet goes to the server. That isn’t a contradiction: **the Ethernet address says who it gets handed to now, and the IP address, where it has to end up.** The router takes the packet out, throws that frame away and builds another one for the next stretch.

`edicion` never asks about `198.51.100.7`, and will never know its Ethernet address. It doesn’t need it.

## When no one replies

If no one has the IP address being looked for, there is no “doesn’t exist.” There is silence. The machine tries a few more times and gives up. On Linux, `ip neigh` shows the entry as `INCOMPLETE` while it waits and as `FAILED` once it has given up. The IP packet never went out: there was no one to address the frame to.

That silence may mean that the machine is off or that no one uses that IP address. There is a third, trickier possibility: that the question is about someone in **another** network, who couldn’t hear it.

## To complete: the wrong prefix

Fictional case. In the studio, someone configured `notebook` as `192.168.30.40/16`. With `/16`, only the first **two** numbers are the network. The router is `192.168.30.1`. In another room, behind that router, is the server `192.168.77.5`. The first row is done. Complete the second on paper, and write down **why**:

| Decides | Its prefix | Is `192.168.77.5` in its network? | Asks about | Who replies? |
| --- | --- | --- | --- | --- |
| `edicion` | /24 | No: 30 isn’t 77 | `192.168.30.1` | `router` |
| `notebook` | /16 | … | … | … |

> **Source:** the broadcast question, the reply to whoever asked, who stores what, and that a machine asks about the router when the destination is outside, from §3.3.6 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie, and from “Packet Generation” and “Packet Reception” in [RFC 826](https://www.rfc-editor.org/rfc/rfc826.html). The states of an entry, from [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html). All of that is only linked. Some routers can reply on behalf of machines in another network (*proxy ARP*): in this class none of them do. The cases and the tables are our own.
