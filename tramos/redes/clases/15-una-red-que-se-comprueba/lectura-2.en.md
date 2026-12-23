---
original: 07afcaa34db5
---
# From each row, a rule

## Write next to each rule where it comes from

This is the workshop’s filter, in nftables. It’s read from top to bottom. `input` sees what is addressed to the router, and `forward`, what crosses it. Within a chain, the first rule that matches decides; if none matches, the policy does, here `drop`.

```text
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;
        ct state established,related accept                              # replies to what the router itself asks for
        icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept   # rows 5, 6 and 7
        iifname "trabajo" tcp dport 22 accept                            # row 4
    }
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept                                    # what follows from 1, 2 and 3
        iifname "trabajo" ip daddr 10.51.20.30 tcp dport 8080 accept           # row 1, IPv4
        iifname "trabajo" ip6 daddr 2001:db8:51:20::30 tcp dport 8080 accept   # row 1, IPv6
        # … and four more for rows 2 and 3: UDP and TCP, over IPv4 and over IPv6
    }
}
```

The full file is `ejemplo/reglas.nft`, in the lab. It hasn’t been loaded on any machine. `red.py`, the practice’s program, calculated that it meets the ten rows and lets through nothing else that the program knows how to test.

The match works in both directions:

- **A rule with no row isn’t needed**, or there is a missing row nobody dared to write.
- **A row with no rule doesn’t work.** The “no” rows are the exception: 8, 9 and 10 are met by the policy. There is no rule for them, and that’s fine.

The first rule in `input` doesn’t meet any row of the table. It’s there so the router can receive replies when it’s the one asking for something. An exception like that gets written down.

## What the guide really says

NIST’s SP 800-41 is a guide for writing firewall policies. It dates from 2009: use it for the criteria, not the products. This is what its §4.1 says, in our words:

| Where | What it says | What it’s for here |
| --- | --- | --- |
| §4.1, first paragraph | let through only the necessary protocols and, where possible, restrict them to the hosts and networks that need them | naming interface, destination and port in each rule |
| §4.1.1, on the firewall itself | block what arrives addressed to it, unless it offers a service that needs direct connections | `input` with a `drop` policy, and row 4 as the exception |
| §4.1.2 | block what hasn’t been expressly permitted, whether IPv4 or IPv6 | the two `drop` policies in a `table inet` |
| §4.1.4 | in IPv6 several ICMP messages have to be allowed, in certain circumstances; it refers to RFC 4890 | the neighbor rule |

And three things it does **not** say:

- **It doesn’t know who needs what.** The guide supports the general “no” and the way to restrict. The “yes” in each row comes from the workshop. Citing §4.1 next to row 1 doesn’t explain why the workshop checks the panel.
- **It doesn’t explain the `established,related` rule.** §4.1 is about what to allow. How a reply is recognized is in another part of the guide, §2.1.2.
- **It talks about the perimeter more often than it seems.** A good part of §4.1.1 is about the border between an organization and the internet. That a private address shouldn’t pass there doesn’t mean `10.51.10.20` can’t talk to `10.51.20.30`: both are inside.

§4.1.4 even pushes the other way on one point. It says that ICMP between networks of the same organization should generally **not** be blocked, unless security weighs more. The workshop’s table has no row for `ping`, so it doesn’t get through. That’s a decision, and it has a cost: diagnosing is going to be harder.

## Three rules that meet the row and open too much

All three let what has to work, work. Whoever tests only the “yes” rows notices nothing:

| Rule | What it opens beyond the row |
| --- | --- |
| `iifname "trabajo" tcp dport 8080 accept` | port 8080 on **every** machine in `servicios` and `invitados`, over IPv4 and over IPv6 |
| `iifname "trabajo" ip daddr 10.51.20.30 accept` | **every** port on `sierra`, its SSH too |
| `ip saddr 10.51.10.0/24 ip daddr 10.51.20.30 tcp dport 8080 accept` | the way to the panel, for requests that come in on **another** interface with a `trabajo` address written as the source |

In the third, the reply goes to `trabajo` and not to whoever sent the request: that isn’t enough to open the panel. But the filter let something cross that the row doesn’t allow.

That’s why the “yes” row isn’t enough: you also have to review what nobody allowed.

## To complete

The workshop changes its mind about row 4: only `banco` administers the router, not the whole `trabajo` network. Complete the rule:

```text
iifname "…" ip saddr 10.51.10.20 tcp dport … accept     # in the … chain
```

Why is the interface there, if the address already is? And what happens to `banco` over IPv6? Write it down before going on.

> **Source:** all of §4.1 and §2.1.2 of [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), by Karen Scarfone and Paul Hoffman, NIST, in the public domain. The syntax, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html), which is only linked. The case, the rules and the tables are our own.
