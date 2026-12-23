---
original: 709cfbce98d4
---
# Solution: your sensor, and a network with three faults

Your words may be different. Compare which evidence you used at each step.

## 1. What the kernel counts

- **`kernel_drops`** are the packets the kernel dropped instead of handing them to the program: *“discarded instead of being sent to userspace”*.
- **It isn’t the whole story** because the network card may also have dropped some: *“the NIC may also have dropped packets”*. The *NIC* is the card.
- **Below 1%** of `kernel_packets`. With a high loss there may be fewer events and fewer alerts.
- **`tcp.reassembly_gap`** also goes up with wrong checksums and if Suricata runs out of memory for those connections. The first is the one in part 3.
- **The sum:** 1,300 out of 52,000 is 2.5%, more than recommended. If you counted over the total, 53,300, it’s 2.4%. About the request you write “it isn’t in the logs, and the sensor lost 1,300 packets”. That doesn’t prove it didn’t exist.

## 2. Your sensor

Suricata saves **three** alerts: two tests and `/sueldos`. The script writes the heading, one `ALERTA` and two `PRUEBA … bien`. The tests don’t come out as alerts: the script uses them to say that zone is fine.

The test from `agente` through the five steps:

| Step | Where it’s seen |
| --- | --- |
| Filter | `curl` showed the response, and `servidor.txt` has the request from `10.15.3.10` |
| Sensor | `r1.pcap`, second line of `leer.py captura` |
| Rule and log | `eve.json`, alert 1001500 from `10.15.3.10` |
| Notice | `avisos.txt`, `PRUEBA  agente: bien` |

Rule and log are seen together when everything works. To separate them you have to repeat Suricata by hand.

In `avisar.py`, the mark is built in `marca = PRUEBA + ronda`. If an alert has a number that isn’t in the configuration, **it doesn’t pass it on and says nothing**. Remember that in part 4.

## 3. Four ways of not watching any more

| Round | What happened | What the script wrote |
| --- | --- | --- |
| 2, turned off | There’s no capture | `FALLA` for both zones: it isn’t in the capture |
| 2, files from round 1 | It reads the earlier ones | The same, and it also repeats the `ALERTA` for `/sueldos` |
| 3, `taller0` | It doesn’t see `agente` | `taller: bien` and `FALLA` for `agente` |
| 1, without `-k none` | Suricata discards the packets | `FALLA` for both: it’s in the capture, but there’s no alert |

- **With the earlier files**, a script that only looks for “a test alert” would have said everything was fine. The misleading line is the `ALERTA`: it’s the one from round 1, and only the time shows it.
- **With the sensor on `taller0`**, the test from `agente` saved you. With a single test, from `taller`, you’d have seen `bien`, and that round’s request to `/sueldos` would have gone by in silence.
- **Without `-k none`**, the cut is at the rule: the request is in the capture, and Suricata never got to compare it. There’s nothing wrong with the rule. Suricata says so in its `W: pcap` line: the checksums don’t match, and it suggests `-k none`. Use it with captures taken on virtual hosts like these, not as a habit: with traffic that came along a cable, it would make Suricata analyze packets the destination discarded.
- **If nobody runs the script**, `avisos.txt` stays as it was. One possible answer: “every day at 9, I check that the last pass is from today”. Another is fine too, if it says who, what they look at and when.

## 4. The tin-toy workshop

What was expected and what happened:

| | Should it get through? | Should it raise a notice? | What happened | Step |
| --- | --- | --- | --- | --- |
| E1 | Yes, C1 | Test | Everything | bien (fine) |
| E2 | Yes, C2 | Test | Everything | bien |
| E3 | Yes, C2 | Yes, 1001603 | It reached the notices | bien |
| E4 | Yes, C1 | Yes, 1001612 | It’s in `eve.jsonl` and not in the notices | **aviso** (notice) |
| E5 | Yes, C4 | Yes, 1001601 | The server has it and the capture doesn’t | **sensor** |
| E6 | **No** | No | It answered 200 | **filtro** (filter) |
| E7 | No | No | No reply | bien |
| E8 | Yes, C1 | No | It answered, with no notice | bien |
| E9 | Yes, C3 | No | It answered, with no notice | bien |

- **E5:** the filter lets it through because `asistente` may reach `catalogo`. What it shouldn’t do is request that page, and that’s what the rule had to report.
- **E6 isn’t in the capture either.** But the first thing that turned out different from what was expected is that it got through.
- **E7 and E8** are correct silences. In E7, the sensor on `taller0` saw the attempt, which got no reply.
- **The counters** are at 0. The kernel lost nothing: what came from `agente` never reached those sensors.

**The three causes:**

1. **Filter.** The last rule: `iifname "agente0" ip saddr 10.16.3.0/24 ip daddr 10.16.4.0/24 tcp dport { 80, 8080 } accept`. It opens the whole `agente` zone to the three servers. The comment says it was for the installation, to be reviewed on 30 October.
2. **Sensor.** In `sensor.txt` there’s one `tcpdump` on `taller0` and another on `ofi0`. Nobody added one on `agente0`.
3. **Notice.** `avisar.txt` asks for alert **1001621** and the rule is **1001612**: two digits swapped.

**Why the test came out fine anyway:** it’s only requested from `taller` and `oficina`, which have a sensor, and it uses number 1001600, which is written correctly. One permission too many doesn’t bother it either. None of the three faults is on those tests’ path.

**A fix that meets the conditions:**

- delete the filter’s last rule; the one for C4 already lets through what’s needed;
- add `tcpdump -i agente0 -U -w captura/agente.pcap`;
- change 1001621 to 1001612 and add `zona agente 10.16.3.31`.

With that, `bash check.sh arreglo` gives the following. It says the accesses match `permisos.txt`, that one event per alert reaches the notices and which `FALLA` shows up when each sensor is turned off:

```text
Accesos (calculados):
  370 como en permisos.txt, 0 necesarias cortadas, 0 de más
Un evento por alerta (calculado):
  PUT /precios/30 desde 10.16.2.21: llega a los avisos
  DELETE /planos/9 desde 10.16.1.11: llega a los avisos
  GET /clientes?letra=b desde 10.16.3.31: llega a los avisos
Si se apagan los sensores (calculado):
  sin el de taller0: FALLA de taller
  sin el de ofi0: FALLA de oficina
  sin el de agente0: FALLA de agente
arreglo: bien.
```

- **It’s also valid** to narrow the extra rule until it says the same as C4, or to put a single sensor on `serv0`.
- **Point 7.** `Borran un plano` (“someone deletes a plan”) shows up: the alert was always in `eve.jsonl`. The request to `/clientes` doesn’t: nobody captured it, and correcting the list doesn’t change the past. That’s why `FALLA   agente` comes out. From the next round on, with the new sensor, it would be seen.
- **Point 8.** On `agente0` you also see the attempts the filter cuts, such as `asistente` to `cobros`. On `serv0` you don’t, because they don’t get there. In exchange, a single sensor on `serv0` sees what all three zones request from the servers, and it’s easier to maintain. It doesn’t see what goes from one zone to another.

## 5. Six new cases

Round 5, the one in output D:

| | Step | What shows it |
| --- | --- | --- |
| a | **filtro** (filter) | It was expected to cut it, and it answered 200 |
| b | **filtro** | It was expected to answer, and the filter dropped it. The capture shows the attempt, because the sensor is before the filter |
| c | **regla** (rule) | It’s in the capture, and repeating Suricata by hand gives no alert |
| d | **bien** (fine) | It got through and raised a notice, as expected |
| e | **sensor** | The server has it and the capture doesn’t |
| f | **aviso** (notice) | `eve.json` has the alert and `avisos.txt` doesn’t |

The method is the same in all of them: read “se espera” (what is expected), compare it with the client and keep going down to the first line that doesn’t match. The lost packets distract in both directions: with 11 lost the request may be in the capture, and with 0 it may be missing, because the sensor watches another interface.

## 6. The comb factory

| | Verdict | Based on |
| --- | --- | --- |
| 1 | **Doesn’t hold** | The last pass is from 11:06 and it’s 14:30. The ones from 12, 13 and 14 are missing. `FALLA` is written by the same script that isn’t showing up |
| 2 | Holds | The server’s log has the 12:05:01 request, with a 200 |
| 3 | **Doesn’t hold** | The test leaves `corte`, with a single rule and at 11:05. It doesn’t show that what `ventas` sends reaches the sensor, or that every rule raises an alert, or what happened at other times. It may be true, but not for that reason |
| 4 | Holds | At 13:00, 4,190 packets were dropped: the request may have been among them |
| 5 | **Doesn’t hold** | There are alerts from 12, 13 and 14: the sensor captures and Suricata writes |

- **Where the 12:00 test is cut:** at the **notice**. It’s enclosed by `ronda-12/eve.json`, which has the 12:05:01 alert, and `avisos.txt`, which doesn’t have round 12.
- **A single thing by hand:** run the script with round 12’s capture and `eve.json`, and with another notices file, so as not to add a line to the real list. If it writes `PRUEBA  corte: bien`, the script works and what fails is whatever starts it every hour. If it gives an error, the message says why.
- **The loss at 13:00:** 4,190 out of 52,400 is 8%, well above 1%. It doesn’t explain the missing notices, because the 13:00 test is there. It still needs attention: look at what happened at that time, and if it happens again, capture less or on a host with more capacity.
- **Two changes:** someone, or a program on another host, checks that the last pass is less than two hours old; and a test from `ventas` too. You test the first by skipping a pass on purpose. The second, by skipping the test from `ventas` in one round and expecting a `FALLA` for that zone.
- **What can’t be known** is why the script stopped running, what was in the 4,190 packets, or whether there were real alerts between 11:06 and 14:30 that nobody read. The last one can be found out now: they’re in the `eve.json` files.

If your first impulse was to restart the sensor, look at the order: you’d have touched a step that worked. If you marked 4 as wrong, notice that it doesn’t say the request existed.
