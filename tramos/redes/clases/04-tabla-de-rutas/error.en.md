---
original: 367c99edd2f7
---
# The print shop’s notes

Fictional case. Whoever repaired the print shop’s network left these notes for the next person. The network is the one from reading 2: `caja`, the till (`192.168.10.20`), `r1` (`192.168.10.1` and `10.0.0.1`), `r2` (`10.0.0.2` and `192.168.20.1`) and `plotter` (`192.168.20.30`). All the machines run Linux. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command or a run of `rutas.py`, what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Notes for maintaining the network**
>
> 1. If two rows cover a destination, the one with the longest prefix is used, even if it comes last in the table.
> 2. The default route covers any IPv4 address, and it’s used only when no other row covers the destination.
> 3. If the longest row leads to a router that is off, the machine uses the next one that covers the destination.
> 4. A `ping` from the till to the plotter that gets a reply proves that the way there and the way back between those two addresses worked at that moment. It doesn’t prove the same for the rest of the workshop.
> 5. If the till’s request reaches the plotter, the reply has a path: it goes back through the routers that brought the request.
> 6. Without a default route, the till can still talk to the other machines in `192.168.10.0/24`, because for them it uses the row of the connected network.
> 7. With `net.ipv4.ip_forward` at 0, `r1` can answer a `ping` from the till to `192.168.10.1` and not pass any on to the workshop.
> 8. To save a hop, the till can use `192.168.20.0/24` via `10.0.0.2`, and that way it delivers straight to `r2`.
> 9. If a capture on the plotter shows that the request comes in and no reply goes out, the way there worked. That alone isn’t enough to say that the plotter is missing a route.

The next person is going to work with these notes: whatever you don’t correct, they will believe.
