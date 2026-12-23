---
original: 98946a69f727
---
# A reference solution

The answers to parts 2, 3 and 5 were calculated with `nombres.py`. **The BIND and dnsmasq lab in part 4 was not run on a virtual machine:** what is said about them comes from the documentation. If your output says something else, yours counts: write it down and look for the cause.

## 1. The walk in the source

- **What the root returns:** an NS, which names the next server, and an A, with that server’s address. It’s the referral with its glue record.
- **How it starts:** the address of one or more root servers is known from outside the DNS. It comes in the local server’s configuration.
- **Who does the walk:** the local server. The computer makes a single query to it. The book gives two advantages: only the servers need to know where the root is, and the local server sees the answers for all its clients, so it can store them and reuse them.
- **How many servers:** four. The root gives the one for `edu`; that one, the one for `princeton.edu`; that one, the one for `cs.princeton.edu`, and the last gives the address.
- **What the reading adds:** the book says that on expiry it’s removed from the cache. RFC 8767, which is later, allows an expired answer to be used when the zone’s servers don’t answer.

## 2. Follow a delegation and break it

| Question | `ns-raiz` | `ns-test` | `ns-bicis` |
| --- | --- | --- | --- |
| `turnos.bicis.test` `A` | ask `ns.test.` | ask `ns.bicis.test.` | `203.0.113.20` |
| `turnos.bicis.test` `AAAA` | ask `ns.test.` | ask `ns.bicis.test.` | NODATA |
| `fichas.bicis.test` `A` | ask `ns.test.` | ask `ns.bicis.test.` | NXDOMAIN |
| `otro.test` `A` | ask `ns.test.` | NXDOMAIN | refuses |

The third row is the one people get wrong most often. `ns-test` doesn’t say that `fichas` doesn’t exist: it doesn’t know, because it delegated everything under `bicis.test.`. In the fourth, on the other hand, `otro.test` is in its zone and it can say no. `ns-bicis` refuses because no one delegated that name to it; a refusal doesn’t say whether it exists either.

The first three walks go through all three servers. The one for `otro.test` ends at the second.

**The three faults:**

| | What the person asking receives | Where the fault is | Repair |
| --- | --- | --- | --- |
| A | SERVFAIL | On `ns-test`: the glue record is missing | Add `ns.bicis.test. 86400 A 203.0.113.53` |
| B | SERVFAIL | On `ns-test`: the glue record has its own address, `198.51.100.53` | Put `203.0.113.53` |
| C | NXDOMAIN | On `ns-bicis`: the record says `turno`, without the s | Correct the name |

**The second repair for A:** change the NS so that it names a server **outside** `bicis.test.`, and make that name resolvable. For example, in the `test.` zone: `bicis.test. 86400 NS dns-bicis.test.` and `dns-bicis.test. 86400 A 203.0.113.53`. On a real network the same change has to be made to the NS in the `bicis.test.` zone, so that both sides say the same.

**Which can be told apart by looking only at the resolver:** C, because it gives NXDOMAIN. A and B both give SERVFAIL, and so would a server that’s switched off. You have to ask `ns-test` directly and look at the referral: in A it carries no address and in B it carries a wrong one.

**What this doesn’t demonstrate:** that on a real network the server answers. The program reads zones; it doesn’t look at routes or filters.

## 3. Until what time

| Time | Resolver | Answers | From the cache? | Valid until |
| --- | --- | --- | --- | --- |
| 10:00:00 | office | `203.0.113.20` | no | 10:05:00 |
| 10:02:00 | office | `203.0.113.20` | yes | 10:05:00 |
| 10:02:30 | home | `203.0.113.80` | no | 10:07:30 |
| 10:03:00 | home, `fichas` | NXDOMAIN | no | 10:05:00 |
| 10:04:30 | home, `fichas` | NXDOMAIN | yes | 10:05:00 |
| 10:04:40 | office, `fichas` | `203.0.113.90` | no | 10:09:40 |
| 10:06:00 | office | `203.0.113.80` | no | 10:11:00 |
| 10:06:10 | home, `fichas` | `203.0.113.90` | no | 10:11:10 |
| 10:07:20 | home | `203.0.113.80` | yes | 10:07:30 |
| 10:09:00 | office | `203.0.113.80` | yes | 10:11:00 |
| 10:09:10 | home | SERVFAIL | no | — |
| 10:09:30 | office, `AAAA` | SERVFAIL | no | — |
| 10:16:00 | home | `203.0.113.80` | no | 10:21:00 |
| 10:16:10 | office, `AAAA` | NODATA | no | 10:18:10 |

- **10:02:00 and 10:02:30:** the office uses a copy from before the change and home asked afterwards.
- **10:04:30 and 10:04:40:** home stored the “no” before the name was created; the office had never asked.
- **10:09:00 and 10:09:10:** the office’s copy is still valid; home’s expired at 10:07:30 and there’s no one to ask.
- **10:09:30:** NODATA is something the authoritative server says. No one had asked for it before, so there’s no copy, and the server is silent. The office has the `A` stored, and that says nothing about the `AAAA`.
- **Why it doesn’t matter that the program forgets failures:** the two queries that fail are repeated more than six minutes later, and a failure is remembered for five at most.

The round is different every time. If `check.sh` says `revisala` (check it again), the most common mistake is counting the expiry from the change and not from the query that stored the copy. The second is using the wrong number from the SOA: the smaller one applies.

## 4. The same servers, up close

**With a virtual machine, what to expect according to the documentation:**

- The first two servers answer with no error and an empty `ANSWER`. The NS comes in `AUTHORITY` and its address, in `ADDITIONAL`. The third brings the address in `ANSWER`.
- For `fichas`, `status` is `NXDOMAIN`. For `AAAA`, `status` is `NOERROR`, with no `ANSWER` and with the SOA in `AUTHORITY`: that’s NODATA. A referral is also `NOERROR` with no `ANSWER`, but it carries NS and not SOA.
- If `armar` said that `dnsmasq` stores copies, the old address is seen at `10.11.0.53` until 300 seconds after the **first** query in point 3, not after the change. `203.0.113.53` gives the new one as soon as it rereads the zone.
- With the server paused, `turnos` answers while the copy is valid. For `nuevo` there’s no copy: what you see, silence or an error, depends on `dnsmasq`. If it’s silence, that doesn’t mean `dnsmasq` is down: it’s waiting for a server that doesn’t answer, and `dig` gives up first.
- After deleting, `diff` shouldn’t show anything, because the addresses were inside `rd11`.

**Without a virtual machine:**

- The repeated ones are the NS for `bicis.test.` and the address of `ns.bicis.test.`. In `test.zone` they’re the delegation and its glue: they say whom to ask. In `bicis.zone` they’re the zone’s own data. If they don’t match, a resolver may end up on one side or the other depending on which it believed.
- The “no” lasts 120 seconds: the smaller of the SOA’s TTL, which comes from `$TTL 600`, and its last number.
- One script that satisfies it, among many:

  ```text
  10:00:00 oficina pregunta turnos.bicis.test A
  10:00:30 oficina pregunta turnos.bicis.test A
  10:01:00 cambia ns-bicis turnos.bicis.test 300 A 203.0.113.80
  10:02:00 oficina pregunta turnos.bicis.test A
  10:05:10 oficina pregunta turnos.bicis.test A
  10:06:00 calla ns-bicis
  10:07:00 oficina pregunta turnos.bicis.test A
  10:07:10 oficina pregunta nuevo.bicis.test A
  ```

  The new copy expires at 10:10:10. If the 10:07:00 query moves to 10:10:30 and goes at the end, to respect the order of the times, it gives SERVFAIL.
- Three things the program can’t show: how long each answer takes, a UDP message that gets lost and is repeated, and a resolver that stores for less or more time than the TTL says.

## 5. The move that went wrong

**Point by point.**

1. **It doesn’t follow.** Only those who ask from 13:30 on receive the TTL of 120. Whoever asked at 13:29:59 stored the old address for 21600 seconds.
2. **Supported only for the office.** It proves that that resolver had no valid copy. It says nothing about the others.
3. **The calls fit the calculation; the explanation doesn’t.** Nothing propagates: copies were expiring. And something could be done: lower the TTL six hours earlier or leave the old server on until 19:30.
4. **There’s no evidence that the record was wrong.** The “no” the member’s resolver stored at 18:10:30 lasted 120 seconds, until 18:12:30. At 18:12:00 it was still valid and at 18:13:00 it no longer was: the wait is enough to explain it. That it works after being remade doesn’t prove that remaking it fixed it. You’d have known by asking `ns-bicis` directly at 18:12:00.

**Until what time:** 13:30 + 6 hours = 19:30, for resolvers that respect the TTL. 19:00 fits within that.

**What those members’ resolver was answering:** an address, `203.0.113.20`. Their DNS was working. What failed was what came next: connecting to a machine that was switched off.

**What can’t be known from the note:** how many resolvers had the copy and since when, whether any call had another cause and whether any program was storing the address on its own.

**A plan that works:**

```text
12:00:00 cambia ns-bicis turnos.bicis.test 600 A 203.0.113.20
17:00:00 cambia ns-bicis turnos.bicis.test 600 A 203.0.113.80
18:00:00 cambia ns-bicis turnos.bicis.test 14400 A 203.0.113.80
```

| Change | What was there before | Expires at the latest |
| --- | --- | --- |
| 12:00:00 | the old one, TTL 14400 | 16:00:00 |
| 17:00:00 | the old one, TTL 600 | 17:10:00 |
| 18:00:00 | the new one, TTL 600 | doesn’t matter: it’s the new one |

Any plan that satisfies two calculations works. First: the long TTL stops being used at 14:00:00 or earlier, because 14:00 + 4 hours is 18:00. Second: the time of the address change, from 17:00:00 on, plus the short TTL doesn’t go past 18:00:00. Setting 14400 in the same change as the address is valid too. It’s less prudent: if the new server fails, going back takes up to four hours.

**Even with the perfect plan,** before switching off it’s worth checking whether requests are still reaching the old server.

## The two exercises from the readings

- **Saturday’s move, reading 2:** the copies with TTL 7200 expire at 14:00 at the latest. The last copy with the old address expires at 15:05, because from 14:00 on they all last 300 seconds. Switching off the old server at 15:00 is wrong: you have to wait at least until 15:05. If the TTL were lowered at 14:00, a copy stored just before would last until 16:00, an hour after the change.
- **The nursery, reading 3:** if the `riego` record were missing, you would get NXDOMAIN, or NODATA if the name existed with another type. `stock` may answer from the cache even if the servers are down. Asking one of the `vivero.test` servers directly tells them apart.

> **Source:** the walk and its advantages, from §9.3.1 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/applications/infrastructure.html), by Larry Peterson and Bruce Davie. Glue records and what each side of a delegation says, from §4.2 of [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html). How a referral, a NODATA and an NXDOMAIN are told apart, from §2 of [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html). Expired answers, from [RFC 8767](https://www.rfc-editor.org/rfc/rfc8767.html), and how long a failure is remembered, from §3.2 of [RFC 9520](https://www.rfc-editor.org/rfc/rfc9520.html). All of that is only linked. The rest is our own.
