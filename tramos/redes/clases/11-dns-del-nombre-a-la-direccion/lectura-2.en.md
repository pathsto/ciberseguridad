---
original: 9e8f53e7d906
---
# How long an answer lasts

## The copy carries an expiry date

If every visit walked the whole tree, the root would receive every query in the world. That’s why the resolver stores what it learns in a **cache**. The **TTL** (time to live) of each record says for how many seconds it may be stored. Whoever manages the zone chooses it. It isn’t the TTL of an IP packet, which counts hops: they share the name and nothing else.

With a TTL of 300, a resolver that asked at 10:00:00 uses its copy until 10:05:00. During that time it asks no one. To someone who asks for the name at 10:02:00 it answers with the address and **TTL 180**, which is what it has left. That way, whoever stores a copy of the copy doesn’t stretch it. At exactly 10:05:00, the copy has already expired.

## No one announces that there was a change

At 10:01:00 the co-op changes the address of `turnos.bicis.test`. What does the authoritative server do about everyone who already has it stored? Nothing. It doesn’t know who they are and doesn’t tell them. Each resolver will ask again when **its own** copy expires:

| Resolver | Asked at | TTL | Uses the old one until |
| --- | --- | --- | --- |
| office | 10:00:00 | 300 | 10:05:00 |
| home | 10:00:50 | 300 | 10:05:50 |
| library | 10:01:30 | 300 | never had it |

At 10:03:00, the office and the library get different addresses for the same name, and both are working properly. People often say the change “is propagating”. The word is misleading: nothing travels to the resolvers. They are copies that expire, each at its own time.

That gives the calculation that matters before a change. You don’t know when each one asked, so take the worst case, the one that asked just before:

> **Last time anyone may use the old address = time of the change + the TTL the old record had**

In the example, 10:01:00 + 300 s = 10:06:00.

## Lowering the TTL has to come first

The TTL travels with the copy. If the record had 3600 and you lower it to 60, those who already stored it still have their 3600. The new TTL only helps those who ask afterwards.

So there are two waits, in this order:

1. You lower the TTL, **without touching the address**. You wait for the copies with the long TTL to expire.
2. You change the address. Now all the copies left are short ones.

Once the change works, you raise the TTL again. Leaving it low forever has a cost too: more queries, and less margin if your name server goes down.

## Complete it: Saturday’s move

Fictional case. A library moves `catalogo.biblio.test` on Saturday. The TTL is 7200, two hours.

| Time | What is done | Last copy with the old address |
| --- | --- | --- |
| 12:00 | The TTL is lowered to 300, with the same address | Those stored earlier expire at … at the latest |
| 15:00 | The address is changed | The last one expires at …, because … |
| 15:00 | The old server is switched off | Is that right? … |

What would happen if the first step were done at 14:00 instead of 12:00? Do the calculation with both TTLs, not with one. The answer is at the end of the practice solution.

## What the TTL doesn’t guarantee

The calculation holds for resolvers that respect the TTL. It isn’t a promise about the whole world:

- The TTL is a **maximum**. A resolver may drop the copy earlier, for example if it restarts.
- If the zone’s servers don’t answer, a resolver may go on using an **expired** answer for a while, so as not to leave anyone without service. This is provided for, and depends on its configuration.
- There are also programs that store the address on their own, and resolvers that stretch short TTLs.

That’s why, before switching off an old server, you should check whether requests are still reaching it. The calculation tells you when they **should** stop.

> **Source:** what the TTL is and that it should be lowered before a planned change, from §3.6 of [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html) and §3.2.1 of [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html). The use of expired answers, from [RFC 8767](https://www.rfc-editor.org/rfc/rfc8767.html). Resolvers that stretch a TTL, from the `--min-cache-ttl` option of [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html). They are only linked. The cases and calculations are our own.
