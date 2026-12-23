---
original: 2d4ad49ad2e5
---
# Solution: the following week’s report

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. The way out and the way back are delivered separately.** **Evidence:** packet 3 is addressed to `:6a`. **Minimal test:** read its “To” column. That a response came back shows that the request got outside, so something passed it on after `:6a`. It may have passed it to `:01`, and that doesn’t change who `mesa` sent it to. **What was needed:** looking at who each frame goes to, without deducing it from the other one. This is the one that matters most: “there was a response, so it works fine” reassures precisely when there’s a host in the middle.

**6. `respaldo` is on the list for that.** **Evidence:** `:03` is the backup router, which also advertises, and the prefix is the expected one. **Minimal test:** look for `:03` on the list and for port 9 in `anuncios solo desde: 1, 9`. The filter did what it had to do. **What was needed:** comparing with the list, not with the idea that there’s only one router.

**8. A packet doesn’t carry the intention.** **Evidence:** in the practice, an old machine with the address set by hand answered for `planos` without anyone intending it. **Minimal test:** that case is enough, because the statement says it can’t happen. A home router that comes from the factory with the same address would do the same. It may have been on purpose; packet 2 doesn’t show it. **What was needed:** separating what happened from why it happened.

## The correct ones that look like them

- **1** is correct: it compares the pair in the packet with the one on the list.
- **2** is correct: if the card had been replaced, `:01` wouldn’t appear again. It doesn’t say what `:6a` is; it only rules out one explanation.
- **4** is correct. It looks like 6, because it talks about the same filter: it looks at offers and advertisements, and an ARP reply is neither.
- **5** is correct: 5 is already isolated, and two isolated ports don’t talk to each other. `:6a` would still reach the ones that aren’t isolated, such as the router.
- **7** is correct: those are the three things to compare in an offer.
- **9** is correct. It looks like 8, but it stays with what the packets show.
