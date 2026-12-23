---
original: 4bd9fca698fb
---
# Solution: the guide for the new shop

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. What the MAC doesn’t cover can be changed.** The MAC is calculated over the body. If the number is outside, changing it doesn’t touch any of the bytes that went into the calculation. **Evidence:** in `avisos.py`, `calcular` receives the body and nothing else. **Smallest test:** copy an accepted notice, leave the body and the MAC the same, and send it with another number next to it. The MAC passes and the bakehouse takes it for new. **What was needed:** asking which bytes go into the calculation. With the number inside, the second half of the sentence would be true.

**5. The time stops old copies, not quick ones.** Within the five minutes, the same copy passes every time. **Evidence:** in the practice, with only the time step, the 101 copied a minute later was still marked. **Smallest test:** a notice with time 9:00 and its exact copy at 9:01, on a receiver that looks only at the time. Both are accepted and the baking is done twice. **What was needed:** looking for a copy that meets the rule. A smaller margin makes the gap smaller and doesn’t close it.

**8. As long as the copied key is accepted, whoever copied it can send notices.** **Evidence:** the old key can be used to calculate, not only to verify, and the receiver still accepts it. **Smallest test:** with both keys accepted, a new notice, with the right number and time, calculated with the old one. It passes. **What was needed:** separating two situations. In a planned change, when nobody copied the key, accepting both for a while is fine. With a suspicion, you stop accepting the old one now, and find another way for the notices to arrive in the meantime.

## The correct ones that look like them

- **1** is the list of those who have the key. It doesn’t say which one it was, and that’s why it’s correct.
- **3** is correct: the number and the time are different, so the bytes are different and so is the MAC. Two notices asking for the same thing aren’t the same notice.
- **4** is correct: tidying up changes the bytes. It says “may” because a notice that already arrived tidied that way would pass.
- **6** looks like 5 because both are about the list. Writing down a number that wasn’t verified lets anyone block real notices.
- **7** is correct. Both comparisons give the same answer, and the tests in the practice look only at the answer. What changes is how much the time taken can reveal. That a test doesn’t notice doesn’t mean it makes no difference.
- **9** is correct: the MAC protects what was written, not that it was what was needed.

Choosing “one wrong per topic” isn’t enough. 1 and 8 are about the key, and 5 and 6, about the numbers; but 3, 7 and 9 have no wrong one next to them.
