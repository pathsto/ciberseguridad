---
original: c5842fda8691
---
# Each machine decides with its own prefix

## What a machine does before sending

An IP packet carries the address of the sender and the address of the receiver. **It carries no prefix.** Before sending it, the machine has to decide who to deliver it to:

1. It takes **its own** address, the destination’s address and **its own** prefix.
2. It compares the first bits of the two, as many as its prefix says.
3. If they’re equal, the destination is on its network: it delivers the packet **directly**.
4. If not, it delivers it to a **router**, a machine that joins different networks and passes the packet on to the right one. It’s the default gateway the machine has configured. A machine can know more than one router; for this class, one is enough.

The destination’s prefix doesn’t appear in any step. The machine doesn’t know it, and nobody tells it.

That’s why “are they on the same network?” is really two questions: what one answers and what the other answers.

## A worked case: the printer that disagrees

Fictional case. Tomás looks at the configuration of both machines. The computer has `192.168.10.20/24`. The printer, `192.168.10.200/25`.

| Who decides | Its prefix | Its network | The other | Inside? | Delivers |
| --- | --- | --- | --- | --- | --- |
| Computer | /24 | from `.0` to `.255` | `.200` | Yes | Directly to the printer |
| Printer | /25 | from `.128` to `.255` | `.20` | **No** | To its router |

Both did the calculation correctly. They disagree because they started from different prefixes.

What does it look like from outside? The computer sends the request directly. In this case, the printer’s log shows that it received it. The difference shows up in the reply:

- **If the printer has no router configured**, it has nobody to give the reply to, and the reply doesn’t leave. The computer waits. It looks as if the way there failed, and it was the way back.
- **If it has a router, and the router can deliver it**, the reply arrives by a detour. Everything works, and the configuration mistake stays hidden.

The calculation says who each one delivers to, not that the other one accepts what it receives. Some systems discard a request if they have no way to answer it: there’s no reply then either, but it breaks earlier. To know which of the two it is, you have to look at the receiving machine.

Two rules for diagnosis follow. One: look at the prefix **on both machines**, not on one. The other: the fact that they communicate doesn’t prove that the prefixes match.

## Which of the two is wrong?

The calculation doesn’t say. The **plan** does: which network it was decided should be there. If the plan says `192.168.10.0/24`, the printer has to be corrected. If it says there are two /25 networks, the printer is right and the computer has the wrong prefix.

Normally, all the machines on a network have the same prefix. But that’s an agreement made by whoever sets it up, not something the machines check.

The cable doesn’t decide either. Two machines plugged into the same switch can be on different networks, and then they send each other packets through a router, even if they’re side by side.

## Different prefixes, sometimes in agreement

A longer prefix makes a finer cut: its network is smaller. That’s enough for two machines to disagree about some addresses, not about all of them. `10.4.1.5/24` sees a network of 256 addresses. `10.4.1.9/28` sees one of 16, from `10.4.1.0` to `10.4.1.15`. Each one is inside the network the other sees: between themselves, they deliver directly. With `10.4.1.100/24`, on the other hand, the second one disagrees.

## To complete: the camera in the storeroom

Fictional case. In a storeroom, the reception computer has `10.20.9.30/23` and a camera has `10.20.8.7/24`. The first row is done. Complete the second one on paper, and write **why**:

| Who decides | Its prefix | Its network | The other | Inside? | Delivers |
| --- | --- | --- | --- | --- | --- |
| Reception | /23 | from `10.20.8.0` to `10.20.9.255` | `10.20.8.7` | Yes | Directly |
| Camera | /24 | … | `10.20.9.30` | … | … |

Hint: with /23, 7 bits of the third number count and one is left for the machine. Networks start every 2.

> **Source:** the rule a machine follows to decide whether to deliver directly or to a router, from §3.3.1.1, “Local/Remote Decision”, of [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html#page-47), and from §3.3.5 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), which also says that the machines on a network are configured with the same mask. That a system can discard what it receives if it has no route to the sender, from `rp_filter`, in [IP Sysctl](https://docs.kernel.org/networking/ip-sysctl.html), in the Linux kernel documentation: it depends on how it’s configured. All three are link only. The cases, the tables and what you see when the prefixes don’t match are our own deductions from that rule, not a test on a network.
