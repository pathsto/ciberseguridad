---
original: ab001baee0a4
---
# The print shop’s notes, now with IPv6

Fictional case. Whoever added IPv6 to the print shop left these notes for the next person. The network is the one in `redes/imprenta.txt`: `caja` at the counter, `plotter` in the workshop and `r1` in between, which advertises a prefix on both its interfaces. The machines use Linux and `r1` has no filters. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command or a run of `red6.py`, what you expect it to give and, if you ran it, what it gave. If the program can’t show it, say what would be needed. For the correct ones, write what supports them.

> **Notes for looking after the network**
>
> 1. `2001:db8:0:0:5:0:0:7` is written `2001:db8::5:0:0:7`. There are two runs of zeros of the same length and the first is replaced, so `2001:db8:0:0:5::7` isn’t the fixed form, even if a program accepts it.
> 2. If `r1` is switched off, `caja` keeps its link-local address, because it didn’t get it from `r1`.
> 3. To `ping` the plotter’s link-local address from `r1`, add `%eth0`: it’s the interface the plotter has in the workshop.
> 4. On `caja`, the IPv6 default route points to an address that starts with `fe80:`. There’s nothing to correct: it’s `r1`’s address on the counter cable.
> 5. Without IPv4, `plotter.imprenta.test` doesn’t open from `caja`, and that doesn’t prove that the plotter is failing: `caja` looks up names at an IPv4 address.
> 6. If the plotter’s log has requests from two global addresses at the counter, they’re from two machines: each interface uses only one.
> 7. With IPv6, the internet router doesn’t translate addresses. So it can’t stop a connection that starts outside, even if no machine inside asked for it.
> 8. A final part with `ff:fe` in the middle suggests that it was built with a MAC. To say that it’s a given machine’s, you also have to compare the other six bytes, with one bit flipped in the first.
> 9. Don’t cut all ICMPv6 “just in case”: without it, a machine can’t find out the physical address of a new neighbor on its cable, and has nobody to deliver the frame to.

The next person will work with these notes: whatever you don’t correct, they’ll believe.
