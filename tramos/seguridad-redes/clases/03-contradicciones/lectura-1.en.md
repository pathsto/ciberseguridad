---
original: 087e5433322e
---
# No one checks who answers

## One address, two hosts

Fictional case. A wicker workshop has a server, `pedidos` (orders). On `caja` (till) there’s a program that saves a capture of what arrives. The host list, which someone wrote earlier, says this:

| Host | IP address | MAC address |
| --- | --- | --- |
| `pedidos` | `192.168.44.5` | `00:00:5e:00:53:05` |
| `caja` | `192.168.44.20` | `00:00:5e:00:53:20` |

The **MAC** is the network card’s address. On the local network, frames are delivered by MAC. To find out a neighbor’s, **ARP** is used: you ask everyone who has an IP, and someone answers. From here on, a MAC is named by its last two digits.

The capture on `caja` has four packets:

| No. | Time | What it says |
| --- | --- | --- |
| 1 | 09:10 | `caja` asks who has `.5` |
| 2 | 09:10 | Reply: `.5` is at `:05` |
| 3 | 09:40 | Announcement to everyone: `.5` is at `:5c` |
| 4 | 09:41 | `caja` sends something to `.5`, in a frame addressed to `:5c` |

Number 3 arrived without anyone asking. That’s normal: a host that has just taken an address announces it this way. And number 4 shows that `caja` accepted it.

## Three protocols that believe

ARP has no way to check who answers. Neither do the other two protocols a host uses to find its place on the network, the way they’re almost always used:

| | ARP | DHCP | IPv6 router advertisement |
| --- | --- | --- | --- |
| What a host finds out | Which MAC has an IP | Which address, which router and which name server (DNS) to use | Which router there is and which prefix to build its address with |
| Who should answer | The host that has that IP | The DHCP server | The router |
| Who can answer | Anyone on the local network | Anyone on the local network | Anyone on the local network |
| What changes if someone else answers | Who gets what is sent to that IP | Which way it goes out and who it asks for names | It adds a router and an address |

There are versions that do check, with keys. RFC 6104, from 2011, says they’re used very little.

The router’s rules don’t help either. These messages go from one host to another through the switch, without crossing the router.

## The solved case

When a message doesn’t match the list, there’s a **contradiction**. It’s an open question, not an attack. You work through it in four steps.

**1. Compare with the list.** It says `:05`. Packet 3 says `:5c`.

**2. Write what is proven**, with the packet number:

- A message arrived that ties `.5` to `:5c` (packet 3).
- `caja` sent to `:5c` something meant for `pedidos` (packet 4).

It isn’t proven which host `:5c` is, whether anyone read what they received, or why it happened.

**3. Write two explanations that still stand:**

- `pedidos` had its card replaced, and no one corrected the list.
- Another host is using the address of `pedidos`, by mistake or on purpose.

**4. Look for the fact that separates them.** On `pedidos`, at its own keyboard, the command `ip link` shows the MACs of its cards. If `:5c` shows up, it’s the first one. If it only has `:05`, it’s the second.

The fact can’t come from another ARP message. Whoever answers writes the MAC and the IP they want, so asking the network again means believing the same source again.

Before the check, cover the four steps and repeat them on paper.

> **Source:** that whoever receives an ARP message updates the pair they already had, with no check, from “Packet Reception” in [RFC 826](https://www.rfc-editor.org/rfc/rfc826.html); a system can be more careful. The announcement when taking an address, from §2.3 of [RFC 5227](https://www.rfc-editor.org/rfc/rfc5227.html). That anyone can set up a DHCP server with false data, from §7 of [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). That any host can announce itself as a router, from §11.1 of [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html). The low use of the versions with keys, from §§3.4 and 5.2 of [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html). All of them are linked, not copied. The case, the tables and the four steps are our own.
