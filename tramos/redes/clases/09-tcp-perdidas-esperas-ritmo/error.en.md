---
original: ba5daaca495b
---
# The report for the film club

Fictional case. Someone measured with `ritmo.py` the two links the film club is being offered and left this report. Judge it as if it spoke of a network with the classic rules, not with the simulator’s shortcuts. Unless it says otherwise, the round trip is 20 ms, the receive window is 44 segments and the timeout’s floor is the RFC’s. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a run of `ritmo.py`, what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **How the two links behave**
>
> 1. If `ack 9` reaches the `cabina` and it never saw `ack 7` or `ack 8`, it doesn’t have to resend 7 or 8.
> 2. In a transfer of 8 segments, losing 3 costs one more round trip.
> 3. In that same transfer, losing 6 costs the same as losing 3: both are in the middle and there are segments behind them.
> 4. With a first measurement of 400 ms, the RTO is 1200 ms, both with the RFC’s floor and with Linux’s.
> 5. On Linux, if the round trip is always 150 ms, the RTO ends up at 200 ms: it’s the kernel’s minimum.
> 6. On the link with 220 ms and no losses, the 4-segment sheet takes 440 ms, and enlarging the receive window doesn’t improve it.
> 7. On the link that loses 2%, the recording takes about 2% longer: 2 out of every 100 have to be resent.
> 8. If a segment is sent twice in a capture made at the `cabina`, that doesn’t prove that the first one didn’t arrive.
> 9. If a segment is resent because the timeout expired, and that resend is lost too, the next timeout lasts twice as long.

The film club is going to choose the link with this report: whatever you don’t correct, they will believe.
