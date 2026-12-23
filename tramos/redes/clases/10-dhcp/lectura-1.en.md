---
original: cf19c0c00ca9
---
# Asking for an address without having one

## The reception laptop

Fictional case. A veterinary clinic has a brand-new laptop at reception, `recepcion`. Someone plugs it into the network and within a few seconds it’s already printing on the clinic’s printer. But it can’t open the appointments system, which is in another network, or any outside site. The other computers work.

No one configured the laptop by hand. What it has, the network gave it. To find out what went wrong, you first need to see how it was given.

## The problem of getting started

An IP packet needs two addresses: who it comes from and who it goes to. `recepcion` doesn’t have the first one, because that’s exactly what it wants to ask for. Nor does it have the second, because it doesn’t know who hands addresses out.

**DHCP** (*Dynamic Host Configuration Protocol*) solves this with two special addresses:

- **Source `0.0.0.0`**: “I don’t have an address yet.”
- **Destination `255.255.255.255`**: “for everyone on this network.” The frame also goes to everyone, to the physical address `ff:ff:ff:ff:ff:ff`. It’s a **broadcast**.

The messages travel over UDP. The server listens on port 67 and the client, on port 68.

## Four messages

At the clinic, the DHCP server is `10.40.0.2`. This is the exchange. It was built by a program from the class, `dhcp.py`: it wasn’t captured on a network.

| | Message | Sent by | Source IP | Destination IP | What it says |
| --- | --- | --- | --- | --- | --- |
| 1 | DISCOVER | `recepcion` | `0.0.0.0` | `255.255.255.255` | Is there anyone who hands out addresses? |
| 2 | OFFER | the server | `10.40.0.2` | `10.40.0.114` | I offer you `10.40.0.114`, with these settings |
| 3 | REQUEST | `recepcion` | `0.0.0.0` | `255.255.255.255` | I request `10.40.0.114`, the one `10.40.0.2` offered |
| 4 | ACK | the server | `10.40.0.2` | `10.40.0.114` | Confirmed: it’s yours for eight hours |

There are three things to look at slowly.

**Why the REQUEST also goes to everyone.** `recepcion` already knows who the server is, but there may be more than one and it may receive several offers. With a single message for everyone, the chosen server learns that it was chosen and the others, that they can use that address for someone else. The REQUEST says in writing which one was chosen.

**Why the source is still `0.0.0.0`.** An OFFER is an offer, not a delivery. The server isn’t even obliged to hold the address while it waits. Only the ACK confirms it. And before using it, the client should ask with **ARP** whether someone already has it. ARP finds out which physical address goes with an IP on the same network: everyone is asked, and whoever has it answers.

**How the replies reach a machine that doesn’t have an address yet.** The server builds the frame with the physical address the client put in its request. It doesn’t need to ask for it with ARP, and no one could answer. Some clients can’t receive a packet addressed to an IP they don’t have yet. They say so in the request, and the server replies to everyone.

That leads to a warning for when you capture: if you look from **another** computer on the network, you’ll see the requests, which are for everyone. The replies may not show up, because the switch delivers them only to the machine that asked.

## How each reply is recognized

Several machines on a network may ask at the same time, and they all listen on port 68. That’s why each client puts a random number in its request, `xid`, and the server repeats it in the reply. If it doesn’t match, the client discards the reply.

## Two normal variations

- **A client that remembers its address** can skip the first two messages and start with a REQUEST: “can I keep this one?” If the server can’t accept it, you’d expect a **NAK**, the message that says no, and the client starts from scratch. A capture with two messages isn’t incomplete because of that.
- **A server on another network.** A router doesn’t pass a broadcast on to another network. To avoid putting a server on each one, a machine on that network, almost always the router, acts as a *relay agent*: it receives the request and forwards it to the server, at the server’s address.

> **Source:** the four messages, who they go to and why the REQUEST tells the others, from §§3.1 and 3.2 of [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html); the ports, the source `0.0.0.0` and delivery with the physical address, from its §4.1; the `xid`, from §4.4.1. The *relay agent* and the fact that a router doesn’t forward that broadcast, from §3.3.7 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie. All of that is only linked. The case, the table and the program are our own.
