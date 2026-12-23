---
original: cbb084f34826
---
# What fits and what doesn’t

## The MTU is measured with the IP headers inside

Each link has a maximum packet size, the **MTU** (Maximum Transmission Unit). It’s counted from the first byte of the IP header to the last data byte. The Ethernet header, which is 14 bytes long, isn’t counted. On a common Ethernet network the MTU is 1500.

At the clinic, the link between `r1` and `r2` allows 1400. How many data bytes fit in a `ping`? The worked case:

| Part | Bytes |
| --- | --- |
| IPv4 header, without options | 20 |
| `ping`’s ICMP header | 8 |
| Data: 1400 − 20 − 8 | 1372 |

With 1372 of data the packet is exactly 1400 long and gets through. With 1373 it’s 1401 long and doesn’t fit. The number you give `ping -s` is the **data**: whoever types `-s 1400` sends 1428 bytes.

The limit of a path is that of its **narrowest** link. That `recepcion` and `placas` have 1500 on their interfaces says nothing about the middle. And an ordinary `ping`, with 56 bytes of data, is 84 long: it gets through any of these links and proves nothing about large ones.

## What the router does with the one that doesn’t fit

In IPv4 it depends on a bit in the header, **DF** (Don’t Fragment):

| Packet that is too large | What the router does |
| --- | --- |
| IPv4 without DF | It splits it into **fragments**. The destination puts them back together. If one is lost, the whole packet is lost |
| IPv4 with DF | It discards it and sends a notice: type 3, code 4, with the MTU of the next link |
| IPv6 | It discards it and sends a notice: *Packet Too Big*, type 2, with that MTU |

In IPv6 there is no DF because there is nothing to choose: **the router never splits**. Only the machine that created the packet can. Its header is also 40 bytes long, twice the IPv4 one. Less data fits in the same link.

And if the packet doesn’t even fit in the first link? With DF, it doesn’t go out: `ping -M do -s 1473` from an interface of 1500 gives an error from your own system. There was no router and no notice over the network. Without DF, or in IPv6, the machine that creates it can split it itself.

## What the notice is for

The notice isn’t just a complaint: it brings a number. Whoever sent the packet can shrink the next ones to that MTU and try again. If further on there is another, even narrower link, another notice arrives with another number. That’s how the MTU of the path is found without knowing it beforehand. It’s called **Path MTU Discovery**, and it needs two things: that the router sends the notice and that the notice arrives.

Look at who it reaches: the one that sent the **large** packet. If `placas` sends an X-ray and `r2` discards it, the notice is for `placas`. `recepcion` only sees that the image never finishes arriving.

On Linux you can ask for that test with `ping -M do -s <data> <destination>`: `do` sets DF. Other systems use a different option: check their manual. After the first notice, Linux remembers that MTU for that destination. The second attempt may fail without going out, with an error of its own instead of the router’s notice.

## To complete

The UDP header is 8 bytes long and the TCP one is 20 if it carries no options.

| Narrowest link | What is sent | Headers | Data that fits |
| --- | --- | --- | --- |
| 1400 | `ping` over IPv4 | 20 + 8 | 1372 |
| 1400 | `ping` over IPv6 | 40 + 8 | … |
| 1460 | UDP over IPv4 | … | … |
| 1460 | TCP over IPv6, without options | … | … |

Complete the reason too: why does less data fit in the last row than in the third, if the link is the same?

> **Source:** the MTU, fragmentation and that the destination puts the pieces together, from §3.3.2 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie. What the notice carries and what the receiver does, from §§3 and 4 of [RFC 1191](https://www.rfc-editor.org/rfc/rfc1191.html). *Packet Too Big*, from §3.2 of [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443.html). That in IPv6 only the source splits, and the 40-byte header, from §§3 and 4.5 of [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html). The `ping -s` sums and the options of `-M`, from [ping(8)](https://man7.org/linux/man-pages/man8/ping.8.html). All of that is only linked. The case and the tables are our own.
