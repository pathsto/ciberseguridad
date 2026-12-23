---
original: 9cca03825694
---
# Two tables that expire separately

## They aren’t the same table

In the studio’s network there are two kinds of table, and they’re easy to mix up:

| | Switch table | Neighbor table |
| --- | --- | --- |
| Who has it | The switch, just one | Each machine, its own |
| What it joins | Ethernet address with **port** | IP address with **Ethernet address** |
| What it learns from | The source of any frame | ARP messages |
| If an entry is missing | It sends on every port | It asks with a broadcast |
| On Linux you see it with | `bridge fdb show` | `ip neigh` |

Neither of them tells the other when it changes.

## Why they expire

Both are copies of something that can change: a machine moves to another port, or gets a new network card. That’s why each entry has a time limit. The book for this class gives 120 seconds in its switch example and about 15 minutes for the neighbor table. Those are example numbers: each system has its own.

Linux is more careful than “it expires and gets deleted.” After a while with no confirmation, it marks the entry as `STALE`, doubtful. It keeps using it and, if there is something to send, it confirms it again. First it asks **only that machine**. If it doesn’t reply, only then does it send the broadcast.

Expiring separately explains an odd observation. `edicion` sends the printer a photo after a period of silence. It still has the printer in its neighbor table, so it doesn’t ask. But the switch has already forgotten it, and that frame goes out on **every** port. On `notebook`, someone else’s frame shows up, all by itself. Nobody misconfigured anything. When the printer replies, the switch learns it again.

## What’s missing and what’s out of date

A missing entry isn’t the same as a wrong one.

Fictional case. `notebook` connects through a small switch in its room, and that small switch goes to port 3 of the main one. Someone takes it to the other room, where another small switch goes to port 5. Both small switches stay on. Until `notebook` sends something, the main switch still believes it’s on 3:

- with the **old** entry, the frames for `notebook` go out only on 3 and get lost;
- **without** the entry, they would go out on every port, including 5, and would arrive.

It gets fixed when `notebook` sends any frame at all, or when the entry expires. That’s why “I restarted the switch and it worked” doesn’t prove that the switch was broken: restarting empties its table. And it can empty others: it cuts the links, and Linux, by default, deletes the neighbors of an interface that loses its link.

## What a capture doesn’t see

In a switched network, a machine sees its own traffic, the broadcasts and whatever the switch didn’t know where to send. If a conversation between two others doesn’t show up in your capture, that **says nothing** about whether it happened. To know whether something reached the printer, you have to look at the printer, or ask the switch.

## A trust worth knowing about

ARP doesn’t check who is replying, and a machine may update its table with a reply it never asked for: a false pair is detected by watching which Ethernet address each IP address uses, as the program `arpwatch` does, and prevented with switches that compare ARP messages with the list of which machine belongs on each port.

A notice from `arpwatch` says that a pair changed, not why. A new router gives the same notice. First, compare the address with that of the real machine.

## To decide on your own

Fictional case. In the studio, `edicion` can’t print. On `edicion`, `ip neigh` shows the printer’s IP address with an Ethernet address, in state `STALE`. The printer isn’t in the switch table.

Someone suggests: “We have to add the printer to the switch by hand. Without that entry, the frames don’t reach it.” Before the check, decide whether that’s true and what you would look at next.

## Takeaways

- The switch learns from the **source** and decides with the **destination**. If it doesn’t know it, it sends on every port except the one it came in on.
- ARP asks about the IP address of **whoever it gets handed to now**: the destination if it’s in the same network, the router if not.
- They are two tables, in different places, and they expire separately. An old entry can do more harm than a missing one.
- Not seeing a frame on your cable doesn’t prove it wasn’t sent.

> **Source:** the example time limits, and that the switch table can be incomplete without the network ceasing to work, from §§3.2.1 and 3.2.2 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), and the 15 minutes, from its [§3.3.6](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie. How Linux confirms an entry, from [arp(7)](https://man7.org/linux/man-pages/man7/arp.7.html) and [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html). That it deletes its neighbors when the link is lost, from `arp_evict_nocarrier` in [IP Sysctl](https://docs.kernel.org/networking/ip-sysctl.html). That a machine stores what it’s told before checking whether it was a reply, from “Packet Reception” in [RFC 826](https://www.rfc-editor.org/rfc/rfc826.html). The notices, from [arpwatch(8)](https://manpages.debian.org/trixie/arpwatch/arpwatch.8.en.html). That a switch can compare what ARP messages say with the port they come in on, from §4 of [RFC 6959](https://www.rfc-editor.org/rfc/rfc6959.html). All of that is only linked. The cases and the tables are our own.
