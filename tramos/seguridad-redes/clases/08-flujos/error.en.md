---
original: 7c92885b4a27
---
# The butterfly house report

Fictional case. Someone prepared this report with the files from your practice: the 13:20 capture, Zeek’s `conn.log` and the two series from 13:40. It’s tidy and sounds confident. **Three of the nine statements are wrong:** the evidence contradicts them or isn’t enough to support them.

For each statement, decide whether it holds. For each one you mark as wrong, write **the evidence that refutes it** (a packet number, a line or a field) and **the smallest test** that would settle it: what you’d look at and what you expect to see. For the others, write what supports them.

> **What happened on the network on 4 November**
>
> 1. In the 13:20 capture, the ticket office sent the visitor log 3,668 bytes in IP packets and received 388.
> 2. The capture gives ten flows with 60 seconds of silence and nine with 120, and in both cases adds up to 30 packets.
> 3. Zeek wrote six lines for what our summary counts as ten, and neither of the two lost packets.
> 4. The office opened its connection with the visitor log at 13:20:03.200.
> 5. The readings from `clima` aren’t arriving, because nobody answers it.
> 6. In both series, `puerto_origen` changes on every line, so it’s no use for telling them apart.
> 7. `10.8.1.37` tried to reach 24 ports on the visitor log, and the lines show no reply.
> 8. The twelve hosts in series 1 got no reply because the visitor log was off.
> 9. To know whether what `10.8.1.37` did was planned you need a piece of data that flows don’t carry.

With this report someone is going to decide which host to review first.
