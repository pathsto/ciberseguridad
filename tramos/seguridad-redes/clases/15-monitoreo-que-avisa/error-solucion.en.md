---
original: 0d3dd707789d
---
# Solution: the closing note

The wrong ones are **3**, **6** and **9**.

## The three wrong ones

**3. The test uses another rule.** `/prueba-del-sensor` gives alert 1001600, and `/clientes`, 1001601. They share the filter, the sensor and the script, but not the rule or the line on the list. **What’s missing:** in round 8 nobody requested `/clientes`, so no file shows it. It may arrive; it isn’t proven. **Smallest test:** request `/clientes` from `asistente` and expect an `ALERTA` with 1001601. **The clue that showed it:** the deleted plan. In round 7 the tests gave `bien` and that alert didn’t arrive.

**6. The kernel’s zero is about a single kind of loss.** It doesn’t count what the card dropped, or what went through another interface, or what happened with the sensor turned off. And if the system doesn’t report the figure, `tcpdump` also shows 0. **The evidence** is in round 7: the counters gave 0 and the request to `/clientes` was missing. **Smallest test:** compare each server’s log with the captures, request by request, for those hours. **The clue that showed it:** who counts and what they can see.

**9. What goes down doesn’t say so.** `FALLA` is written by the script. **The evidence** is in `avisar.py`: no other program writes to that list. If it doesn’t run, no line appears. **Smallest test:** skip a pass and look at `avisos.txt`: it has to stay the same. **The clue that showed it:** the watcher and the watched are the same. You notice by the time of the last pass, if someone looks at it.

## The ones that hold and look similar

- **1** uses two requests: one that gets no reply and another that does. With the first alone, `cobros` could be turned off.
- **2** says the same as the test showed, and nothing more: that zone, in that round.
- **4** rests on the 13:02:25 line, with number 1001612.
- **5** comes from `eve.jsonl`, which has that alert, and from `avisos.txt`, which doesn’t.
- **7** comes from `servidores.txt`, at 13:03:40. Another source saw what the sensor didn’t.
- **8** is the companion of 9. There the script keeps running and notices the missing test.
