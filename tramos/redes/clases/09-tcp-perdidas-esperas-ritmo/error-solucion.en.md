---
original: a021886f07e5
---
# Solution: the report for the film club

The wrong ones are **3**, **5** and **7**. The tests with `ritmo.py` were run, in `labs/09-tcp-perdidas`. They calculate with rules: they show what the rules say, not a network.

## The three wrong ones

**3. It isn’t enough for there to be segments behind: there have to be three.** Five are sent after 3; after 6, only 7 and 8. Two duplicate ACKs arrive and the classic rule asks for three. (Linux could resend earlier, but the report speaks of the classic rules.) **Evidence:** the drawing of the eight segments, counting what provokes each `ack`. **Smallest test:** `python3 ritmo.py medir 8 pierde=3` gives 60 ms and `python3 ritmo.py medir 8 pierde=6`, 1060. **What was needed:** counting how many are left behind, instead of looking at whether it’s “in the middle.”

**5. Linux’s floor goes on the margin, not on the total.** If the measurements don’t change, RTTVAR shrinks, but the margin isn’t allowed below 200 ms. The RTO stays at 150 + 200 = 350 ms. **Evidence:** the calculation in reading 2, and the code it cites. With an RTO of 200 and a round trip of 150, a delay of 50 ms would already cause an unnecessary resend. **Smallest test:** `python3 ritmo.py rto 150 150 150 150` ends at 350.00 in the Linux column. **What was needed:** asking which number the minimum is applied to.

**7. The count of resends is right; the conclusion isn’t.** It’s true that about 2% more is sent. What makes the transfer longer is that each loss shrinks the congestion window, and with fewer segments in flight more round trips are needed. **Evidence:** the recording goes from 960 ms to about 4800: five times as long, not 2%. **Smallest test:** `python3 ritmo.py medir 2000` gives 960, and `python3 ritmo.py medir 2000 perdida=2 semillas=100`, 4810 for the median and 3480 for the smallest. **What was needed:** separating how much more is sent from how long it takes.

## The correct ones that look like them

- **1** is correct: `ack 9` says that everything up to 8 arrived. The other two may have been lost, or the receiver may have covered several with a single one. It doesn’t matter.
- **2** is correct: 60 ms instead of 40. It looks like 3, and the difference is how many are left behind.
- **4** is correct: 400 + 4 × 200 = 1200, which is over the RFC’s second, and the margin, 800, is over Linux’s 200 ms. `ritmo.py rto 400` shows it. It looks like 5: here the floors don’t act.
- **6** is correct: it’s two round trips, and the 4 segments already fit together. `ritmo.py medir 4 rtt=220 ventana=1000` gives 440 too.
- **8** is correct: the acknowledgment may have been lost, or be late. That doesn’t happen in the simulator, but the statement speaks of a capture. It proves that the acknowledgment didn’t arrive in time, nothing more. A capture on the other side is needed.
- **9** is correct: the timeout doubles. `ritmo.py seguir 8 pierde=8,9` shows one of 1000 ms and then another of 2000.

Shortcuts don’t work here. The pairs 2 and 3, and 4 and 5, have one wrong each, but 7 has no pair, and 6 and 8 are correct even though they sound like excuses.
