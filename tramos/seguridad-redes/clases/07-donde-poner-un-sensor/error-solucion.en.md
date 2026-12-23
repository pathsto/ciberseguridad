---
original: 24ce68dc0c22
---
# Solution: the notes for whoever takes over

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. You can’t see it because it goes inside the tunnel.** **Evidence:** `despues`, packets 15 and 16: the `SYN` to `romaneo`, port 5432, and the `RST` it replied with. If a reply came back, the attempt got out. **Smallest test:** look in `tunel` for that same time, 14:05:58. There are packets 28 and 29, one going and one coming back between the ends of the tunnel. **What it took:** asking whether the port can be read at that place, besides whether the packet passes.

**5. The time comes from a clock that runs ahead.** **Evidence:** the same `SYN` from `despacho` is at 14:07:21.400 in `equipo` and at 14:05:04.000 in `antes`, and `r1` is the one that gets its time over NTP. That weight is from 14:05:01.200. **Smallest test:** subtract 137.4 seconds from it and compare it with the rejection, at 14:05:58 in `antes`. The weight was almost a minute earlier. **What it took:** not comparing times from two clocks without a packet that joins them. The “UTC” in the note says the zone, not that the clock is right.

**8. A flow has no flags.** **Evidence:** question 1 asks for an `RST`, and the fields of a flow are addresses, ports, protocol, times, packets and bytes. **Smallest test:** summarize by hand packets 22 and 23 of `antes`. Two lines are left, one of 60 bytes and another of 40. They suggest a rejection, but they don’t say so. **What it took:** looking for the smallest record **that answers**, not the smallest one. The part about the weight is true, and that’s why it’s convincing.

## The correct ones that look like them

- **1** is correct: the two from `despues`, 1 and 5, are already in `antes`.
- **2** is correct and looks like 3: both talk about what `tunel` doesn’t let you know. Statement 2 says “with this capture you can’t tell”. Statement 3 turns that gap into “it didn’t happen”. The matching port helps to join the two captures, but for that you need to have `antes`.
- **4** is correct: `equipo` sees only the packets that involve `despacho`. The place explains the gap, so the gap tells you nothing.
- **6** is correct: they’re numbers 7, 9 and 12 in `equipo`. `despues` has them too.
- **7** is correct: the counter speaks of what reached `wan0`. The weights go through the switch.
- **9** is correct: 180 × 25 GB is 4,500 GB, and what’s for the head office is encrypted.
