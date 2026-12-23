---
original: d5dc19d9f57a
---
# Following a request and seeing where it’s cut (8 min)

For each step there is a place to look. The question is always the same: **is the request here?**

| Step | Where you look |
| --- | --- |
| Filter | What the requester saw and the server’s log |
| Sensor | The capture: `tcpdump -nn -r captura.pcap` |
| Rule | Suricata again, by hand, on that same capture and with a new folder |
| Log | The `eve.json` **the script reads**: whether it has the alert and what time its last line is from |
| Notice | The list of notices |

The third deserves an explanation. If you run Suricata by hand and it raises an alert, the rule is fine and the problem comes later. If it doesn’t either, it’s in the rule or in how Suricata read the capture. This is **repeating a single step** with a known input.

## Each round’s mark

`eve.json` grows: if Suricata writes twice in the same folder, the new alerts go below the old ones. A script that looks for “is there a test alert?” will find yesterday’s and say everything is fine today.

That’s why each test carries a **mark** that isn’t repeated: `/prueba-del-sensor?ronda=41`, then `ronda=42` (*ronda* is “round”). The script looks for this round’s. The others don’t count.

## A case to complete

**Fictional case.** A thimble factory sends two tests in round 42, one per zone. No notice arrived. The zones are `estampado` (stamping) and `ventas` (sales).

| | Test from `estampado` | Test from `ventas` |
| --- | --- | --- |
| Requester | 200 | 200 |
| Server’s log | it’s there, 15:00:02 | it’s there, 15:00:03 |
| Capture | it isn’t there | it’s there, 15:00:03 |
| Suricata by hand | no alert | one alert, `ronda=42` |
| `eve.json` the script reads | no alert from `estampado` | last alert: `ronda=41`, from 14:00 |
| Notices | nothing | nothing |
| **It was cut at** | **the sensor** | ______ |

In the first column, the request reached the server and not the capture. Complete the second and write which two rows you compared.

Notice that there are **two** faults. Fixing the first doesn’t make the notice from `ventas` arrive.

## The packets that get lost

The sensor can be in the right place and still lose packets. If the program that captures doesn’t collect them in time, the **kernel**, the core of the operating system, runs out of room and drops the new ones. `tcpdump` counts those drops when it ends: `packets dropped by kernel`.

Suricata can also capture on its own. In that case it counts them in `stats.log` as `capture.kernel_drops`. Its documentation recommends keeping it below 1% of `capture.kernel_packets`, because losing a lot gives fewer events and fewer alerts. In this class `tcpdump` does the capturing, so you look at `tcpdump`’s counter.

Two cautions when reading it:

- **A little isn’t nothing.** With 0.5% loss, one of the lost packets may be the one you were looking for. The number says how much is missing, not what is missing.
- **Zero isn’t everything.** That counter knows nothing about what the network card dropped, or about what never went through that interface.

> **For reference only:** [Performance Analysis](https://docs.suricata.io/en/suricata-7.0.10/performance/analysis.html), §11.11.2, and [Statistics](https://docs.suricata.io/en/suricata-7.0.10/performance/statistics.html), §§11.6.1.1 and 11.6.2, from the Suricata 7.0.10 documentation, and [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html): what each number counts. Paraphrased; the cases are our own.
