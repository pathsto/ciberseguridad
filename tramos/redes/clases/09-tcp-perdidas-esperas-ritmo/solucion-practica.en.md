---
original: b46f35ff0bf6
---
# A reference solution

The results from `ritmo.py` were run. **The lab in part 5 was not run on a virtual machine:** what it says about Linux comes from the documentation and the code. If your output says something else, yours is what counts: write it down and look for the cause.

## 1. The timeout in the sources

| Rule | What it says | Word |
| --- | --- | --- |
| 2.2 | With the first measurement, SRTT is that measurement and RTTVAR, half of it. RTO = SRTT + the larger of G, the precision of the clock, and 4 × RTTVAR | *MUST* |
| 2.3 | With each later measurement RTTVAR is updated and then SRTT | *MUST*; the weights 1/8 and 1/4, *SHOULD* |
| 2.4 | If it gives less than one second, it’s raised to one second | *SHOULD* |
| 5.3 | With each acknowledgment of new data, the clock starts again | Neither: it’s part of the recommended algorithm |
| 5.4 | When the timeout expires, the oldest unacknowledged segment is resent | Neither |
| 5.5 | The timeout doubles | *MUST* |

**The order in 2.3.** RTTVAR measures how far the new measurement strayed from what was expected, and what was expected is the previous SRTT. If SRTT is updated first, the average has already moved towards the measurement and the difference comes out smaller: the margin would fall short.

**The kernel.** `tcp_rto_min_us` is 200000, in microseconds: 200 ms. `tcp_early_retrans` is 3: it turns on the probe that is sent before the RTO. The first one departs from rule 2.4, which says *SHOULD*: it’s a strong recommendation, not an obligation, and the RFC itself admits that a smaller floor might turn out to be acceptable.

## 2. The timeouts, by hand

| Measurement | RTTVAR | SRTT | SRTT + 4 × RTTVAR | The RFC’s RTO | With Linux’s floor |
| --- | --- | --- | --- | --- | --- |
| 200 | 100 | 200 | 600 | 1000 | 600 |
| 120 | 75 + 20 = 95 | 175 + 15 = 190 | 570 | 1000 | 570 |
| 360 | 71.25 + 42.5 = 113.75 | 166.25 + 45 = 211.25 | 666.25 | 1000 | 666.25 |

In the third, the difference is |190 − 360| = 170. In all three the margin is over 200 ms, so Linux’s floor doesn’t act.

**700 and 700:** 2100 and then 700 + 4 × 262.5 = **1750**. It goes down, because the second measurement didn’t stray from the average and the margin shrinks. Both floors give the same: the sum is already above them.

**The one in the reading:** RTTVAR = 43.125; SRTT = 110; SRTT + 4 × RTTVAR = 282.5. It goes down, because the measurement matches the average. With the RFC it’s 1000 ms. With Linux’s floor, 110 + 200 = 310.

## 3. Eight segments, one loss

| | Lost | How the sender finds out | Time |
| --- | --- | --- | --- |
| a | none | — | 40 + 40 = 80 ms |
| b | 3 | Five duplicates of `ack 3`; it acts on the third | 40 + 40 + 40 = 120 ms |
| c | 5 | Three duplicates of `ack 5`: because of 6, 7 and 8 | 120 ms |
| d | 6 | Two duplicates aren’t enough: the timeout expires | 40 + 40 + 1000 + 40 = 1120 ms |
| e | 8 | No duplicates: the timeout expires | 1120 ms |

**Between `c` and `d`:** three segments are sent after 5 and two after 6. With the classic rule, three have to arrive.

**The change.** `e` with `minimo=linux` gives 360 ms: the timeout is 40 + 200 = 240. On a real Linux, `d` wouldn’t wait for the RTO: two later segments have already arrived, so it resends after a short margin. This comes from its code, not from a run.

The round changes every time: `check.sh` corrects it.

## 4. Delay or loss?

| | As it is | Delay, 220 ms | Loss, 2% (smallest, median, largest) |
| --- | --- | --- | --- |
| Sheet | 40 | 440 | 40, 40, 1060 |
| Recording, window 44 | 960 | 10560 | 3480, 4810, 8780 |
| Recording, window 1000 | 180 | 1980 | 780, 4430, 8120 |

**The sheet: delay weighs more, almost always.** It’s two round trips, and every transfer pays for them. With loss, 95 of the 100 lost nothing. In 4 the timeout expired, and those took longer than on the slow link. The median hides those cases. Whoever suffers them doesn’t see “a bit slower”: they see that sometimes it gets stuck for a second.

**The recording, with window 44: delay.** It uses 48 round trips, and all of them go from 20 to 220 ms. The loss forces about 40 segments to be resent, and almost all are repaired quickly. What costs is that the window drops again and again, and more round trips are needed.

**The seed.** With `semilla=1` it gives 5820 both times; with `semilla=15`, 4240. Fixing it is good for repeating the same case, comparing it or showing it to someone else. It doesn’t prove that the case is typical: for that you need many.

**With window 1000 it’s the other way round: loss weighs more.** Without losses, the recording fits in 9 round trips, because the congestion window doubles as far as it needs to. It helped the delay a lot. The loss, hardly at all: there the limit wasn’t the receiver but the congestion window, which never gets to grow.

**Both together.** The median gives 48320 ms. Adding the two delays would give about 14400. They multiply: the loss increases the number of round trips and the delay makes each one dearer.

**A possible rule.** “For the sheet what weighs more is delay, as long as most lose nothing and it’s acceptable for one to get stuck. For the recording what weighs more is delay as long as the receive window is what holds it back, and loss when that window is large.” Another wording is fine if it carries a condition that can be checked.

## 5. The same question, closer to a network

**With a virtual machine.** This is what the sources lead you to expect, not an output:

- The RTO should be above the SRTT by 200 ms or more.
- The order for the sheet should be like the one in part 4. The longest wait can be shorter than in the simulator, because of the detection by time, the probe and Linux’s floor.
- If a sheet takes a little over a second, check whether the SYN was lost: `r1` also discards the opening messages. There’s no measurement yet, so the timeout starts at one second (rule 2.1 of RFC 6298).
- In the recording, the window Linux announces grows by itself: you’d expect it to be more like the row for 1000 than the one for 44. If the order doesn’t match, that’s the first thing to look at.
- A segment that `r1` discards is sent **twice** in the capture at the `cabina` and is there **once** in the one at the `videoteca`. If it’s there twice in both, the original got that far, and most likely the resend wasn’t needed.
- If the resend went out after one or two duplicates, that isn’t a mistake: it’s the detection by time from reading 2. With three or more, it looks like the classic rule. With silence, it’s the probe or the RTO.
- You’ll see fewer acknowledgments than segments: the receiver usually answers every two.
- `diff` shouldn’t show anything.

**Without a virtual machine.**

1. Sent twice: 5 (at 20 and at 40 ms, after three duplicates of `ack 5`), 11 (at 40 and at 60, when `ack 11` showed another gap) and 39 (at 100 and at 1120, after a single duplicate and a silence).
2. The silence goes from 120 to 1120: 1000 of the 1140 ms. A single loss near the end costs more than the other two together. With `minimo=linux` the total is 360, because the timeout is 220.
3. It drops to 8 with the first repair and to 1 with the timeout. The listing shows 2, because the next line has already added one acknowledgment.
4. The sheet goes from 440 to 660 ms: it no longer fits in one round trip. The recording, from 10560 to 11000. Both lose time, but the sheet feels it much more: half as much again, against 4%.
5. Inside the machine there’s hardly any delay or loss, so there’s nothing to compare. On Linux, the RTO stays a little above 200 ms even though the SRTT is tiny: that’s the floor.
6. The lost `seq` would be there twice in the capture at the `cabina` and once in the one at the `videoteca`.

## 6. The library’s report

**Point by point.**

1. **Supported.** Between 180 and 1180 nothing happens, and at 1180 segment 3 is sent again. Only one acknowledgment arrived after `ack 2`, and it isn’t a duplicate: with the classic rules, there was nothing to do but wait.
2. **It doesn’t follow.** The backup didn’t resend any segment. That a long transfer has more chances to lose is true in general, but here it was measured and it didn’t happen.
3. **It’s the most likely, not certain.** The library resent because the acknowledgment didn’t reach it. The segment or the acknowledgment may have been lost. A capture at the storage building tells them apart.
4. **Half right.** Fewer losses would fix the slow queries. It changes nothing for the backup.

**The backup.** With `ack 1442` just in, 1471 is sent: there are 30 in flight, from 1442 to 1471. That’s exactly the window the storage building announces. What holds it back is **the receiver**. 9180 / 90 = 102 round trips: one to open and about 100 of 30 segments.

**The query.** 90 for the opening, 90 until the acknowledgments of 1 and 2, 1000 of timeout, which runs from the last acknowledgment, and 90 for the resend: **1270**.

**One change for each complaint.**

| Complaint | Change | What should happen |
| --- | --- | --- |
| Backup | Have the storage building announce a larger window: more memory for the connection or a program that reads faster | With 60, about half. With 300, `ritmo.py` gives 1350 ms. The queries stay the same |
| Queries | Find and fix where the loss happens, or a link with fewer losses | Fewer than 14 slow ones in every 500. The others stay at 180 |

Bringing the storage building closer or shortening the round trip would help both, and it’s also a valid answer. Lowering the timeout’s floor shortens the slow queries without touching the losses, in exchange for more unnecessary resends. It doesn’t touch the backup.

**What would change my mind.** The backup taking the same with a larger window: there would be another limit, such as the speed of the link or the disk. Or a capture at the storage building showing segment 3 twice: acknowledgments would be getting lost, in the other direction.

**What can’t be known from this data.** Where the segment is lost, why nothing was lost at night, why the storage building announces 30, or how fast the link is. The simulator doesn’t take that into account either: in a real network, the backup may hit that limit before getting to 1350 ms.

> **Source:** the rules, from §§2 and 5 of [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html), and Linux’s settings, from the [kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). That the receive window grows by itself, from `tcp_rmem` on the same page. Link only. The rest is our own.
