---
original: 8dc88d6a1acb
---
# How long to wait

## Neither too little nor too much

If the timeout is shorter than the round trip, the `estudio` resends segments that had already arrived. If it’s very long, a single lost segment leaves the transfer standing still. A fixed number is no use: 100 ms is an eternity inside a house and too little to reach another continent.

That’s why each connection calculates its own, from what it measures. It’s called the **RTO** (retransmission timeout), and the calculation is in RFC 6298.

## The calculation

It needs two values, updated with each measurement of the round trip:

- **SRTT** (smoothed round-trip time): an average that moves little by little.
- **RTTVAR** (round-trip time variation): how far the measurements stray from that average.

The timeout is the average plus a margin: **RTO = SRTT + 4 × RTTVAR**. If the network is steady, the margin shrinks. If it jumps around, it grows.

**First measurement, 100 ms.** With a single value, SRTT is the measurement and RTTVAR, half of it:

- SRTT = 100; RTTVAR = 100 / 2 = 50
- RTO = 100 + 4 × 50 = **300 ms**

**Second measurement, 180 ms.** First RTTVAR, which uses the **previous** SRTT. Then SRTT:

- RTTVAR = 3/4 × 50 + 1/4 × |100 − 180| = 37.5 + 20 = 57.5
- SRTT = 7/8 × 100 + 1/8 × 180 = 87.5 + 22.5 = 110
- RTO = 110 + 4 × 57.5 = **340 ms**

**Third measurement, 110 ms.** Complete it yourself. Before doing the sum, decide whether the RTO will go up or down, and why:

- RTTVAR = 3/4 × 57.5 + 1/4 × |____ − 110| = ____
- SRTT = 7/8 × 110 + 1/8 × 110 = ____
- RTO = ____

You’ll check it in the practice, with `ritmo.py espera 100 180 110`.

## The floor changes the result

The calculation isn’t the end. RFC 6298 says that, if it gives less than one second, the timeout **SHOULD** be raised to **one second**. It prefers waiting too long to filling the network with copies.

Linux chose another number: **200 ms**. It’s in its documentation, under `tcp_rto_min_us`. But look at where it applies it. In the code, the floor goes on the **margin**, not on the total: the margin never drops below 200 ms, and the average is added to that.

| Measurements | SRTT + 4 × RTTVAR | With the RFC’s floor | With Linux’s floor |
| --- | --- | --- | --- |
| 100 | 300 | 1000 | 300 |
| 100 and 180 | 340 | 1000 | 340 |
| many of 150, always the same | almost 150 | 1000 | 150 + 200 = 350 |
| 700 | 2100 | 2100 | 2100 |

The last row is that of a very long link, such as one by satellite: the sum goes over one second and the floor no longer counts.

The table uses the RFC’s formula with the two floors. The kernel updates its margin differently when the measurements go down, so on a Linux machine you may see a slightly different number. What you won’t see, unless the configuration is changed, is an RTO below 200 ms.

## If it fails again, double it

When the timeout expires:

1. **The oldest unacknowledged segment** is sent again, not all of them.
2. The timeout **doubles**. If it was 1 second, the next is 2 and the one after, 4. If nobody answers, insisting faster doesn’t help.
3. The clock starts again.

Three details that explain odd numbers in a capture:

- **The clock restarts with each acknowledgment of new data.** If the last segment is lost, the timeout runs from the last acknowledgment, not from when that segment was sent.
- **What was sent twice isn’t measured.** If the acknowledgment arrives, there’s no knowing which of the two copies it answers. It can be known if the segments carry a timestamp.
- **The timeout can have a ceiling.** The RFC accepts one, if it’s 60 seconds or more. In Linux it’s 120.

## Linux doesn’t always wait for the RTO

Two additions make you see a retransmission **earlier** in a Linux capture:

- If something is left unacknowledged, it sends a probe after about **two round trips**, to provoke an answer. The option is called `tcp_early_retrans` and it’s on by default. With a single segment in flight it adds 200 ms.
- The receiver can add to each acknowledgment which separate segments it already has. This is called **SACK**. With it, Linux considers a segment lost if another one sent quite a bit later has already arrived. It looks at time, not only at the number of duplicates.

The rules in this class are the basis that those additions speed up. To know what happened in a capture, look at what had arrived just before the retransmission.

> **Source:** the calculation, the floor, the ceiling, the doubling and the clock, from §§2, 3 and 5 of [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html). The 200 ms, the probe and the detection by time, from `tcp_rto_min_us`, `tcp_early_retrans` and `tcp_recovery` in the [kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). That the floor goes on the margin, from `tcp_rtt_estimator` in [tcp_input.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_input.c); the ceiling, from `TCP_RTO_MAX` in [tcp.h](https://github.com/torvalds/linux/blob/v6.12/include/net/tcp.h), and the timing of the probe, from `tcp_schedule_loss_probe` in [tcp_output.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_output.c), version 6.12. SACK, from [§5.2 of Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html). Link only. The examples are our own.
