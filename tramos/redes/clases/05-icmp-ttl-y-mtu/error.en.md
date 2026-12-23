---
original: bf5a26e26e86
---
# The clinic’s guide

Fictional case. Whoever fixed the X-ray uploads left this guide for the next person. The network is the one from the readings, without any filter: `recepcion` (`192.168.50.20`), `r1` (`192.168.50.1` and `10.5.0.1`), `r2` (`10.5.0.2` and `192.168.60.1`) and `placas` (`192.168.60.30`). The link between the routers has MTU 1400 and the others, 1500. The routers have no default route. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command or a run of `avisos.py`, what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Guide for maintaining the network**
>
> 1. If the *Host unreachable* notice about `192.168.60.99` comes from `r2`, then `r1` had a row that served to take the packet to `r2`.
> 2. *Net unreachable* and *Host unreachable* are checked the same way: you have to go and see whether the destination machine is on.
> 3. A packet that leaves `recepcion` for `placas` with TTL 2 doesn’t arrive: `r2` discards it.
> 4. If a 1450-byte packet with DF reaches `r1` on its way to `placas`, `r1` discards it and sends a notice to whoever sent it, not to `placas`.
> 5. If `placas` sends a large reply with DF and `r2` discards it because of its size, the notice goes to `placas`. Nothing has to show up at `recepcion`.
> 6. The largest `ping` with DF that crosses between the routers is `ping -s 1400`, because the MTU of that link is 1400.
> 7. So that nobody uses `ping` against the clinic, all ICMP can be discarded at `r1`: the programs use TCP, so they carry on as before.
> 8. If the network moves to IPv6 with the same MTUs, the largest `ping` that crosses in one piece carries 1352 bytes of data. If it’s larger, no router is going to split it.
> 9. If in a trace hop 1 is three asterisks and hops 2 and 3 answer, `r1` is forwarding. What is missing is its notices.

The next person is going to work with this guide: whatever you don’t correct, they will believe.
