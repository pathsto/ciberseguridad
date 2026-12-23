---
original: 074114053d45
---
# Three zeros that don’t say the same thing

## The filter that was already there

Fictional case. A trout farm has a router that joins three networks: `oficina` (office), `estanques` (ponds) and `servicios` (services). In `estanques` there is a `sonda`, a probe that measures the oxygen in the water every five minutes, and an automatic feeder, `comedero`. In `servicios` are `registro`, which stores the measurements, and `alarmas` (alarms).

Nobody remembers who wrote the filter. It’s **nftables**, the one in Linux, and this is the part that examines what crosses the router, the `forward` chain. Each rule has a `counter`, which counts the packets that reached it and met its conditions. The numbers cover nine days:

| No. | What the rule says | Packets |
| --- | --- | --- |
| 1 | accept what continues an already allowed connection (`established`) and the messages about it (`related`) | 20,644 |
| 2 | from `estanques` to `servicios`, TCP 8080: accept | 2,592 |
| 3 | from `estanques`, `comedero` to `registro`, TCP 8080: **drop** | 0 |
| 4 | from `estanques`, `sonda` to `registro`, TCP 8080: accept | 0 |
| 5 | from `estanques`, `comedero` to `alarmas`, TCP 9000: accept | 0 |
| 6 and 7 | from `oficina` to `registro`, TCP 8080, over IPv4 and over IPv6: accept | 310 and 122 |

If none decides, the policy does, and here it is to drop.

Two things to recall. Rules are read from top to bottom and **the first one that matches decides**: the ones below aren’t examined. And since rule 1 takes everything that continues a connection, the others almost always see the first packet. That’s why 2,592 is close to the number of connections that were started, not to the amount of data that went through.

Rules 3, 4 and 5 are at zero. Can all three be deleted?

## Solved: 3, 4 and 5

A counter at zero says that **nothing got that far and matched since counting began**. It doesn’t say why. To find out, make up a connection that meets all the rule’s conditions and follow it from the top.

**Rule 3.** A connection from `comedero` to `registro`, TCP 8080. Not rule 1: it’s new. Rule 2 asks for it to come from `estanques`, go to `servicios` and use 8080: it matches, and it **accepts**. Rule 3 is never examined. Someone wanted to forbid something, wrote it down, and it gets through anyway. It’s **shadowed**: an earlier rule always decides first and orders the opposite.

**Rule 4.** From `sonda` to `registro`, TCP 8080. Rule 2 decides here too, and it also accepts. It’s **repeated**: an earlier one always decides first and orders the same. Today, removing it changes nothing.

**Rule 5.** From `comedero` to `alarmas`, TCP 9000. Not rule 2: it’s another port. Not 3 or 4 either. Rule 5 decides. Nothing shadows it: in those nine days the feeder didn’t jam, and that connection is the notice that it has jammed. If you delete it, you’ll find out the day it’s needed.

The same zero in all three, and three different answers: fix, remove and keep.

## From one example to “always”

One example connection shows who decides **that one**. To say that the rule **never** decides, compare the conditions one by one. The rule above has to ask for the same or less in all of them:

| Condition | Rule 2 | Rule 3 | Does 2 cover 3? |
| --- | --- | --- | --- |
| comes in through | `estanques` | `estanques` | yes, it’s the same |
| source | asks for nothing | `comedero` | yes |
| destination | anything in `servicios` | `registro` | yes |
| port | TCP 8080 | TCP 8080 | yes |

If rule 3 didn’t name the port, the last row would be “no”: rule 2 would decide 8080 and rule 3 the others. It would be only partly covered, and it couldn’t be removed without looking at what it does with the rest.

It can also happen that no single rule covers it, but two together do. That’s why it’s worth doing this with a program when the list is long.

## A big number isn’t enough either

Rule 2 has 2,592 packets. They are `sonda`’s: one measurement every five minutes, for nine days, gives exactly that. It’s used and it’s needed. But it also lets `comedero`, and any device that connects in `estanques`, reach port 8080 across all of `servicios`. It’s **too broad**: the counter shows what got through, not everything that could.

> **Source:** that rules are compared in order until the first match, and that a review is useful for finding the ones no longer needed and the repeated ones, from §§5.2.2 and 5.5 of [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), by NIST, public domain. What `counter` counts, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html), which is only linked. The case, the rules and the numbers are our own; who decides each connection was calculated by `revisar.py`, the program in the practice.
