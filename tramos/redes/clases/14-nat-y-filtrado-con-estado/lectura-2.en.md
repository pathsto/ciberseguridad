---
original: d3ba4d79f111
---
# The first rule that matches decides

## Looking at each packet on its own isn’t enough

The `caja` has to be able to open pages. The replies arrive from port 443 on servers you don’t know in advance, at a port on the `caja` that changes every time. Which rule lets them in?

If the filter looks at each packet separately, all it can say is “let in whatever comes from port 443.” But the source port is chosen by whoever sends. That rule also lets in a **new** connection from anyone who uses 443 as the source, to any port inside.

A **stateful** filter remembers. It uses the table from the previous block, which Linux keeps even when it doesn’t translate, and gives each packet a state:

| State | What it means |
| --- | --- |
| `new` | it starts a conversation, or belongs to one that hasn’t had a reply yet |
| `established` | it belongs to a conversation that has already had packets in both directions |
| `related` | it isn’t part of a known conversation, but is tied to one: for example, an ICMP notice that names it |
| `invalid` | it doesn’t correspond to any it knows: for example, a `SYN-ACK` nobody asked for |

With that, the rule changes: “let the replies in” instead of “let in what comes from port 443.”

## Reading a router’s rules

In Linux, rules are written with **nftables**. This is the bookshop’s filter, in a short version. It’s text for reading: it hasn’t been loaded on any machine. `dentro` (inside) and `fuera` (outside) are the names of the router’s two interfaces.

```text
table inet filtro {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept
        ct state invalid drop
        iifname "dentro" oifname "fuera" tcp dport 443 accept
        iifname "fuera" ip daddr 192.168.30.80 tcp dport 443 accept
    }
}
```

- **The chain** `forward` sees what **crosses** the router. What is addressed to the router itself goes through another one, `input`. A packet goes through one or the other.
- **The policy**, here `drop`, is what happens if no rule decided. If it isn’t written, it’s `accept`.
- **Each rule** has conditions and an order. `iifname` is the interface the packet comes in on, `oifname` the one it goes out on, `daddr` the destination address, `dport` the destination port and `ct state` the state. All of them have to be met.

They are read from top to bottom. **The first one that matches decides, and the ones after it aren’t looked at.** It’s the opposite of the routing table, where the most specific one won regardless of order.

That holds within one chain. If there is another chain at the same point, an `accept` in the first isn’t enough: the other one looks at the packet too. A `drop` is final.

## A worked case

Five packets, in this order, with the table empty at the start. It was calculated by `filtro.py`, the practice’s program:

| Packet | State | Decided by | Goes through |
| --- | --- | --- | --- |
| the `caja` opens `198.51.100.7:443` | `new` | rule 3 | yes |
| `198.51.100.7:443` replies to it | `established` | rule 1 | yes |
| from outside, `198.51.100.44` opens `203.0.113.5:443` | `new` | rule 4 | yes |
| the `catalogo` replies to it | `established` | rule 1 | yes |
| the `caja` opens `198.51.100.7:25` | `new` | policy | no |

Look at three things:

- The second one didn’t need a rule of its own. Rule 1 works for the replies in any conversation another rule allowed to start.
- Rule 4 says `192.168.30.80` and the packet said `203.0.113.5`. The fixed translation was done **before** reaching `forward`; the one for the source, on the way out, is done **after**. That’s why the filter always sees the inside addresses.
- If a conversation wasn’t allowed to start, it isn’t written down, and whatever arrives from it isn’t a reply.

## Default policy

With `drop`, the list says **what is allowed**. If you forget something, something doesn’t work and someone tells you. With `accept`, the list says what is forbidden. If you forget something, it stays open and no one tells you. That’s why the first is recommended: discard everything except what was allowed on purpose.

## To complete: the tablet

The bookshop leaves the `tableta` (`192.168.30.21`) on the counter for people to use. It must not go out to the internet. Someone adds this rule **at the end** of the chain:

```text
ip saddr 192.168.30.21 drop
```

The tablet still opens pages. Complete the last column:

| Where the rule is | Does the tablet open a new page? | Why |
| --- | --- | --- |
| at the end | yes | rule 3 matches earlier and has already decided |
| just before rule 3 | … | … |
| just before rule 3, with a download on the tablet already under way | the download … | … |

> **Source:** why connections have to be remembered, and discarding everything except what is allowed, from §8.5.6 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/security/systems.html), by Larry Peterson and Bruce Davie, and from §2.1.2 of NIST’s [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf). The states, from [iptables-extensions(8)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), another tool’s manual, which uses the same states; that a stray `SYN-ACK` is invalid, from [`nf_conntrack_proto_tcp.c`](https://github.com/torvalds/linux/blob/v6.12/net/netfilter/nf_conntrack_proto_tcp.c), in Linux 6.12. The chains, the policy, what happens when there is more than one chain and when translation happens, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). The case, the rules and the tables are our own.
