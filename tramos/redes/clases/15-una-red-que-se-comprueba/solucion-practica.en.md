---
original: 3aa145ef6003
---
# Solution: from a meeting to a tested network

Compare it with yours after writing it. What says “calculated” came from `red.py`. The commands in the optional part **weren’t run**, and no rule was loaded on a machine.

## 1. What the guide says

| Idea | Where | Words from the text |
| --- | --- | --- |
| a | §4.1.2, first paragraph | “regardless of whether or not the traffic has an IPv4 or IPv6 address” |
| b | §4.1, first paragraph | “restricted whenever possible to the specific hosts and networks” |
| c | §4.1.1, last item in the first list | “destination address of the firewall itself should be blocked unless” |
| d | **the opposite**, §4.1.4, last paragraph | “ICMP within an organization’s network generally should not be blocked” |
| e | §4.1.3, first paragraph | “DNS lookups can occur on UDP port 53 or TCP port 53” |
| f | **not there** | the guide doesn’t know which machines you have or who uses them |

**d** has a nuance: the text is about firewalls that aren’t at the perimeter and adds “unless security needs outweigh network operational needs.” **f** is reasonable and it’s yours: it’s a need, and it goes in the “why” column.

**Step 2.** The ones about the perimeter are the recommendations on invalid external addresses and on private addresses, and the list that starts “Organizations should also block the following types of traffic at the perimeter.” So is the last paragraph, which starts “Firewalls at the network perimeter.” The one that gets misread is the one on private addresses: applied to `10.62.x.x`, it would cut off all the traffic between the three networks. The text is about them not crossing the border with the internet.

**Step 3.** It appears earlier, in the introduction to chapter 4. Inside §4.1 the idea is there, and the expression comes back in §4.1.3, for incoming TCP and UDP.

## 2. The table

One that passes the checker:

| # | From | To | What | Over | Allowed? | Why |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `trabajo` | `socios` | TCP 8443 | both | yes | note 1 |
| 2 | `trabajo` | `cartelera` | TCP 8080 | both | yes | note 2 |
| 3 | `invitados` | `cartelera` | TCP 8080 | both | yes | note 2 |
| 4 | `trabajo` | `nombres` | UDP and TCP 53 | both | yes | note 3 |
| 5 | `invitados` | `nombres` | UDP and TCP 53 | both | yes | note 3 |
| 6 | `tesoreria` | `copias` | TCP 9000 | both | yes | note 5 |
| 7 | `trabajo` | router | TCP 22 | both | yes | note 6 |
| 8 to 10 | each network | router | neighbors | IPv6 | yes | note 7 |
| 11 | `invitados` | `copias` | TCP 9000 | both | no | everybody’s data is there |
| 12 | `invitados` | `socios` | TCP 8443 | both | no | personal data |
| 13 | `secretaria` | `copias` | TCP 9000 | both | no | note 5 says “nobody else” |
| 14 | `cartelera` | `secretaria` | TCP 22 | both | no | note 8: nobody said what for |
| 15 | `invitados` | router | TCP 22 | both | no | note 6 says from work |

- **Note 4 produces no row.** `socios` and `copias` are on the same network: that request doesn’t cross the router. It doesn’t have to be allowed and it can’t be stopped there.
- **Note 8 produces row 14.** “Just in case” isn’t a need. If someone explains what for tomorrow, the row changes along with its reason.
- **The “no” rows don’t have to be these.** The checker asks for the one from note 8 and four different requests in all, to ports where something listens. Whether they are the ones that would do the most harm is for you to decide: are `copias`, `socios` and the router’s SSH there?
- **`ping`.** Both decisions are fine if they’re written down. Allowing it from `trabajo` to `servicios` helps with diagnosis, and §4.1.4 points that way. Not allowing it from `invitados` can be defended too: they are people passing through, and there security may weigh more.
- **The most common mistakes:** forgetting TCP on 53, putting the whole of `servicios` where one machine belonged, and giving the backups to all of `trabajo`.

That’s 15 rows and, calculated, 21 tests that have to work and 10 that have to fail.

## 3. The rules

Some that meet that table:

```text
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;            # everything else: §4.1.1 and §4.1.2
        ct state established,related accept                              # no row: replies to the router itself
        icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept   # rows 8 to 10: §4.1.4
        iifname "trabajo" tcp dport 22 accept                            # row 7: the exception in §4.1.1
    }
    chain forward {
        type filter hook forward priority filter; policy drop;                          # everything else: §4.1.2
        ct state established,related accept                                              # what follows from 1 to 6; §4.1 doesn’t explain it
        iifname "trabajo" ip daddr 10.62.20.10 tcp dport 8443 accept                     # row 1: §4.1
        iifname "trabajo" ip6 daddr 2001:db8:62:20::10 tcp dport 8443 accept             # row 1: §4.1
        iifname { "trabajo", "invitados" } ip daddr 10.62.20.20 tcp dport 8080 accept    # rows 2 and 3: §4.1
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:62:20::20 tcp dport 8080 accept
        iifname { "trabajo", "invitados" } ip daddr 10.62.20.53 udp dport 53 accept      # rows 4 and 5: §4.1 and §4.1.3
        iifname { "trabajo", "invitados" } ip daddr 10.62.20.53 tcp dport 53 accept
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:62:20::53 udp dport 53 accept
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:62:20::53 tcp dport 53 accept
        iifname "trabajo" ip saddr 10.62.10.21 ip daddr 10.62.20.40 tcp dport 9000 accept    # row 6: §4.1
        iifname "trabajo" ip6 saddr 2001:db8:62:10::21 ip6 daddr 2001:db8:62:20::40 tcp dport 9000 accept
    }
}
```

There are others that also work: a `table ip` and a `table ip6`, an `accept` policy with a `drop` at the end of each chain, `reject` instead of `drop`. The checker looks at what gets through and what doesn’t, not at how it’s written.

- **The “no” rows have no rule.** The policy meets them. A rule that drops something the policy already drops adds nothing.
- **Row 6 depends on an address.** `tesoreria` has to keep its own. Over IPv6, a machine can make up others for going out, and with one of those the rule doesn’t recognize it. §4.1.1 warns of something similar for the addresses you want to block: they change over time. The rule doesn’t prove who is sitting there either: `copias` decides that, by asking for a user name.
- **The neighbor rule carries no addresses.** A machine asks with its link-local address or with a global one, depending on the case. Limiting the rule to `fe80::/10` cuts off part of it. And accepting **everything** that comes from `fe80::/10` is worse: any machine on `invitados` has an address like that, and with it would reach the router’s SSH.
- **The interface goes in row 6 all the same.** Without it, a packet that comes in on `invitados` with `tesoreria`’s address written as the source also matches. The program shows it as “de invitados, con una dirección de trabajo” (from guests, with a work address).

**Step 5, calculated.** Without the destination in the IPv4 rule for `socios`, no row stops being met, and port 8443 on all the other machines appears beyond them, over IPv6 too and in `invitados` too. A rule that lost one condition came to hold for both families. Without `related`, rows 1 to 6 fail, over both families, and nothing appears beyond them. The request and its reply still get through: what is cut off is the ICMP notices that talk about them, such as the one saying a packet is too big. On a real network almost everything would seem to work.

## 4. Did the rule stop it?

| Case | With rules | Without rules | On the incoming one | On the outgoing one | `cartelera`, with rules |
| --- | --- | --- | --- | --- | --- |
| a | no reply | answers | the request | nothing | answers |
| b | no reply | **no reply** | the request | **the request** | answers |
| c | no reply | **no reply** | the request | nothing | **no reply** |
| d | **refused** | refused | the request and a refusal | the request and a refusal | answers |

- **a: the filter stopped it.** Without rules it works and with rules it doesn’t, and nothing else changed.
- **b: it didn’t stop it.** The request left towards `servicios`. What doesn’t come back is the reply: `copias` is missing its IPv4 default route. `cartelera` works, and that isn’t enough: it tests the path to **another** machine.
- **c: it can’t be known.** Without rules it doesn’t work either, and nothing appears on the outgoing side, just as in `a`. The router doesn’t forward IPv6. `cartelera` gives the clue: it doesn’t work either, and it should.
- **d: it didn’t stop it.** The refusal came from the server, because nobody is listening on 9000. These rules don’t use `reject`.

The cases where `cartelera` works and `copias` failing proves nothing about the rule are `b` and `d`. In `b` the way back is missing; in `d` nobody is listening.

**With the network repaired,** calculated: `b` and `d` are left **open**; `c` still gives no reply, and now without rules it answers: only then can you say the filter stops it. In `b`, rule 3 in `forward` includes `copias`. In `d`, rule 2 includes `invitados`.

**Step 5.** The rule first. While the route is missing, the request isn’t completed; if the route is added before, `copias` is left open until someone corrects the rule. And without a route the control test can’t be done, so after repairing you have to test again.

**If you did the optional part,** what’s expected is: without rules, all four answer; with yours, the two for `cartelera` answer and the two for `copias` cut off at five seconds. In the captures for the third one, the request appears on `invitados` and not on `servicios`. It may appear repeated: TCP tries again. If it wasn’t like that, what you saw is what counts: report it.

## 5. The planetarium’s report

1. **It holds up, for that port.** `cupula` answers `oficina`, so it’s on and listening. `tablet` reaches `entradas`, so it has a path to `servicios`. It’s good evidence and it isn’t complete: the same request without rules is missing, on a test network. It says nothing about other ports on `cupula`.
2. **It doesn’t hold up.** Point 3 gives the reason: from `oficina`, `cupula` doesn’t answer over IPv6 either. What fails is the way back, and it fails for everyone. The block hasn’t been proved.
3. **The diagnosis is good and the plan opens the dome.** The request leaving towards `servicios` with nothing coming back fits a missing route. But rule 6 doesn’t say which side the request comes in on: it accepts `tablet` too. Today the route hides it. **On Monday, the public’s network is going to reach the port that runs the projector over IPv6.**
4. **It doesn’t hold up.** It working from `oficina` proves the “yes” row. Rule 3 in `input` doesn’t name an interface: the router’s SSH is open to `invitados` and to `servicios` as well.
5. **Both parts are wrong.** §4.1.1 talks about private addresses at the **perimeter**. Here both networks are internal; if it applied, `oficina` couldn’t get through either. And rule 2 protects nothing the policy doesn’t: without it, that request matches no other rule and the policy drops it.

**Who decides.** Over IPv4, `forward`, rule 2: it doesn’t get through. Over IPv6, `forward`, rule 6: **it does**.

**The changes, in order:**

| Change | Test | What I expect |
| --- | --- | --- |
| 1. In `input`, `iifname "trabajo"` in the SSH rule | SSH to the router from `tablet` and from `oficina`, over both families | From `oficina` it works, and from `tablet` it no longer does. Test it **before** the change too: according to the rules, it works from both. That is the control |
| 2. In `forward`, `iifname "trabajo"` in rule 6 | With what there is today, over IPv6: watch the `servicios` interface while `tablet` tries | The request doesn’t leave. Test it **before** the change too: according to the rules, it leaves. That is the control |
| 3. Only then, the route on `cupula` | `cupula` over IPv6, from `oficina` and from `tablet` | From `oficina` it answers. From `tablet`, no |

Changes 1 and 2 can go in either order: according to the rules, SSH is open right now, and it makes sense to start there. What can’t change is that 2 goes **before** 3. Rule 2 can be removed or left, but not as the one that protects.

**The row the report is missing** is the one from `invitados` to the router’s SSH. There is no test that starts in `servicios` either.

**What would make me change my mind.** `sudo nft list ruleset` showing other rules. Or, with the request from `tablet` to `cupula` over IPv6, nothing being seen leaving towards `servicios`: then something stops it earlier.

**What can’t be known.** Whether someone has already got into the router over SSH, whether `cupula` asks for a password and whether it has a filter of its own.

Calculated with `informe/`: row 8 fails over IPv6 and row 9 over both, and the router’s SSH gets through from `servicios` beyond the table. With changes 1 and 2 the table is met, with rule 2 or without it.

> **Source:** the quotes in part 1, from §4.1 of [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), by Karen Scarfone and Paul Hoffman, NIST, in the public domain. The policy, `reject` and the table families, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html), which is only linked. The rest is our own.
