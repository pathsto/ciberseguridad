---
original: c754609d31c2
---
# Solution: what gets in and what doesn’t

Compare it with yours after writing it. Whatever says “calculated” came from `filtro.py`. The commands in the optional part **were not run**, and no rule was loaded on any machine.

## 1. Translation in the source

| | Source | Destination |
| --- | --- | --- |
| Way there, inside | `10.0.0.10:3017` | `138.76.29.7:23` |
| Way there, outside | `138.76.28.4:1024` | `138.76.29.7:23` |
| Way back, outside | `138.76.29.7:23` | `138.76.28.4:1024` |
| Way back, inside | `138.76.29.7:23` | `10.0.0.10:3017` |

On the way there the source changes; on the way back, the destination. The machine used port 3017 and the router assigned it 1024. For a `ping`, the query identifier is used. What starts outside is taken as addressed **to the router**, unless the port is statically assigned to a machine inside.

**Point 3.** It’s a consequence. The RFC describes how the mapping is created when the first packet goes out; without that packet there is no mapping. The exception confirms it: to let something in, a fixed mapping is added; a prohibition isn’t lifted.

## 2. Two captures of the same morning

| Inside | Outside | What changed |
| --- | --- | --- |
| d1 | f1 | source address; the port stayed the same |
| d2 | f2 | destination address |
| d3 | f3 | source address and port: 51000 became 1024 |
| d4 | f4 | destination address and port |
| d5 | f5 | source address |
| d6 | f6 | destination address, because of the fixed rule |
| d7 | f7 | destination address |
| d8 | f8 | source address |
| d9 | f10 | source address |

The table that comes out of that:

| Protocol | Inside | Outside | Who it’s talking to | Started |
| --- | --- | --- | --- | --- |
| TCP | `192.168.30.20:51000` | `203.0.113.5:51000` | `198.51.100.7:443` | inside |
| TCP | `192.168.30.21:51000` | `203.0.113.5:1024` | `198.51.100.7:443` | inside |
| UDP | `192.168.30.21:40500` | `203.0.113.5:40500` | `198.51.100.9:53` | inside |
| TCP | `192.168.30.80:443` | `203.0.113.5:443` | `198.51.100.44:39000` | outside |

**No partner:** `f9` and `f11`. `f9` comes from the name server, but to port 40501, and the entry is for 40500: one number off and it’s no longer a reply. `f11` goes to 8080, and the fixed rule is only for 443. Both ended up addressed to the router.

**`f3`:** the tablet used the same port as the till, towards the same port on the same server, and 51000 outside was already taken for that conversation. The program takes the first free one from 1024 up; Linux picks one at random. With `fuera.txt` alone you can’t know which machine sent `f1`: it says `203.0.113.5`.

**The two extra entries** are `f9` and `f11`. The router writes them down because it received them, but the way there and the way back have the same address, its own: there is no translation. In the table they say “todavía sin respuesta” (“no reply yet”).

**No entry.** The first goes to `203.0.113.5:5432`: the router receives it and it doesn’t reach anyone inside. The second arrives on the outside cable with destination `192.168.30.20:5432` and **goes through**. There is nothing to translate, the router knows how to get there and no one told it not to. So: whether what is outside fails to get in depends on which address it’s written to, not on a decision. NAT hides whom to write to; it doesn’t stop someone who already knows and has a way of handing the packet to the router.

**What this doesn’t prove:** that your home router does the same. Many come with a filter as well as NAT. You find that out by looking at its rules.

## 3. Which rule decides

Calculated with `reglas/orden.nft`:

| # | State | Chain | Decided by | Goes through |
| --- | --- | --- | --- | --- |
| 1 | `new` | forward | 5 | yes |
| 2 | `established` | forward | 4 | yes |
| 3 | `new` | forward | 2 | yes |
| 4 | `new` | forward | 3 | no |
| 5 | `new` | forward | 6 | yes |
| 6 | `established` | forward | 4 | yes |
| 7 | `new` | forward | 6 | yes |
| 8 | `invalid` | input | policy | no |
| 9 | `new` | forward | 7 | yes |
| 10 | `new` | input | 2 | yes |

Number 8 is the most misleading. It looks like the reply in number 2, but it comes from `198.51.100.8`, not `.7`. It doesn’t correspond to any entry, so it isn’t translated and is still addressed to the router: `input` looks at it, not `forward`. Rule 1 in `forward` never sees it.

- **If 2 and 3 are swapped**, the tablet opens nothing new: the rule that drops matches first. In the list, only packet 3’s outcome changes.
- **Rule 6 opens more than the catalog**, and number 7 shows it: it gets into the till through 443. `ip daddr 192.168.30.80` is missing. If there is also IPv6 and this table is `inet`, rule 6 opens 443 on **every** machine.

**The round** changes every time. If you got something wrong, look at the state the checker shows. A common mistake is treating as written down a conversation another rule didn’t allow to start.

## 4. Allow only what is planned

**`solo-ipv4.nft`:** the policy drops the two IPv4 packets. The six IPv6 ones go through, and for all of them the program says the same thing: no chain looks at them. Among them are SSH to the router and a connection from outside to a machine inside. The neighbor ones go through too, but no one allowed them: everything goes through.

One solution. All 48 cases pass with the program; `nft` hasn’t seen it:

```text
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;            # row 6
        iifname "lo" accept                                              # the router with itself
        ct state established,related accept                              # rows 3 and 5
        icmpv6 type { nd-router-solicit, nd-router-advert, nd-neighbor-solicit, nd-neighbor-advert } accept   # row 4
        iifname "dentro" tcp dport 22 accept                             # row 3
    }
    chain forward {
        type filter hook forward priority filter; policy drop;          # row 6
        ct state established,related accept                              # replies for 1 and 2, and row 5
        ct state invalid drop                                            # row 6
        iifname "dentro" oifname "fuera" tcp dport 443 accept            # row 1
        iifname "dentro" oifname "fuera" udp dport 53 accept             # row 1
        iifname "fuera" ip daddr 192.168.30.80 tcp dport 443 accept      # row 2, IPv4
        iifname "fuera" ip6 daddr 2001:db8:30::80 tcp dport 443 accept   # row 2, IPv6
    }
}
```

Others are valid too: a `table ip` and a `table ip6`, policy `accept` with a `drop` at the end of each chain, or without the `invalid` line, which here the policy drops anyway.

- **`iifname "lo"`** doesn’t meet any row and wasn’t tested: it’s so that the router’s own programs can talk to each other. The program doesn’t have that traffic. It’s the exception worth leaving a comment on.
- **RFC 4890 asks for more** than the four types in row 4: §4.4.1 also has the group messages (`mld-…`), the error notices and `ping`. Before using rules like these on a real network, read the full list.
- **The IPv4 rule for the catalog** also lets through a packet that arrives already addressed to `192.168.30.80:443`. It’s the same service that is already open.
- **Accepting all `icmpv6`** in `forward`, without dropping what is `invalid` first, doesn’t meet row 5: it lets through notices about connections nobody opened. In `input` it passes the cases, but it’s broader than row 4. If you choose it there, it has to be a decision.
- **A rule without a port,** such as `ip daddr 192.168.30.80 accept`, opens the whole catalog machine to anyone who arrives on the outside cable. The page still works and nobody tells you.

**Without the neighbor rule**, the six cases for row 4 fail. On a real network you might not notice right away: machines remember for a while the physical address they already had.

**If you did the optional part,** what is expected is: the first replies and the second replies; the third cuts off after five seconds. Without the neighbor rule, after emptying, the second doesn’t reply either. In the captures, the packet that on `fuera` goes to `203.0.113.5` goes to `192.168.30.80` on `dentro`. If that isn’t what happened, what you saw is what counts: report it.

## 5. The radio station’s report

**Point by point.**

1. **It supports little.** The attempt goes to `203.0.113.60:8080`. There is no fixed rule for that port, so the packet is for the router and the `input` policy drops it. **It never got near the console.** It proves that it can’t be opened that way, over IPv4. It proves nothing about rule 3 in `forward` or about IPv6.
2. **False.** The table sees both, but only an IPv4 packet meets `ip daddr`. An IPv6 one doesn’t match any rule and the policy decides, which is `accept`.
3. **True, and it doesn’t prove what is needed.** The booth and the console are on the same network: their packets don’t cross the router and no rule looks at them.
4. **It doesn’t follow.** The outage came after loading the rules, and rule 3 in `input` drops the neighbor messages and the requests for announcements. The machines carry on with what they remembered and, when they have to ask again, the router doesn’t reply. It explains why it worked for a while, why it stopped for everyone and why IPv4 carries on. It’s a strong hypothesis and still has to be checked.
5. **The test doesn’t tell them apart.** Without rule 3, those messages reach the end of the chain and the **policy** drops them. The result is the same with the cause in place and with the cause half removed.

**The console:** over IPv4 to `203.0.113.60:8080`, `input`, policy `drop`: it doesn’t get in. Over IPv6, `forward`, policy `accept`: **the filter lets it through**. While IPv6 is down it may not arrive, because the router can’t find the console. But no one closed it: if the outage is fixed first, it’s open to anyone who has the address. That’s why the `forward` change goes first.

**The changes, in order.** First, what is open:

| Change | Test | What I expect |
| --- | --- | --- |
| 1. `forward` with policy `drop`, and a rule that allows those inside to start connections to the outside | From outside, over IPv6: `[2001:db8:40::10]:8000` and then `[2001:db8:40::30]:8080` | The first opens and the second doesn’t. If neither opens, I didn’t test the filter: there may be no path |
| 2. In `input`, change rule 3 for one that **accepts** the neighbor and announcement ones | From the booth, a page over IPv6 and, about ten seconds later, `ip -6 neigh`. All of it again a while later | The page opens and the router shows as `REACHABLE`. A while later it opens again |

For the first, adding `iifname "fuera" ip6 daddr 2001:db8:40::/64 drop` at the end also works. It closes the console with fewer changes, and leaves the policy open for the next thing someone forgets.

The test for change 1 may fail because of the problem in 2, since the router can’t find the machines either. That’s why it goes with the attempt that has to work next to it. If neither works, do 2 and test 1 again.

**What the report doesn’t mention.** Rule 2 in `forward` doesn’t say to whom: over IPv6 it lets traffic in to TCP 8000 on **any** machine, not only `aire`. Two are needed, one with `ip daddr 192.168.40.10` and another with `ip6 daddr 2001:db8:40::10`. Also, with the `accept` policy everything else on the network is open over IPv6, not only the console.

**What would change my mind.** That `sudo nft list ruleset` on the router showed other rules. Or that a capture on the router’s `dentro` interface showed the booth asking for it and **the router replying**, while IPv6 is still down: then the neighbor messages do arrive and you have to look elsewhere. Seeing the router’s physical address in `ip -6 neigh` isn’t enough. The filter cuts off what the router receives, not what it sends: the booth may have learned it from an announcement, and it stays as `STALE`, unconfirmed.

**What can’t be known.** Whether someone has already got into the console, whether it asks for a password, whether the provider also has a problem and whether there is another filter along the path.

Calculated: with either of the two `forward` fixes and the `input` one, `paquetes/radio.txt` gives that the two listeners, the booth’s way out with its reply and the three neighbor messages go through, and that none of the three attempts at 8080 does. The one from the booth to the console doesn’t cross the router.

> **Source:** the four groups and whom what starts outside is for, from §2.2 of [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html). The ICMPv6 list, from §4.4.1 of [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). The policy and the table families, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). That an announcement leaves the address as `STALE`, from [`ndisc.c`](https://github.com/torvalds/linux/blob/v6.12/net/ipv6/ndisc.c), in Linux 6.12. All of that is only linked. The rest is our own.
