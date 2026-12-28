---
original: 12824307bdd7
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** go straight to part 4 and look at the connections that pile up and the notice.
-->

## 1. The gaps

| Gap | Value | Calculation |
| --- | --- | --- |
| a | `1461` | The next byte `pases` is missing is still 1461, even though others arrived after it |
| b | `6461` | With the repeated segment it has everything: 1 + 4 × 1460 + 620 = 6461 |
| c | `6461:6551` | It carries on where the batch ended: 6461 + 90 = 6551 |
| d | `6552` | 6551 plus one, because the FIN takes up one number |

**The second segment of the batch was missing,** `1461:2921` (line 7). The first `ack 1461` (line 11) says that segment 1 arrived. The three duplicates (12, 13 and 14) were sent because the other three arrived, those on lines 8, 9 and 10. On the third duplicate, `boleteria` sends the missing one again (15).

**Objective 1 is “achieved”** with the four exact values and the segment, each with its calculation.

## 2. The delay

The 3.432 seconds, without skipping anything:

| Stretch | Lines | Seconds |
| --- | --- | --- |
| IPv6 attempt | 1 to 3 | 0.091 |
| Opening over IPv4 | 3 to 5 | 0.090 |
| Batch: round trip that was needed anyway | 5 to 11 | 0.091 |
| **Batch: what the repetition added** | 11 to 16 | **0.091** |
| **Waiting for `pases` to save** | 16 to 17 | **2.100** |
| `boleteria` prepares the close | 17 to 19 | 0.007 |
| **Close: what the repetitions added** | 19 to 21 | **0.870** |
| Close: round trip that was needed anyway, and reply | 21 to 23 | 0.092 |
| Total | | 3.432 |

- **With no repetitions at all:** 3.432 − 0.091 − 0.870 = **2.471**.
- **If `pases` saved instantly:** 3.432 − 2.100 = **1.332**.

The two waits of the close are 0.290 (90 + 200 of margin) and twice that, 0.580.

**Why the 2.1 seconds are not the network's.** Line 16 confirms that the whole batch arrived. That alone is not enough: if `pases` had replied right away and the reply had been lost, `boleteria` would see the same silence. What decides it is the log from `pases`: between “batch complete” and “reply handed to the system”, 42.418 − 40.318 = 2.100 seconds went by **inside** that machine. It does not matter that its clock does not match the one in the capture, because the two times subtracted are from the same clock.

**Objective 2 is “achieved”** with the five numbers, within 0.01 of these, and a reason that uses the log from `pases`.

## 3. The report

| | Verdict | Why |
| --- | --- | --- |
| 1 | False | Line 2 is a refusal that came back over IPv6 in 90 ms: the way there and the way back both work. What is missing is someone to serve. `ss` shows that `pases` listens on `0.0.0.0:7070`, which is IPv4 only |
| 2 | False | With no repetitions it would be 2.471 seconds. The largest part, 2.100, belongs to `pases` |
| 3 | Holds up | 0.870 against 0.091 is about nine and a half times. In the batch, three later segments caused three duplicate acknowledgments and the repetition went out right away. In the close there was nothing behind: it had to wait for the timeout, twice |
| 4 | Cannot be known | Twice, the acknowledgment did not arrive. The close may have been lost on the way there, or it may have arrived and what `pases` answered was lost. On `boleteria` it looks the same. A capture on `pases` decides it: how many times `6461:6551` came in |
| 5 | False | `boleteria` sent its FIN (26) and `pases` acknowledged it (28). `CLOSE-WAIT` on `pases` says that the other side has already closed and that the program on **that** machine still has to close |
| 6 | Holds up | Line 27 comes from `molinete` itself and says that nobody is on UDP port 7171. There are no filters in between that could have sent it instead |

Statement 4 is not like the loss in the batch. There, we do know that segment 2 had not arrived when the duplicate acknowledgments were sent: `pases` was asking for it.

The log from `boleteria` saying “notice sent” does not contradict statement 6. Sent means that its system accepted it. The program did not find out about line 27.

**Objective 3 is “achieved”** with the six verdicts and their reasons.

## 4. The fixes

| Problem | These work, for example | What is seen afterwards |
| --- | --- | --- |
| The IPv6 attempt | On `pases`, have the program listen on `[::]:7070` as well | Line 2 becomes `[S.]` and the load continues over IPv6. `ss` shows the new `LISTEN` |
| | On `boleteria`, have this load go straight to IPv4. The IPv6 path is lost | Lines 1 and 2 disappear |
| The connections that pile up | On `pases`, have the program close the connection when the other side has finished, also if something fails | An `[F.]` from `pases` to `boleteria`. No `CLOSE-WAIT` that stays. On `boleteria`, a `TIME-WAIT` that goes away on its own |
| The notice | On `molinete`, start the program that listens on UDP 7171. If it listens on another port, correct it on `boleteria` | Line 27 does not appear, and `ss -lun` on `molinete` shows the port. If it also replies, `boleteria` knows |

These do not work:

- **Restarting `pases`.** It clears today's `CLOSE-WAIT` entries and tomorrow they start piling up again.
- **Having `boleteria` close “better”.** It already closed.
- **Changing the link.** It may remove the 0.961 seconds of repetitions. It fixes none of these three problems.
- **Having `boleteria` send the notice three times.** Three arrive and three are refused.

Line 27 not appearing is different from what is seen today, and here that is enough. It does not prove that the program used the notice: UDP does not acknowledge anything. That is why it is a good idea for `molinete` to reply.

**Objective 4 is “achieved”** with the three fixes on the right machine and an observation for each.<!-- con-niveles  In the essential version there are two: the one for the IPv6 attempt does not count.-->

## 5. What to do next

- **<!-- con-niveles The objectives of your version--><!-- sin-niveles -->All four objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete.<!-- con-niveles  That is all four in the full version, and objective 4, with two fixes, in the essential one.--> Keep your work.
- **One of them “not yet”:** fix that part and compare it again. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** ask it for the line and do the subtraction or the addition yourself.

> **Source:** the case, the capture and the calculations are our own; a standalone program checked that the subtractions match the capture. It was not taken on any network. What `CLOSE-WAIT` means, from §3.3.2 of [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html); the port unreachable notice, from [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html). Linked only.
