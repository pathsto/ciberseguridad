---
original: 646852e7b02d
---
# Two explanations and the fact that separates them

## A second offer

Fictional case. In a workshop that repairs church organs, the DHCP server is `192.168.52.2`, with the MAC `:02`. The computer `afinado` (tuning) turns on and asks for an address. Its capture shows:

| No. | From | Message |
| --- | --- | --- |
| 1 | `afinado` | DISCOVER: does anyone hand out addresses? |
| 2 | `:02` | OFFER from server `192.168.52.2`: I offer you `192.168.52.31` |
| 3 | `:9e` | OFFER from server `192.168.0.1`: I offer you `192.168.0.14` |
| 4 | `afinado` | REQUEST, to everyone: I ask for `192.168.52.31` from server `192.168.52.2` |

Packet 3 contradicts the list: there’s a second offer, from a server no one wrote down. Two offers aren’t enough to say that. A single server can make offers to several hosts, and a network can have two expected servers. You compare the MAC, the server and the data it hands out.

**Complete a reason.** “With this capture I can’t be sure that the other computers asked the right one, because…”

## Where it can come from

RFC 6104 is about router advertisements that don’t belong, and it puts the causes into three groups. They also work for a DHCP offer:

- **Whoever administers the network made a mistake:** they configured a router wrongly or joined two networks that were meant to be separate.
- **Someone who uses the network made a mistake:** they plugged in a home router, or left the Internet sharing feature on in their laptop. That feature can send IPv6 advertisements and DHCP offers at the same time.
- **Someone did it on purpose.**

The authors say that accidental cases were very common and that there were hardly any reports of the others. That was in 2011, and it tells you where it’s worth looking first. It doesn’t tell you which of the three is yours.

## Which fact separates

A fact is useful if you’d expect it to be **different** depending on the explanation:

| Fact | What it separates |
| --- | --- |
| What the packet says: IP, MAC, server | Little. Whoever sends it writes it, and it can be copied |
| The **switch port** it came in on | A lot. The switch writes it down, not the sender, and it leads to a cable |
| What’s plugged in there and how it’s configured | Whether it was a home router, an old machine or something else |
| The change log | Whether someone had planned it |
| Whether the MAC on the list **keeps talking** after the change | Whether it was replaced or there are two at once |

The last row can be seen in the capture. If at 10:00 `.5` is at `:5c`, at 10:01 at `:05` and at 10:02 at `:5c` again, a card replacement is no longer enough: the old card is still on the network. A host that notices another one using its address can announce it again to defend it.

## How far you can write

Following the cable usually tells you **which** host it is. **Why** it’s there is another question, and sometimes it stays unanswered. That’s why it’s better to write “a host on port 8 is offering addresses,” and not “an attacker,” until you have something that shows it.

Meanwhile, you can act. If a host that isn’t on the list is handing out data that doesn’t belong, disconnecting that port stops it, whether it was a mistake or not. Before that, write down the port and the time, and save the capture: afterwards it won’t answer any more. And it doesn’t end there. Whoever already took that data can keep it for a while, so the other hosts have to be checked too.

> **Source:** the causes, the Internet sharing feature, which can also bring a DHCP server, and how common they are, from §§2 and 5.2 of [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html), by T. Chown and S. Venaas; that wrong data stays after it’s received, from §5.5. That the client chooses among the offers it receives and tells everyone, from §3.1 of [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). Defending an address, from §2.4 of [RFC 5227](https://www.rfc-editor.org/rfc/rfc5227.html). All of them are linked, not copied. The case, the table of facts and the advice are our own.
