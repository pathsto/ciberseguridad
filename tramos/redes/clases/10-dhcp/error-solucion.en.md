---
original: 1586310f250c
---
# Solution: the clinic’s notes

The wrong ones are **2**, **6** and **9**. The tests with `dhcp.py` were run. Those that use a real network come from the documentation and **were not run**.

## The three wrong ones

**2. The mask changes which destinations the router is used for; it doesn’t cancel the router.** With `255.255.0.0`, `recepcion` believes all of `10.40.x.x` is on its cable. It loses appointments, which starts that way, and keeps using the router for the rest. **Evidence:** variant c in part 3. **Smallest test:** `python3 dhcp.py probar redes/variante-c.txt recepcion`. The outside site, `203.0.113.50`, says `LLEGA` (arrives), and appointments, `NO LLEGA` (doesn’t arrive). **What was needed:** comparing each destination with the prefix received, instead of deciding for all of them at once.

**6. At 4 hours it starts asking; the lease doesn’t expire.** That’s T1, half the lease. `recepcion` keeps trying, at 7 hours it asks everyone and only at 8 does it stop using the address. **Evidence:** §4.4.5 of RFC 2131. **Smallest test:** `python3 dhcp.py tiempos 8h 3h 5h`. At 4 hours it says “sin respuesta, sigue usando la dirección” (no answer, it keeps using the address), and at 5 h 30 min it renews. The program applies the rule in the document. On a network you check it by turning off your own server and looking at the address after T1. **What was needed:** separating three moments: asking, asking everyone and expiring.

**9. The server doesn’t announce changes.** `recepcion` keeps what it received until it asks again: because someone makes it ask or because T1 arrives. **Evidence:** in the exchange, the settings travel in the replies to a request from the client. **Smallest test:** in a copy of `redes/veterinaria.txt`, which already has the router corrected, add `tiene recepcion 10.40.0.114/24 router 10.40.0.2 dns 10.40.0.2` and run `probar`. Appointments still says `NO LLEGA`. Once you delete that line, it arrives. **What was needed:** asking when the new setting reaches the machine, and not only whether it’s written correctly.

## The correct ones that look similar

- **1** is correct. A broadcast stays on its network, and the machine that forwards it is the *relay agent*.
- **3** is correct. A neighbor gets its packets directly: the router isn’t involved. It looks like 2 because both talk about what works and what doesn’t, and this one doesn’t conclude too much.
- **4** is correct. That’s what the `dnsmasq` manual says, and on this network the server doesn’t forward. If the server and the router were the same machine, that value would be fine.
- **5** is correct: typing the number avoids the lookup. The “may” matters, because appointments also has to be working. It’s variant d.
- **7** is correct. Both cases use only those messages. The source of the REQUEST tells them apart: `0.0.0.0` if it remembered the address, its own if it was renewing.
- **8** is correct and is the most careful one: it says what is known and what is still to be found out.

Shortcuts don’t work here: the wrong ones aren’t the longest on the list, and 5, which is about a single wrong setting just like 2, is correct.
