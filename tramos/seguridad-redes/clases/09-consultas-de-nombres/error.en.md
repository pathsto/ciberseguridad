---
original: 059f98d460f5
---
# The soda siphon works report

Fictional case. Someone prepared this report with the files from your practice: the queries, the leases, the flows and the two series from 18 November. It’s tidy and sounds confident. **Three of the nine statements are wrong:** the evidence contradicts them or isn’t enough to support them.

For each statement, decide whether it holds. For each one you mark as wrong, write **the evidence that refutes it** (a record or a field) and **the minimal test** that would settle it: what you’d look at and what you expect to see. For the others, write what supports them.

> **What happened on the network on 18 November**
>
> 1. At 11:20:02 UTC, the address `10.7.1.34` belonged to `reparto`, even though in the afternoon it belonged to `tablet-ventas`.
> 2. `agente` asked for `premio-sifones.example`, and the sensor didn’t see it connect afterwards to the address it received.
> 3. `oficina` also went to `premio-sifones.example`: its flow F11 goes to that site’s address.
> 4. `oficina` made two connections to the addresses of `correo.nube.example` and a single query for that name, and the TTL is enough to explain it.
> 5. `visita` didn’t ask for any name: `10.7.1.51` doesn’t appear in the queries.
> 6. `despacho` tried to connect to the address of `turnos-camion.example`, and there’s no reply in the flows.
> 7. The burst of names that don’t exist came from `10.7.1.34` when that address belonged to `tablet-ventas`.
> 8. No data left `agente` through the series of long names, because there are no connections resulting from it.
> 9. With these files you can’t say which person was using `reparto` at 11:20 UTC.

With this report someone is going to decide which hosts to check and which to leave alone.
