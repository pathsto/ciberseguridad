---
original: 05122f62b785
---
# The address changes hands (8 min)

The most expensive mistake in this matching is accusing the wrong host. It happens when you look for who has an address **today**, instead of who had it **at that time**.

The DNS guide from NIST, the United States standards institute, asks for this plainly: to know which host an address belongs to, you need the **history** of its assignments, for example the DHCP leases. The current list isn’t enough.

> **Source:** §2.1.3 of [SP 800-81r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-81r3.pdf), by Scott Rose, Cricket Liu and Ross Gibson, NIST. Link only; the sentence is a paraphrase.

## To complete

**Fictional case.** At the candle workshop, `10.9.1.26` had two leases on the same day:

| | Lease, local time (`-03:00`) | In UTC | Host |
| --- | --- | --- | --- |
| K4 | 09:02:00 to 12:30:00 | 12:02:00 to 15:30:00 | `pedidos` |
| K7 | 12:45:00 to 18:00:00 | … to … | `horno-2` |

A question from `10.9.1.26` arrives at **15:20:10 UTC** and another at **16:20:10 UTC**.

Complete the K7 row, and then write which host asked each question and why. Notice what you would have answered if you had compared 15:20 with the local times without converting them. The answer is at the end of the practice solution.

The care needed is always the same: **time zone first, comparison second**. A time written as `2026-10-07T12:45:00-03:00` already tells you the difference: `-03:00` means “three hours behind UTC.” The `Z` at the end means it’s already in UTC. If a log doesn’t state its zone, you find that out before using it.

## What a lease proves

It proves that the DHCP server lent that address to the network card that identified itself with a certain **MAC address**, the number hosts use inside a local network. That’s enough for almost every case, and it has three limits:

- A host can use an address typed in by hand, without asking for it. It won’t appear in the leases.
- DHCP doesn’t check the identity of whoever asks. A host can pretend to be another one.
- The host’s name doesn’t say who was using it either.

Conversely, a single host can go through two addresses in one day. If the MAC matches, the two leases tell the story of just one.

> **For reference only:** that DHCP doesn’t authenticate and that a client can pretend to be another one, in [§7 of RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-7). Paraphrase.

## One address, several names

There’s one more thing to watch at the other end of the match. The workshop has these two queries, from two different hosts:

```text
id   hora UTC      cliente    nombre                resultado  respuestas
D20  17:02:41.100  10.9.1.31  mechas.example        NOERROR    198.51.100.12
D21  17:09:15.700  10.9.1.40  velas-gratis.example  NOERROR    198.51.100.12
```

Both names lead to the **same** address. It’s very common: one server can host many sites, and it knows which one you’re asking for because the request carries the name. A flow doesn’t.

If there’s later a flow from `10.9.1.31` to `198.51.100.12`, did it visit `velas-gratis.example`? The flow only shows the address. What makes it **compatible** with `mechas.example` is that this host asked for that name a moment earlier. The other name sharing the address doesn’t bring it any closer.

The opposite also happens: an answer can bring several addresses for one name, and the program uses one of them. When you look for the flow, you have to try them all.

> **For reference only:** that a server tells several names apart by a field in the request, in [§7.2 of RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-7.2). Paraphrase. The candle workshop’s logs are made up.
