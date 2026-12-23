---
original: 0883bf2fba6c
---
# What passes through each place

## One request, four captures

A **sensor** is a program or a device that watches the traffic at one place on the network and writes down what it sees. It doesn’t see “the network”: it sees the packets that pass through there.

Fictional case. A hat shop has two computers, `mostrador` (`10.3.1.11`), at the counter, and `costura` (`10.3.1.12`), in the sewing room, plugged into the same switch. A router joins them to the internet and does NAT: on the way out, it replaces the inside address with its own, `203.0.113.50`.

`mostrador` opens a connection to a supplier, `198.51.100.7`, on port 443. It’s a single packet, seen at three places:

| Place | Source | Destination |
| --- | --- | --- |
| On `mostrador` | `10.3.1.11:40100` | `198.51.100.7:443` |
| On the router, **before** NAT | `10.3.1.11:40100` | `198.51.100.7:443` |
| On the router, **after** NAT | `203.0.113.50:40100` | `198.51.100.7:443` |

The fourth place appears if the router doesn’t send that packet directly but through a **tunnel**: it encrypts it whole and puts it inside another packet, which goes to the other end of the tunnel. WireGuard, a program that builds tunnels, does it this way, over UDP. On the outside cable this is what you see:

| Place | Source | Destination |
| --- | --- | --- |
| Outside, with the packet **inside the tunnel** | `203.0.113.50:51820` | `198.51.100.200:51820` |

Those are the two ends of the tunnel. The supplier and port 443 are still in there, encrypted. Whoever watches from that place knows that something went by, at what time and how big it was. They don’t know who talked to whom inside.

## When a place answers

A place answers a question if **both** things hold:

1. **All** the packets that are needed pass through there, whatever the answer turns out to be.
2. At that point, the piece of data the question asks for **can be read**.

The hat shop, without a tunnel, has three questions:

| Question | On `mostrador` | Before NAT | After NAT |
| --- | --- | --- | --- |
| Which computer talked to `198.51.100.7`? | No: what `costura` sends is missing | Yes | No: both go out as `203.0.113.50` |
| Did anyone on the internet try port 22 on the router? | Doesn’t pass through there | No: it’s addressed to the router and doesn’t reach the inside network | Yes |
| Did `costura` send a file to `mostrador`? | Yes | No | No |

Look at the first row. On `mostrador` you see its own connection to the supplier. The question looks answered: “it was `mostrador`”. But if `costura` talked to it too, you can’t tell from there. A place that sees part of the traffic doesn’t warn you that it sees part: **it gives an incomplete answer with the same face as a complete one**.

In the last row, the router is no use on either side. Between two hosts on the same subnet, traffic goes through the switch and doesn’t pass through the router.

## How to see what doesn’t pass through the router

Guide SP 800-94 from NIST, the United States standards agency, separates two ways of placing a sensor:

- **Inline**: the traffic goes through the sensor. It can stop it. If it can’t keep up, it can also delay or cut off what was supposed to get through.
- **Passive**: the sensor receives a **copy**. It doesn’t reliably stop anything, and it doesn’t get in the way either.

The copy can come from a **spanning port**, also called a mirror port: a switch port configured to repeat what goes through the others. There you would see what `costura` sends to `mostrador`. The guide warns about two problems: if the switch is configured wrongly, the spanning port may not show everything, and under heavy load it may not either. There’s also the **tap**, a device that connects to the cable and takes the copy from there.

This class works with passive sensors.

Before the check, cover the table with the three questions. Redo the first row and explain each “no” out loud.

> **Source:** the two modes, the spanning port with its problems and the tap, from §4.2.2, and what happens when it can’t keep up, from §4.3.3.4 of [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), by Karen Scarfone and Peter Mell, NIST, in the public domain in the United States. It’s from 2007. Changes: paraphrase. That WireGuard encrypts the entire IP packet and sends it over UDP, from “Simple Network Interface” in [WireGuard](https://www.wireguard.com/#simple-network-interface), which is only linked. The case, the tables and the two conditions are our own.
