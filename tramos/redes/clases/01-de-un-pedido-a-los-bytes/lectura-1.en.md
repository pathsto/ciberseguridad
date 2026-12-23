---
original: 5649b439fc2a
---
# Each layer adds its header

## A 50-byte request, a 116-byte frame

Fictional case. In Marta’s hardware store, the counter computer, `192.0.2.10`, asks `192.0.2.80`, the server, for the price list. The program writes this:

```text
GET /lista.txt HTTP/1.1
Host: ferreteria.test

```

That’s 50 bytes: one for each letter, space or sign, and two for each line ending. The empty line at the end counts too. But what goes out to the network is 116 bytes long. The other 66 were added by the system in three steps, one per **layer**, and each step gave its result to the next:

| Layer | What it adds in front | What for | Bytes in this case |
| --- | --- | --- | --- |
| Application | Nothing: it writes the request | To say what’s wanted | 50 |
| Transport, here TCP | Its header, with two ports | Which program it goes to | 32 |
| IP | Its header, with two IP addresses | Which machine it goes to | 20 |
| Ethernet | Its header, with two Ethernet addresses | Which machine on the local network gets it now | 14 |

50 + 32 + 20 + 14 = 116. A **header** is a group of bytes in an order fixed beforehand, which one layer writes for the same layer on the other machine. Wrapping the message like this, again and again, is called **encapsulating** (“encapsulation” in the book you’re going to read). The receiver takes it apart the other way round: each layer reads its header, removes it and hands the rest to the one above. The web server gets the 50 bytes of the request and none of the others’ headers.

Two names to keep apart: the **frame** is everything, from the Ethernet header on; the **packet** is what starts at the IP header.

## How to read a capture

A **capture** is a copy of the frames a machine saw, saved to a file. This frame wasn’t captured: it was built by [a program from this class](https://github.com/pathsto/ciberseguridad/tree/main/tramos/redes/labs/01-bytes-que-viajan), byte by byte and with its lengths and checksums computed. A **checksum** is a sum sent along with the bytes, so that whoever receives them can notice if they changed. It’s shown the way `tcpdump -xx`, a command that reads captures, shows it:

```text
0x0000:  0000 5e00 5350 0000 5e00 530a 0800 4500
0x0010:  0066 0065 4000 4006 b5d2 c000 020a c000
0x0020:  0250 c488 0050 0000 03e8 0000 1388 8018
0x0030:  01f6 f847 0000 0101 080a 0001 1171 0001
0x0040:  6379 4745 5420 2f6c 6973 7461 2e74 7874
0x0050:  2048 5454 502f 312e 310d 0a48 6f73 743a
0x0060:  2066 6572 7265 7465 7269 612e 7465 7374
0x0070:  0d0a 0d0a
```

Three rules are enough:

1. **Two digits are one byte.** They’re in hexadecimal, which has sixteen digits: `0` to `9`, and `a` (10) to `f` (15). The first digit counts sixteens: `45` is 4 × 16 + 5 = 69. Each group of four digits is **two** bytes, and each full row, 16.
2. **Positions are counted from 0.** The number on the left is the position of the first byte in the row, also in hexadecimal: `0x0010` is 16, `0x0020` is 32, `0x0030` is 48 and `0x0040` is 64.
3. **A number can take up two bytes.** The first one counts 256s: `0066` is 0 × 256 + 102 = 102, and `0134` would be 1 × 256 + 52 = 308.

Counting from 0 has an advantage: **where a part starts, plus its length, is where the next one starts**. If something starts at 0 and is 14 long, it runs from 0 to 13, and what follows starts at 14. There’s no need to add or subtract 1.

## A solved case: the Ethernet header

To separate a header you need two answers: **where it ends** and **what comes next**. “You can tell by looking” isn’t enough: each boundary is justified with a **fixed size** or with a **length field**. A **field** is a place in the header with an agreed meaning.

The Ethernet header has a fixed size, 14 bytes:

| Positions | Bytes | Field |
| --- | --- | --- |
| 0 to 5 | `00 00 5e 00 53 50` | Destination Ethernet address, the server’s |
| 6 to 11 | `00 00 5e 00 53 0a` | Source Ethernet address, the counter’s |
| 12 and 13 | `08 00` | Type: what’s inside |

- **Where it ends:** at 13, because it’s always 6 + 6 + 2. What follows starts at 14.
- **What comes next:** the type says so. `0800` is IPv4. With `86dd` it would be IPv6, and with `0806`, ARP, another local network protocol.

Notice that the destination comes first. And that the byte at position 14, `45`, doesn’t say “I’m IPv4”: the outer header said that. **Each header announces the next one.**

Two limits to this count. Ethernet also adds 4 control bytes at the end of the frame, but they usually don’t show up in captures. And if the type is `8100`, there are 4 more bytes before what follows: it’s a tag that separates networks inside the same switch. There are none in this class.

> **Source:** the idea of encapsulating and the value that says who gets what’s inside, from §§1.3.2 and 1.3.3 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/foundation/architecture.html), and the frame format, from its [§2.6.2](https://book.systemsapproach.org/direct/ethernet.html), by Larry Peterson and Bruce Davie; in English and only as a link. The type values, from IANA’s [IEEE 802 Numbers](https://www.iana.org/assignments/ieee-802-numbers/ieee-802-numbers.xhtml) registry. That the 4 control bytes aren’t usually seen, from the [Ethernet](https://wiki.wireshark.org/Ethernet) page of the Wireshark wiki, only as a link. The addresses are reserved for examples: the IP ones, in the [IANA registry](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml), and the Ethernet ones, in [RFC 9542](https://www.rfc-editor.org/rfc/rfc9542.html), §2.1.4. The case, the frame and the tables are our own.
