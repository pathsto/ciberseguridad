---
original: 1eee91d7e38e
---
# A reference solution

The output is from the lab, run by its `probar.sh` on Ubuntu 24.04 with Python 3.12.3. If yours says something else, yours is the one that counts: write it down and look for the cause.

## 1. The definition and one packet

- **What sets the limits.** An observation point (“passing an Observation Point”) and an interval of time (“during a certain time interval”). The same traffic, seen from another place or cut at other times, gives other flows.
- **Are the five pieces of data mandatory?** No. The RFC lets you choose header fields and other properties, and names the group of five as the traditional example (“the traditional '5-tuple' Flow Key”).
- **The two directions.** Those five pieces of data join the packets “belonging to a single direction of communication on a single socket”.
- **Closing a flow.** The three reasons are that some time goes by without packets, that resources such as memory run short, or that a long flow is cut every so often. The script uses the first. With a silence of 0, says the RFC, each packet would be a flow. Our script doesn’t accept 0.
- **Packet 10.** You add 452, from the IP column. The other 52 bytes are headers: 20 for IP and 32 for TCP with its options.

**What this doesn’t show:** that other tools use these five fields or add up the same thing. You have to look at their documentation.

## 2. Group by hand

The gaps within each group of five pieces of data are these: less than 5 seconds in the ticket office’s connection, 45 in the office’s, and about 20 in `clima`, except for one of 90 after packet 26.

With those gaps, depending on the silence you chose:

| Silence | Flows | What it separates |
| --- | --- | --- |
| Between 5 and 19 s | 18 | Each `clima` reading is on its own, and the office is split in two |
| Between 21 and 45 s | 12 | `clima` is in two and the office is split in two |
| Between 46 and 90 s | 10 | Only `clima`’s long gap shows |
| 91 s or more | 9 | Nothing: each group is a single line |

With exactly 20 seconds, or less than 5, you get other numbers, and they’re valid too: `check.sh` uses the one you wrote. A possible reason for 60: `clima` sends every 20 seconds, so a gap of more than a minute already means several missing readings and it’s worth noticing.

The list with 60 seconds:

```text
inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
2026-11-04T13:20:00.000Z,2026-11-04T13:21:00.006Z,10.8.1.21,49200,10.8.2.10,9125,udp,4,204
2026-11-04T13:20:02.100Z,2026-11-04T13:20:02.100Z,10.8.1.11,33517,10.8.2.53,53,udp,1,72
2026-11-04T13:20:02.104Z,2026-11-04T13:20:02.104Z,10.8.2.53,53,10.8.1.11,33517,udp,1,88
2026-11-04T13:20:02.110Z,2026-11-04T13:20:09.409Z,10.8.1.11,50112,10.8.2.10,8443,tcp,7,3668
2026-11-04T13:20:02.112Z,2026-11-04T13:20:09.408Z,10.8.2.10,8443,10.8.1.11,50112,tcp,5,388
2026-11-04T13:20:03.200Z,2026-11-04T13:20:48.373Z,10.8.1.12,41830,10.8.2.10,8443,tcp,4,383
2026-11-04T13:20:03.260Z,2026-11-04T13:20:48.371Z,10.8.2.10,8443,10.8.1.12,41830,tcp,2,1644
2026-11-04T13:20:47.900Z,2026-11-04T13:20:47.900Z,10.8.1.12,40211,10.8.2.53,53,udp,1,72
2026-11-04T13:20:47.903Z,2026-11-04T13:20:47.903Z,10.8.2.53,53,10.8.1.12,40211,udp,1,88
2026-11-04T13:22:30.010Z,2026-11-04T13:23:30.009Z,10.8.1.21,49200,10.8.2.10,9125,udp,4,213
```

In every case they add up to **30 packets and 6,820 bytes**.

The most common mistakes:

- **Joining the two directions.** You get half the lines and the bytes of both directions mixed together.
- **Adding up the data column.** The ticket office’s outbound flow would give 3,296 instead of 3,668.
- **Joining everything from the office.** Its DNS queries leave from another port, go to another host and are UDP.

## 3. Compare with a script

- The line that decides is `if flujo is None or p["momento"] - flujo["fin"] > silencio`. It opens a flow if there wasn’t one or if more time than chosen went by. The `>` is the “more than”: a gap of exactly that time doesn’t cut.
- With 10, 30, 60 and 120 seconds there are 18, 12, 10 and 9 flows. The 30 packets and the 6,820 bytes don’t change.
- **Three questions the summary no longer answers**, among many: which name the ticket office and the office looked up in DNS, how big each packet of the upload was and whether the office’s connection was opened within the capture.
- Packet 27 carries the word `reinicio` (restart): `clima` reports that it restarted, and that’s a possible explanation for the 90-second gap. In the summary all that’s left is that there was a break.

**What this doesn’t show:** that your silence is the best one. `check.sh` checks the count, not the reason.

## 4. The same packets, counted by Zeek

There are **six** lines:

| Zeek’s line | Flows with 60 seconds that it joins |
| --- | --- |
| The ticket office to DNS | The query and the response |
| The ticket office to the visitor log | Out: 7 packets and 3,668 bytes. Back: 5 and 388 |
| The office to DNS | The query and the response |
| `clima`, 13:20:00 | Outbound only: 4 and 204. `resp_pkts` is 0 |
| `clima`, 13:22:30 | Outbound only: 4 and 213. `resp_pkts` is 0 |
| The office to the visitor log | Out: 4 and 383. Back: 2 and 1,644 |

They aren’t in order of start. In this file the office, which started before others, came last. Zeek writes each line when it considers the exchange finished.

**The differences:**

- **Ten against six: the tool.** There are four conversations with traffic both ways, which we count twice and Zeek once. 10 − 4 = 6.
- **The ticket office ends one millisecond earlier: the tool.** `ts` plus `duration` is 02.110 + 7.298 = 09.408, and your outbound flow ends at 09.409. That’s the final `ACK`, which `duration` leaves out in a normal close. It is counted in the 7 packets.
- **`clima` in two lines: the silence.** Zeek uses 1 minute for UDP. With 60 seconds it matches. If you chose more than 90 you have a single line, of 8 packets and 417 bytes: 204 + 213.
- **`clima`, if you chose less than 20: the silence.** You have eight flows, one per reading, where Zeek has two lines, because its gaps of about 20 seconds exceed your silence and not Zeek’s.
- **The office, if you chose less than 46: the silence.** You have four flows where Zeek has one line, because for TCP it waits 5 minutes.

**`OTH`** means that Zeek didn’t see the `SYN`. The opening is missing: the connection was already open when the capture started. “Start” is the time of the first packet **seen**, not the beginning of the connection.

A Zeek line also loses something ours keeps: the times of each direction separately.

**What this doesn’t show:** that Zeek always matches our count. You checked it with thirty packets and no losses.

## 5. Two series with no reply

| | `origen` | `destino` | `puerto_destino` | `puerto_origen` |
| --- | --- | --- | --- | --- |
| Series 1 | **12** | 1 | **1** | 24 |
| Series 2 | **1** | 1 | **24** | 24 |

- **What tells them apart** is `origen` and `puerto_destino`. What doesn’t is `puerto_origen`, which changes on every line of both, nor the packets, the bytes or the times, which are similar.
- **Series 1.** It proves that twelve hosts tried to reach port 8443 on the visitor log and the sensor saw no replies. Still standing are that the visitor log is off or that a filter drops that port, among others. What separates them is looking on the visitor log itself at whether it’s on and whether something is serving 8443.
- **Series 2.** It proves that `10.8.1.37` tried to reach 24 ports on the visitor log, with no replies in sight. Still standing are a planned inventory and a program exploring without permission. What separates them is knowing whose that host is, which program opened the connections and whether anyone asked for that task.
- Series 2 doesn’t prove that that host caused the failure in series 1. They share the time and the server, and that’s enough to investigate them together, not to join them in one sentence. In fact, 8443 isn’t among its 24 ports.

**Round 3:**

| | Answer | What decides it |
| --- | --- | --- |
| A | `uno-a-equipos sin` (one-to-hosts without) | 1 source, 13 destinations, 1 destination port |
| B | `uno-a-puertos con` (one-to-ports with) | 1 source, 1 destination, 14 ports, and 14 lines coming back |
| C | `muchos-a-uno sin` (many-to-one without) | 9 sources, 1 destination, 1 port |
| D | `uno-a-equipos sin` (one-to-hosts without) | 1 source, 15 destinations, 1 port |

In the other rounds the series change. If `check.sh` says “Series: todo coincide” (everything matches), your decision is correct.

**With lines coming back** you know that something returned for each attempt, so the path works in both directions. You still don’t know whether it was an acceptance or a rejection: this format doesn’t keep the flags. A single 40-byte packet is compatible with an `RST`, and to confirm it you have to see the capture.

## 6. The balloon workshop

**Verdict:**

1. **Wrong.** Those are **source** ports, a new one per connection. The destination port is always 8443 (lines 1, 3 and 4).
2. **It holds.** Line 1: 6,180,300 bytes in 37 seconds. It says “packets” and not “file”.
3. **Evidence is missing.** The size doesn’t say what was sent or whether it was saved. The server knows that.
4. **Wrong.** Zeek joins both directions. Its four numbers are those of lines 1 and 2.
5. **Wrong.** 02:10 UTC is 23:10 on **11** November at the workshop. Whether it was closed at that time is another piece of data, which the table doesn’t have.
6. **It holds.** There are three attempts, lines 3, 4 and 5, and none has anything coming back. C helps: the sensor didn’t drop packets. It’s a sentence about what the sensor saw.
7. **Evidence is missing.** A new filter would give the same table. And if it were off, you still wouldn’t know that it was “someone”.

**Lines 6 and 7** show that, at 02:15:10, a host on the same network reached another server on the same port and got a reply. The network between the two zones was working for that pair. That makes a general failure of the router less likely. It doesn’t rule out a filter that affects only `10.6.2.30`.

**The first two pieces of data**, for example:

- Whether `10.6.2.30` is on and something is serving 8443, looking on the server itself. If not, you look for why it stopped. If so, you look at the path.
- Whether any filter rule changed between 02:10:41 and 02:12:30. If it did, you review that rule. If not, that leaves the server.

It’s also fine to ask for the server’s log, which additionally answers point 3.

**Instead of 7**, for example: “Between 02:12:30 and 02:14:33 UTC, three attempts from two hosts to `10.6.2.30:8443` got no reply in the sensor’s sight. We don’t know the cause”.

The most tempting one is 7: the failure starts right after a large upload, and you put the story together. The table says in what order things happened, not that one caused the other.
