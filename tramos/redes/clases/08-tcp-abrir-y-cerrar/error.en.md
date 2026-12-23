---
original: 624a2a0a5d1a
---
# The guide for the next shift on call

Fictional case. Someone left this guide for whoever looks after the radio’s system. The studio’s program and the library’s run on two Linux hosts joined by a router. There are no filters. The studio sets a five-second limit on everything. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you’d run and what you expect to see. For the correct ones, write what supports them.

> **Guide to the radio’s connections**
>
> 1. If `connect` finishes without an error and then no answer arrives, the library’s program may be stuck without having called `accept`.
> 2. If `connect` times out, the SYN didn’t reach the library: the way there has to be checked.
> 3. If `connect` gives “refused”, the route there and the route back both work, even if the library’s program is closed.
> 4. The studio sent its SYN with `seq 2000` and a 40-byte request: the `ack` that acknowledges the whole request is 2041.
> 5. When `recv` returns zero bytes, the other side has finished sending. The connection goes on taking up a slot until this program closes too.
> 6. If connections in `CLOSE-WAIT` pile up at the library, the studio is leaving without closing them.
> 7. `CLOSE-WAIT` connections clear by themselves after a minute, just like `TIME-WAIT` ones.
> 8. If the library closed first and is restarted right away, `bind` can fail. If its program always asks for `SO_REUSEADDR` before `bind`, that `TIME-WAIT` doesn’t prevent it.
> 9. If `ss` at the library shows only `LISTEN` while the studio waits, the SYN may still be arriving: a capture tells.

Whoever reads the guide will use it to decide which host to check: whatever you don’t correct, they’ll believe.
