---
original: af93914409c9
---
# The router’s notes

Fictional case. Whoever configured the bookshop’s router left these notes for the next person. The network is the one from the readings: `caja` (`192.168.30.20`), `tableta` (`192.168.30.21`), `catalogo` (`192.168.30.80`), with IPv4 and IPv6, and `203.0.113.5` on the outside. The filter is the one from reading 2, complete in `reglas/lectura.nft`:

```text
table inet filtro {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept                                 # 1
        ct state invalid drop                                               # 2
        iifname "dentro" oifname "fuera" tcp dport 443 accept               # 3
        iifname "fuera" ip daddr 192.168.30.80 tcp dport 443 accept         # 4
    }
}
```

**Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: one or two packets in a file and one run of `filtro.py pasar`, what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Notes for maintaining the router**
>
> 1. If the till and the tablet use the same source port towards the same port on the same server, the router changes one. That’s why the port seen outside isn’t enough to know which machine it was.
> 2. Rule 4 has the wrong address: what arrives from outside says `203.0.113.5`, so that’s the one that has to go there.
> 3. For the *Packet Too Big* notice about an IPv6 download to arrive, a rule in `input` is needed, just as for the neighbor messages.
> 4. The table is `inet`. Over IPv6, the till can open TCP 443 outside with rule 3, but no one outside opens the catalog. To open only that machine, another rule has to be added, with its IPv6 address.
> 5. A packet that arrives on the outside cable addressed to `192.168.30.20:5432` isn’t stopped by translation. Here the policy stops it.
> 6. The till being able to open the catalog doesn’t test rule 4, because those packets don’t cross the router.
> 7. Rule 2 can’t be removed: without it, a `SYN-ACK` nobody asked for would reach the till.
> 8. If a rule that drops everything from the tablet is added right after rule 1, the connections the tablet already had open keep working.
> 9. This file doesn’t filter what is addressed to the router itself. An `input` chain has to be added: the `drop` policy in `forward` doesn’t reach it.

The next person is going to work with these notes: whatever you don’t correct, they’ll believe.
