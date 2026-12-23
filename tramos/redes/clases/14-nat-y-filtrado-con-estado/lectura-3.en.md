---
original: 4ffe0ca15ab6
---
# What you closed on IPv4

## The same doors, from the other side

On IPv4, the bookshop had two things in its favor: the filter and, without anyone having decided it, private addresses. On IPv6 each machine has an address that is valid across the whole internet: the `caja` is `2001:db8:30::20`. There is no translation left not knowing whom to give the packet to. **Only the filter remains**, and it has to look at IPv6.

There are two ways of writing rules that seem to close everything and don’t:

- **An `ip` table.** In nftables, `table ip` sees only IPv4. An IPv6 packet doesn’t go through any of its chains, not even through its `drop` policy. You need a `table ip6`, or a single `table inet`, which sees both.
- **An `inet` table with a rule that talks about `ip`.** `ip daddr 192.168.30.0/24 drop` is in a table that sees both, but only an IPv4 packet meets that condition. An IPv6 one carries on to the policy. If that’s `accept`, it got in.

The second is harder to see, because the table “is for both.” The useful question isn’t which family the table is, but **which rule decides this packet**.

## What can’t be closed

With everything set to `drop`, IPv6 stops working even if you allowed port 443. IPv6 uses **ICMPv6** to work. From the long list in RFC 4890, two groups are worth understanding:

| Message | What for | Where it goes through on your router | If it’s dropped |
| --- | --- | --- | --- |
| The neighbor ones (*Neighbor Solicitation* and *Advertisement*) and the router announcement ones (*Router Solicitation* and *Advertisement*) | finding out a neighbor’s physical address, which on IPv4 was ARP’s job; finding the router | `input`: they are for the router, they don’t cross it | the machines stop finding the router, and the router stops finding them |
| *Packet Too Big* | telling the source that a packet doesn’t fit on a link; on IPv6, routers don’t split it | `forward`: it comes from a distant router and goes to the machine that sent the packet | the connection opens, small things get through and large ones disappear |

On IPv4 you don’t notice this, because ARP isn’t an IP packet and these chains don’t see it.

State helps with one and not with the other:

- **The size notice** talks about a conversation that is written down: it’s `related`. `ct state established,related accept` covers it, if it comes **before** any rule that drops ICMPv6. If someone wrote only `established`, it doesn’t cover it.
- **The neighbor ones** aren’t part of any conversation. Linux doesn’t track them and marks them `untracked`. No `established` rule lets them through: they need their own, in `input`.

```text
icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept
```

The neighbor failure is misleading. Machines remember for a while the physical address they already had, so after loading the rules IPv6 may keep working for some time. Whoever tests right away sees that it works, and when it stops they blame something else.

Neighbor messages aren’t signed, so letting them through doesn’t make them trustworthy. But they don’t cross routers: whoever sends them is on the same cable.

## Where to test from

A `forward` rule decides only about what crosses the router. Testing the `catalogo` from the `caja` doesn’t test it: both are on the same network and their packets don’t go through there. Testing from the router itself doesn’t work either, because what it creates goes out through another chain.

To check that something is closed you have to try it **from the other side**, on your own network, **over IPv4 and over IPv6**, and with an attempt that has to work next to the one that has to fail. If both fail, it may be that there is no path and the filter has nothing to do with it. And whatever you expect to see closed needs something there to reply: a port nobody is listening on doesn’t open either, filter or no filter.

## Decide without help

Fictional case. A club’s router has a `table inet` with two chains set to `drop`. In `forward`, the first rule accepts `established` and the second allows those inside to open TCP 443 outside. In `input` there is a rule for the neighbor messages. Over IPv6, text pages open. A site people upload photos to keeps loading and never finishes. Over IPv4 the photos upload. “We need to allow more ports,” someone says.

Before the check, write down what the data rules out, which message you suspect is missing, in which chain, and what change you would try. The reading doesn’t solve it.

## To take with you

- NAT changes addresses and ports with a table. What has no entry isn’t translated, and that isn’t the same as filtering it.
- In each chain, the first rule that matches decides. If none matches, the policy decides: `drop` is the better choice.
- `established,related` lets the replies and the notices come back without opening ports.
- What you closed on IPv4 has to be closed and tested on IPv6, without cutting off the neighbor messages or the size notice.

> **Source:** which packets each table family and each chain sees, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Which messages must not be dropped, from §4.3.1 (what crosses) and §4.4.1 (what goes to the router) of [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). The size notice, from §3.2 of [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443.html). That Linux doesn’t track neighbor messages, from [`nf_conntrack_proto_icmpv6.c`](https://github.com/torvalds/linux/blob/v6.12/net/netfilter/nf_conntrack_proto_icmpv6.c), in Linux 6.12; that an ICMP notice is `related`, from [iptables-extensions(8)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), another tool’s manual with the same states. That IPv4 and IPv6 have to be filtered alike, from §4.1.2 of NIST’s [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf). The cases and the table are our own.
