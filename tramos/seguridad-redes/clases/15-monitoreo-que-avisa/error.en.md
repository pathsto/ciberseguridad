---
original: 5b89dc2d5ea3
---
# The tin-toy workshop’s closing note

Fictional case. Someone applied the fixes from part 4: they removed the extra rule, added a sensor on `agente0` and corrected the list of notices. The next day they ran round 8, with five requests: each zone’s test, `asistente` to `cobros` and `cuentas` to `cobros`. A price was also changed and a plan deleted. This is what was left:

```text
clientes
  asistente -> cobros:8080  GET /saldos  sin respuesta en 2 segundos
  cuentas   -> cobros:8080  GET /saldos  contestó 200

avisos.txt
  == ronda 8, revisada 2026-12-10T13:10:02Z
  ALERTA  2026-12-10T13:01:10Z  10.16.2.21 -> 10.16.4.10:80  1001603  Cambian un precio
  ALERTA  2026-12-10T13:02:25Z  10.16.1.12 -> 10.16.4.20:80  1001612  Borran un plano
  PRUEBA  taller: bien
  PRUEBA  oficina: bien
  PRUEBA  agente: bien

contadores de las tres capturas
  0 packets dropped by kernel
```

*Clientes* are the clients: “sin respuesta en 2 segundos” is no reply in 2 seconds, and “contestó 200”, answered 200. *Cambian un precio* is “someone changes a price”; *Borran un plano*, “someone deletes a plan”. *Contadores de las tres capturas* are the counters of the three captures.

The note is tidy and sounds confident. **Three of the nine statements are wrong:** the files contradict them or aren’t enough to support them.

For each one you mark, write **the evidence that refutes it**, or the evidence that’s missing, and **the smallest test** that would settle it. For the others, write what supports them. You can look at the round 7 files again.

> **Closing round 8**
>
> 1. The filter now cuts `asistente` to `cobros`, and `cobros` still answers who it has to answer.
> 2. The new sensor saw the test from `agente` in this round.
> 3. Since the test from `agente` arrived, a request to `/clientes` would also reach the notices.
> 4. Deleting a plan now reaches the notices.
> 5. In round 7, Suricata had saved the alert for the deleted plan, and the script didn’t pass it on.
> 6. The kernel dropped nothing, so the captures have every request from that morning.
> 7. In round 7 there was a request to `/clientes`, even though no notice shows it.
> 8. If tomorrow the `oficina` sensor is turned off and the script keeps running, a `FALLA` for that zone will show up.
> 9. If tomorrow the script stops running, a `FALLA` for all three zones will show up.

With this note, the workshop is going to stop looking at the list every day.
