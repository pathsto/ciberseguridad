---
original: 3aeb3e041871
---
# Solution: four captures and six questions

The packet numbers, the counters and round 7 come from `probar.sh`, run on 23 December 2026. The data is made up. Your wording may differ.

## 1. What the guide says

- **A passive sensor** receives a copy: “no traffic actually passes through the sensor”.
- **A spanning port** may not see everything if the switch is configured wrongly or is under heavy load: “when a switch is under heavy loads, its spanning port might not be able to see all traffic”. It can also be disabled for a while.
- **The tap** usually calls for some network downtime to install it, and it has to be bought.
- **With two sensors that see parts**, it may be that neither recognizes the whole event: each step, alone, looks harmless.
- **Inline** if traffic is going to be stopped; **passive** if not.

The first sensor would go on `r1`. The phrase is “divisions between networks”: that’s where the office, the internet and the head office are separated. Which side it goes on is still to be decided, and the questions settle that.

## 2. The same connection, four times

| Capture | Line | Time | Source | Destination | Bytes |
| --- | --- | --- | --- | --- | --- |
| `equipo` | 2 | 14:07:21.400 | `10.7.1.11:51244` | `10.7.50.10:8443` | 60 |
| `antes` | 1 | 14:05:04.000 | `10.7.1.11:51244` | `10.7.50.10:8443` | 60 |
| `despues` | 1 | 14:05:04.000 | `10.7.9.2:51244` | `10.7.50.10:8443` | 60 |
| `tunel` | 1 | 14:05:04.000 | `203.0.113.9:51820` | `198.51.100.40:51820` | 124 |

NAT changes the source. The tunnel hides both. The time in `equipo` doesn’t add up: it says the packet left more than two minutes **after** `r1` saw it.

The 64 extra bytes are the outer packet: its IP header, the UDP one, what WireGuard adds and some padding.

At 14:05:58, `tunel` shows one packet going and one coming back between the ends, and nothing else. `despues` shows what they were: a `SYN` to `romaneo`, port 5432, and an `RST` in reply. It doesn’t say which host sent it, because it goes out with the address of `r1`. That’s in `antes`: it was `agente`.

## 3. Six questions and two sensors

| | `equipo` | `antes` | `despues` | `tunel` |
| --- | --- | --- | --- | --- |
| 1. Did `romaneo` reject? | no | yes, 23 | yes, 16 | no: it’s encrypted |
| 2. Who talked to port 22? | no | no | no | yes, 15 and 30 |
| 3. Which host talked to `192.0.2.80`? | no | yes, 12 | no: it doesn’t go through the tunnel | no: it goes out as `203.0.113.9` |
| 4. Did the weights arrive? | yes, 1, 16 and 17 | no | no | no |
| 5. Last time with `romaneo`? | no: it only sees what involves `despacho` | yes, 23 | yes, 16 | no: the tunnel also carries what’s for other servers |
| 6. Where does the tunnel come from? | no | no | no | yes, 2 |

**Looking only at `equipo`**, the last time would be the one on line 15, at 14:07:23. It’s wrong twice: the clock runs ahead, and `agente` talked to `romaneo` later. Nothing in that capture warns that someone is missing. The network diagram does.

| Pair | Answers |
| --- | --- |
| `equipo` and `antes` | 4: 1, 3, 4 and 5 |
| `equipo` and `despues` | 3: 1, 4 and 5 |
| `equipo` and `tunel` | 3: 2, 4 and 6 |
| `antes` and `despues` | 3: 1, 3 and 5 |
| **`antes` and `tunel`** | **5: all but 4** |
| `despues` and `tunel` | 4: 1, 2, 5 and 6 |

`antes` and `tunel`. `antes` answers three, and `despues`, two that are already in `antes`.

In `trabajo/respuestas.txt`:

```text
1 antes despues
2 tunel
3 antes
4 equipo
5 antes despues
6 tunel
par antes tunel
quedan 4
```

**What none of them sees:** whatever `balanza` and `agente` send each other. They’re on the same subnet, it doesn’t pass through `r1`, and `equipo` sees only what involves `despacho`. Seeing it would take a spanning port on the switch, which adds another sensor to maintain and also shows what nobody asked about, or a capture on one of those hosts.

**A seventh question for `despues`:** for example, “did anyone from the head office come in to administer `r1` through the tunnel?”. That packet is addressed to `10.7.9.2`: in `tunel` it’s encrypted and it doesn’t reach `lan0`.

## 4. The time and what’s missing

**The clock.** The `SYN` is at 14:07:21.400 in `equipo` and at 14:05:04.000 in `antes`: 137.4 seconds. The last packet, at 14:07:23.754 and at 14:05:06.354: 137.4 again. In those two seconds the difference didn’t change. The wrong one is `despacho`, because `r1` gets its time over NTP. It runs ahead, so you subtract: `corregir -137.4`.

Corrected, the first weight is from 14:05:01.200. The attempt on port 5432 is from 14:05:58, almost a minute **later**. Without correcting, the weight shows as 14:07:18 and the order comes out backwards.

**The lost ones.** The counter for `antes` says 3. In the connection to `romaneo` exactly three are missing, so those are all of them: `faltan 7 9 12`, the packets of 1252, 912 and 92 bytes that `romaneo` sent. There’s a clue even without `equipo`: in `antes`, `despacho` sends two `ACK`s in a row, 6 and 7, which acknowledge something the capture doesn’t show.

Numbers 1, 16 and 17 in `equipo` are the weights from `balanza`. They weren’t lost: they go through the switch and never reach `lan0`. The two cases look the same, like a gap, and have different causes.

**If the `RST` had been lost,** `antes` would be left with a `SYN` with no reply, and you’d have answered “it didn’t reject it, it didn’t reply”. The counter being other than 0 should make you doubt. `despues` would show it: that’s what two places seeing the same thing is good for.

**Round 7.** `despacho` writes down 14:24:27 for what `r1` writes down as 14:22:30: it runs 117 seconds ahead.

| Event | Calculation | UTC |
| --- | --- | --- |
| `a`, `despacho` | 14:26:12 − 117 s | 14:24:15 |
| `b`, `despacho` | 14:26:26 − 117 s | 14:24:29 |
| `c`, `balanza` | 11:26:13 + 3 h | 14:26:13 |
| `d`, `romaneo` | 11:25:08 + 3 h | 14:25:08 |
| `e`, `r1` | already there | 14:25:46 |
| `f`, `r1` | already there | 14:23:05 |

The order is `f a b d e c`. In another round, follow the same two steps: first the zone, then the clock.

## 5. What gets kept

```text
guarda antes cabeceras 7 para 1 lee redes
guarda antes flujos 180 para 3,5 lee seguridad
guarda tunel flujos 180 para 2,6 lee seguridad
```

The sum is 7 × 1.5 + 180 × 0.02 + 180 × 0.03 = 10.5 + 3.6 + 5.4 = **19.5 GB**. One line per question is also fine, or question 5 on its own with 30 days. The roles, here the network team (`redes`) and the security team (`seguridad`), are a choice.

- **Everything in headers:** 180 × 1.5 + 180 × 1.6 = 558 GB. It doesn’t fit.
- **The content from `tunel`:** 25 GB a day, and almost all of it encrypted. No question asks for it.
- **Question 1 calls for headers** because `RST` is a flag, and this stage’s flows don’t have them. A flow would show one packet going and one coming back: it suggests a rejection, it doesn’t prove it.
- **A use that shouldn’t be allowed:** going through the flows from `antes` to see what time each person sits down to work.
- **Question 4 is left out.** To whoever needs it: “neither of the two sensors sees that traffic. Look for it in the program on `despacho` that receives the weights.” Its absence from the sensors doesn’t say the weights didn’t arrive.

## 6. The map library

**The timeline.** The same connection shows as 02:05:10 UTC on `r` and as 23:08:40 on `planos`. 23:08:40 local time is 02:08:40 UTC, so `planos` runs 3 minutes and 30 seconds ahead.

| UTC | What happened |
| --- | --- |
| 02:05:10 | `agente` opens a connection to `planos` |
| 02:05:40 to 02:08:30 | 900 maps are read, already corrected |
| 02:10:05 to 02:24:40 | Ten connections upload 1.1 GB to `198.51.100.90` |

| Point | Verdict | Why |
| --- | --- | --- |
| 1 | Evidence is missing | After NAT, the hosts in `salas`, those in `deposito` and the router itself all go out with the same address. The reading of the maps points suspicion at `agente`, and doesn’t prove it |
| 2 | It holds | It ended at 02:08:30. With the zone and without the clock it came out as 02:12:00, and it looked false |
| 3 | Wrong | The 0 speaks of what reached `borde`. What goes from `salas` to `deposito` doesn’t pass through there: the connection in B is an example |
| 4 | Evidence is missing | `planos` and `copias` share a subnet. Nothing that was kept sees what goes on between them |
| 5 | Wrong | The connections are TLS: what would be kept is a year of encrypted data, still without knowing which host sent it |
| 6 | It holds | The question is about an address that has already been changed at `borde` |

**The second sensor** goes on `r`, on the interface towards `salas`, before NAT. Flows are enough: for example, 180 days, to know which host talks to which address, read by whoever handles incidents. It wouldn’t say which maps left: the closest thing to that is the log on `planos`, which has to be kept and whose clock has to be fixed.

**What would still go unseen** is what `planos` and `copias` say to each other, and what the hosts in `salas` say among themselves. You also couldn’t tell which host in `deposito` goes out to the internet: that traffic doesn’t pass through the `salas` interface, and at `borde` its address has already been changed.

The report invites you to buy disk. What was missing was a place.
