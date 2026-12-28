---
original: 1cb466af152a
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** fault A, its fix and prediction a do not count. Each objective is “achieved” with the rest.
-->

## 1. The faults

There are four, in the order in which the request meets them, and there is one extra permission.

| | Where | The fact | How far the request gets |
| --- | --- | --- | --- |
| **A** | `reparto`, the DHCP | Option 3, the router, says `0a 62 04 fe`: `10.98.4.254`. The router is `10.98.4.1`. `ip neigh` shows that nobody answers for `.254` | Not even the question about the name leaves `tienda` |
| **B** | `nombres`, its copy | It hands out `.40` and `::40`. `zona`, which has the authority, says `.44` and `::44` | It goes to `viejo`, which answers 503 |
| **C** | `r1`, the rule for TCP 443 over IPv4 | It allows `10.98.9.40`, not `10.98.9.44` | Over IPv4, it enters `r1` and ends there |
| **D** | `horno`, its certificate | It is valid for `horno.arcilla.test`. The request is for `hornadas.arcilla.test` | It opens the TCP connection and the `tablet` itself rejects it. The HTTP request is never sent |

**Option 6 is fine.** `0a 62 09 35` is `10.98.9.53`: `35` in hexadecimal is 53 (3 × 16 + 5). The certificate's authority and dates are fine too.

**The extra permission** is the last rule. It lets through everything `tienda` sends over IPv6 to `servicios`: any machine, protocol and port. For example, TCP 22 of `horno` at `2001:db8:c7:9::44`. There is also something missing that goes unnoticed: the table includes TCP 53 to `nombres`, and today's rule says only UDP.

**What each test from `banco` says.** `banco` is in `servicios`, so nothing it does goes through `r1`. That it works there says nothing about the rules. The 503 was written by `viejo`: for it to arrive, the name, the connection and the certificate all had to work. Pointing everything back to `viejo` would always lead to that answer.

**Objective 1 is “achieved”** with the four faults, their fact and how far the request gets, and an example of the extra permission. If you missed the TCP 53 point, it will show in part 2.

## 2. The rules

A chain that works:

```text
chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    iifname "tienda" ip daddr 10.98.9.53 udp dport 53 accept
    iifname "tienda" ip daddr 10.98.9.53 tcp dport 53 accept
    iifname "tienda" ip daddr 10.98.9.44 tcp dport 443 accept
    iifname "tienda" ip6 daddr 2001:db8:c7:9::44 tcp dport 443 accept
}
```

You can write it another way: with `meta l4proto { tcp, udp } th dport 53`, with the source address instead of the interface, or with `ct state invalid drop` after the first rule.

**Run these packets through yours.** They all start a connection, except the last two.

| | From | To | What | It has to |
| --- | --- | --- | --- | --- |
| 1 | `10.98.4.60` | `10.98.9.53` | UDP 53 | get through |
| 2 | `10.98.4.60` | `10.98.9.53` | TCP 53 | get through |
| 3 | `10.98.4.60` | `10.98.9.44` | TCP 443 | get through |
| 4 | `2001:db8:c7:4::60` | `2001:db8:c7:9::44` | TCP 443 | get through |
| 5 | `10.98.4.60` | `10.98.9.44` | TCP 22 | be stopped |
| 6 | `2001:db8:c7:4::60` | `2001:db8:c7:9::44` | TCP 22 | be stopped |
| 7 | `10.98.4.60` | `10.98.9.40` | TCP 443 | be stopped |
| 8 | `2001:db8:c7:4::60` | `2001:db8:c7:9::40` | TCP 443 | be stopped |
| 9 | `2001:db8:c7:4::60` | `2001:db8:c7:9::70` | TCP 443 | be stopped |
| 10 | `10.98.4.60` | `10.98.9.54` | UDP 53 | be stopped |
| 11 | `10.98.4.60` | `10.98.9.53` | TCP 443 | be stopped |
| 12 | `2001:db8:c7:4::60` | `2001:db8:c7:9::44` | UDP 443 | be stopped |
| 13 | `10.98.9.44` | `10.98.4.60` | TCP 443 | be stopped |
| 14 | `2001:db8:c7:9::40` | `2001:db8:c7:4::60` | TCP 22 | be stopped |
| 15 | `10.98.9.44` | `10.98.4.60` | the reply to 3 | get through |
| 16 | a machine on the network | `2001:db8:c7:4::60` | *Packet Too Big* about the connection in 4 | get through |

Number 16 gets through thanks to `related`. On this network, today, you will hardly ever see it. It is part of what is intended and it opens no port.

**Objective 2 is “achieved”** if all sixteen give what the table says.

## 3. The other fixes

| Fault | What changes | How it reaches the `tablet` |
| --- | --- | --- |
| A | On `reparto`, option 3 becomes `10.98.4.1` | Disconnect the `tablet` and connect it again, so that it asks again. Otherwise, at 13:40 |
| B | Nothing on `zona`: it is already right. On `nombres`, clear the copy, or restart it if it does not keep it on disk. Waiting until 11:14 is fine too | The next time it asks, if it did not keep the old one itself |
| D | The workshop's authority issues a certificate that includes `hornadas.arcilla.test`, and `horno` loads it | It has to be checked from a client: having the new file on disk is not enough |

**The suggestions:**

- **Restart `nombres`.** It may clear the old copy, and that helps with fault B. The `tablet` still cannot reach `nombres`: the message is about the name, the cause is the router it was given.
- **Accept everything from `tienda`.** It would let IPv4 through to `horno`. It does not fix the DHCP, the copy or the certificate, and it opens every port on every machine in `servicios`. “Until it works” has no date.
- **Skip the certificate check.** Today it changes nothing, because the `tablet` does not even get there. Later on it would cover up fault D: the connection would be encrypted without knowing with whom. That the network is your own does not say who is answering.

**Objective 3 is “achieved”** with the three fixes, how each one gets there and the three suggestions.

## 4. The predictions and the test

- **a. At 13:40.** Option 51 says `00 00 a8 c0`: 43200 seconds, 12 hours. If nobody touches it, the `tablet` asks to renew halfway through: 07:40 + 6 hours. `reparto` is on its own network, so it gets there even with the wrong router.
- **b. Until 11:14.** At 09:50 it had 5040 seconds left: 84 minutes. That agrees with the full TTL: it was stored at 09:14, before the change at 09:30, and 09:14 + 2 hours = 11:14.
- **c. It sees the 503, and `viejo` tells it.** It now reaches `nombres`, which gives it the old address. It tries `::40` over IPv6, and the rule that opens too much lets it through.
- **d. It sees a certificate rejection, and the `tablet` itself decides that.** The copy expired at 11:14 and `nombres` hands out `::44`. Over IPv6 the connection gets through thanks to the extra rule. `horno` presents a certificate for another name. It does not try IPv4, because the TCP connection was opened: that is why it does not find out that the rule is missing there.

  This is the most misleading moment. Anyone who fixes only the certificate will see the page open, and will be left with the IPv4 rule wrong and all of IPv6 open.
- **e. The tests,** all from `tienda` except the control:

| Test | What to expect |
| --- | --- |
| Ask `10.98.9.53` for a name over UDP | it answers |
| The same over TCP (`dig +tcp`) | it answers |
| Open `https://hornadas.arcilla.test/` over IPv4 (`curl -4`) | 200 from `horno` |
| The same over IPv6 (`curl -6`) | 200 from `horno` |
| TCP 22 of `2001:db8:c7:9::44` | silence |
| **Control:** the same TCP 22 from `banco` | it opens |

The control shows that a program is listening and that `horno` answers over IPv6. So the silence from `tienda` comes from `r1`. Seeing on both interfaces of `r1` that the SYN goes in and does not come out is fine too. IPv4 and IPv6 have to be tested separately: if one of them works, the browser does not show that the other one fails.

**Objective 4 is “achieved”** with the two times exact, c and d with who answers and why, and the tests: one for each permission, from `tienda`, with IPv4 and IPv6 separately, and one over IPv6 that fails, with its control.

## 5. What to do next

- **<!-- con-niveles The objectives of your version--><!-- sin-niveles -->All four objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete.<!-- con-niveles  That is all four in both versions; in the essential one, without the DHCP parts.--> Keep your work.
- **One of them “not yet”:** fix that part and compare it again. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** ask it for the specific packet and run it through the chain yourself.

> **Source:** the case, the rules, the packets and the calculations are our own; a standalone program ran the packets through today's chain and through the one on this page. It was not loaded on any router. T1, from §4.4.5 of [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html); that the client compares the name it asked for with the ones in the certificate, from §6 of [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html); the notices IPv6 needs, from §4.3.1 of [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). Linked only.
