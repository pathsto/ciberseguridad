---
original: d422743aaf14
---
# How much to send without waiting

## Two windows, two limits

If the `cabina` sent one segment and waited for its acknowledgment before the next, the 2000 of the recording would cost 2000 round trips. That’s why TCP allows several **in flight**: sent and not acknowledged. How many? The smaller of two numbers:

| | Receive window | Congestion window (cwnd) |
| --- | --- | --- |
| Who sets it | The receiver, which announces it in each acknowledgment | The sender, which doesn’t announce it |
| What it protects | The receiver’s memory | The network in between |
| Where it comes from | The free space it has left | An estimate: up if everything arrives, down if something is lost |
| Can you see it in a capture? | Yes, it’s a header field. It’s in bytes and is usually scaled down by a factor agreed on when opening | No. You work it out, or ask the system that is sending |

If the receiver announces 4 and the congestion window is 30, there are 4 in flight. Improving the network changes nothing: you have to look at why the receiver announces so little.

## How the congestion window moves

At the start, the `cabina` doesn’t know how much the network can take. So it tries:

1. **Slow start.** Linux starts with 10 segments and adds one for each acknowledged segment. In each round trip, the window doubles: 10, 20, 40.
2. **A loss is taken as a sign of a full network.** If other segments keep arriving and the loss was detected through the acknowledgments, the window drops to half of what was in flight, and from there goes up by one per round trip.
3. **If the timeout expired**, the sign is worse: the window goes back to **one segment** and grows again from there.

This is the classic version, the one in RFC 5681. Linux uses CUBIC by default, which drops to about 70% instead of half and goes up in another way. The idea is the same: **a loss is paid for twice**, once when resending and again when going on more slowly.

## Delay or loss: which weighs more

**Delay** is charged once per round trip. To know how much it costs, count round trips. The sheet uses two: one to open and another for the data. The recording uses many more.

**Loss** is charged only when it hits, and then it depends on where it fell:

- In a short transfer it almost never hits. If it does, there may well not be three segments behind it. With the classic rules, the price is a whole timeout. Linux usually pays less, but it waits too.
- In a long transfer it always hits. Almost all losses are repaired quickly, but each one shrinks the window, and with a small window more round trips are needed.

So which weighs more? **There’s no answer for every case.** It depends on the size, on the two windows and on the numbers. That’s why in the practice you’ll predict and measure four combinations, and then change a single thing.

## What the simulator leaves out

`ritmo.py` applies these rules in a simpler world than any network:

- the round trip is always the same, and the link has no speed limit;
- only segments with data are lost, by draw. In a network, losses usually come together, when a queue fills up;
- nothing arrives out of order and the receiver acknowledges each segment at once. In a network it usually answers every two, so in a capture you’ll see fewer acknowledgments;
- it has no SACK, detection by time or CUBIC: it resends after three duplicates or when the timeout expires, never earlier.

It’s good for comparing one case with another and understanding why. It’s no good for saying how long your download will take. Above all, the speed of the link is missing: a large file over a slow link takes time even without delay or loss.

## Decide for yourself

A fictional real estate agency sends, over the same link, queries of three segments and, at night, a backup of thousands. The round trip is long and nothing is lost. It’s offered three things: a link with fewer losses, a shorter one and a receiver with more memory. Before the check, think about what each one changes for the query and for the backup.

## To take with you

- `ack 4` says that everything up to 3 arrived. In the classic rules, three duplicates trigger an immediate resend; without them, you have to wait for the timeout. Linux may resend earlier, after one or two.
- The RTO is the average plus a margin, with a floor. The RFC asks for one second in total; Linux, for 200 ms of margin. With each failure it doubles.
- In flight there is, at most, the smaller of the two limits: what the receiver announces and what the sender allows itself.
- Delay is paid per round trip. Loss, according to where it falls and how much it shrinks the window.

> **Source:** the two windows, slow start and the two ways of going down, from §§3.1 and 3.2 of [RFC 5681](https://www.rfc-editor.org/rfc/rfc5681.html) and from [§6.3 of Computer Networks: A Systems Approach](https://book.systemsapproach.org/congestion/tcpcc.html), which also explains CUBIC. That a network usually acknowledges every two segments, from §4.2 of the same RFC. The window the receiver announces and its factor, from [§5.2 of the book](https://book.systemsapproach.org/e2e/tcp.html), and why the size of the transfer changes what weighs more, from [§1.5](https://book.systemsapproach.org/foundation/performance.html). The 10 segments, from `TCP_INIT_CWND` in [tcp.h](https://github.com/torvalds/linux/blob/v6.12/include/net/tcp.h); CUBIC’s decrease, 717/1024, from [tcp_cubic.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_cubic.c), version 6.12. Link only. The cases and the simulator are our own.
