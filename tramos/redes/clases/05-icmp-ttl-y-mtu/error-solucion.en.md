---
original: 524d884c6b8b
---
# Solution: the clinic’s guide

The wrong ones are **2**, **6** and **7**. The tests with `avisos.py` were run, in `labs/05-icmp-ttl-y-mtu`. They calculate with rules: they show what the rules say, not a network.

## The three wrong ones

**2. They are two different faults.** *Net unreachable* is sent by a machine that found no row: you check **its table**. *Host unreachable* is sent by one that did find it and got no answer when asking for the address: you check **on the destination’s side**. **Evidence:** `r1`’s table has no row for `192.168.70.9`, so that machine can be on and the notice is the same. **Smallest test:** `python3 avisos.py mandar redes/clinica.txt recepcion 192.168.70.9` gives a notice from `r1`, type 3 and code 0. With `192.168.60.99`, the notice is from `r2`, code 1. **What was needed:** reading who sends the notice and what it was missing, not just the word *unreachable*.

**6. The headers are missing.** `-s` gives the data. With 1400 of data the packet is 1400 + 8 + 20 = 1428 long, and the link allows 1400. The largest is `-s 1372`. **Evidence:** the sum, and that the MTU includes the IP header. **Smallest test:** `python3 avisos.py mandar redes/clinica.txt recepcion placas datos=1400` gives a notice from `r1` with MTU 1400. With `datos=1372` it arrives and with `datos=1373` it doesn’t. **What was needed:** asking, for each number, which headers it includes.

**7. TCP depends on ICMP too.** The programs don’t use it directly, but their system needs the “doesn’t fit” notice to shrink the packets. Without that notice, the connection opens, small things get through and the X-rays stand still: the problem this guide was meant to prevent. **Evidence:** the 1400 link and the sequence in reading 3. **Smallest test:** `python3 avisos.py mandar redes/clinica-muda.txt recepcion placas datos=1400` ends in `recepcion VE: nada`, that is, “recepcion sees: nothing,” and with 56 bytes of data the reply arrives. That file discards only the notices. The guide’s filter is broader: it would also cut off the 56-byte `ping`, and the large packet would be lost just as silently. **What was needed:** separating `ping`, which is one use of ICMP, from the notices, which are another. If you don’t want to answer `ping`, you filter that message and not all of them.

## The correct ones that look like them

- **1** is correct: if `r2` sends the notice, the packet reached `r2`, and the only way was through a row on `r1`. It doesn’t say why the machine is missing.
- **3** is correct: `r1` passes it on with TTL 1 and `r2` lowers it to 0. With 3 it arrives, because `placas` doesn’t forward and doesn’t take anything off.
- **4** and **5** are two correct ones about the same rule: the notice goes to the **source** of the discarded packet. What changes is who sent the large packet. In 4 it can be `recepcion`; in 5 it’s `placas`.
- **8** is correct: 1400 − 40 − 8 = 1352. In IPv6 the router never splits. A larger one crosses only if its creator splits it, and then it no longer travels in one piece. It looks like 6, and the difference is that this one subtracts the headers.
- **9** is correct: the probes for hops 2 and 3 went through `r1`, which in this network is the only path. It talks about forwarding, not about `r1` being well configured.

Shortcuts don’t work here: the wrong ones aren’t the longest, and the pair 4 and 5 is of two correct ones.
