---
original: 1a2226e5f544
---
# How far it got

## What TCP counts

Fictional case. A neighborhood film club records its talks in the `cabina` (the booth) and stores everything in the `videoteca` (the video library), a machine in another network. For each talk it sends two things: a text sheet, which fits in 4 segments, and the recording, which takes 2000.

Two sentences about TCP, to keep at hand. Before sending data, the two machines open a connection with three messages: SYN, SYN-ACK and ACK. After that, each byte has a **sequence number**, and with those numbers the receiver puts what arrives in order and notices what is missing.

Bytes travel in groups called **segments**: on an ordinary link, up to 1460 bytes of data each. TCP numbers bytes. In this class we number segments, so that the sums fit on paper.

IP can lose a packet and not report it. So how does the `cabina` find out that something didn’t arrive? With two clues: what the `videoteca` acknowledges and how much time goes by without an acknowledgment.

## An acknowledgment speaks for everything before it

In this class, the `videoteca` answers each segment with an **acknowledgment** (ACK). In a network it may cover two segments with a single one, but if something arrives out of order it answers at once.

The acknowledgment doesn’t say “I received this one.” It says **which is the next one it’s missing**: `ack 4` means “I have everything up to 3; I’m missing 4.” That’s why it’s called a **cumulative acknowledgment**.

Two consequences follow:

- **Losing an acknowledgment almost never matters.** If `ack 3` is lost and `ack 4` arrives, the second already says what the first one said.
- **A gap stops the count.** If 3 is missing and 4, 5 and 6 arrive, the `videoteca` keeps them, but goes on answering `ack 3`. It can’t say “I have up to 6,” because it isn’t true.

## A worked case: segment 3 is lost

The `cabina` sends 6 segments and the third is lost. The round trip (round-trip time, RTT) takes 40 ms. This listing was calculated by `ritmo.py`, the program from the practice, with `seguir 6 rtt=40 pierde=3`. It isn’t a capture. It’s trimmed: it shows only times, sends, acknowledgments and notes. The notes are in Spanish: `se pierde en el camino` is “lost on the way,” `repetida` is “duplicate” and `tres confirmaciones repetidas`, “three duplicate ACKs.”

```text
      0.0  > SYN
     40.0  < SYN-ACK
     40.0  > seg 1
     40.0  > seg 2
     40.0  > seg 3       se pierde en el camino
     40.0  > seg 4
     40.0  > seg 5
     40.0  > seg 6
     80.0  < ack 2
     80.0  < ack 3
     80.0  < ack 3       repetida
     80.0  < ack 3       repetida
     80.0  < ack 3       repetida
     80.0  > seg 3       tres confirmaciones repetidas
    120.0  < ack 7
```

Step by step, from the `cabina`:

1. At 80 ms `ack 2` arrives: 1 is there. `ack 3` arrives: so is 2.
2. Three more `ack 3` arrive. Each one was sent because the `videoteca` received **something else**: 4, 5 and 6. They are **duplicate ACKs**.
3. On the third duplicate, the `cabina` sends 3 again, without waiting any longer. This is called **fast retransmit**.
4. Segment 3 fills the gap and the answer jumps to `ack 7`: all six are there. 4, 5 and 6 aren’t sent again.

The loss cost one round trip: 120 ms instead of 80.

**Why three and not one?** Because a duplicate ACK doesn’t prove a loss. If 4 overtook 3 on another path, the `videoteca` also answers `ack 3`, and 3 is about to arrive. Three is a reasonable bet. It isn’t proof. It’s the classic rule, the one in RFC 5681, and the one the simulator uses. Linux may resend earlier, after one or two: you’ll see it in reading 2.

## When there is nobody to tell you

Change a single thing: **6**, the last one, is lost. `ack 2`, `ack 3`, `ack 4`, `ack 5` and `ack 6` arrive. They’re all different. Nothing was sent after 6, so there are no duplicates.

The `cabina` sees silence. It has one tool left: a clock. If a certain time goes by and 6 is still unacknowledged, it sends it again. That limit is the **timeout**, and when it’s reached we say that it expired.

With the classic rule, fast retransmit needs **three segments sent after the lost one** to arrive. That’s why losses at the end, and those of short transfers, usually finish in a timeout.

## What the sender doesn’t know

When the time runs out, the `cabina` knows that the acknowledgment didn’t reach it. It doesn’t know the cause: the segment may have been lost, the acknowledgment may have been lost or either may be late. It sends again anyway, and does no harm: if the segment had already arrived, the `videoteca` recognizes the number and discards the copy.

That protection holds **within one connection**. If the program opens another and sends the request again, to TCP they are new bytes.

> **Source:** the cumulative acknowledgment and the idea of waiting according to the round trip, from [§5.2 of Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html); why three duplicate ACKs and why they aren’t enough with few segments, from [§6.3.3](https://book.systemsapproach.org/congestion/tcpcc.html) of the same book, by Larry Peterson and Bruce Davie, and from §3.2 of [RFC 5681](https://www.rfc-editor.org/rfc/rfc5681.html). When the receiver answers, from its §4.2. Link only. The case, the program and the listing are our own.
