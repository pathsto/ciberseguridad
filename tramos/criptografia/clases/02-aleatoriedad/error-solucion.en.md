---
original: 86e12851c580
---
# Solution: Ismael’s note

The wrong ones are **4**, **6** and **8**.

## The three wrong ones

**4. Not being guessable doesn’t mean it can’t be copied.** **Evidence:** the link stays written in the email, in the history and in any screenshot. Whoever finds it doesn’t guess anything: they use it. **Smallest test:** a case. A year from now, someone opens an old mailbox where the link was left unused. With an expiry, the page rejects it; without one, it lets them in, with 128 bits or with 1,000. **What it took to notice:** asking what each measure protects against. Size stops whoever is trying values; expiry and single use stop whoever already has it.

**6. The cap is per account, and so was the calculation.** **Evidence:** 10,000 accounts times 100 attempts are a million attempts on codes with a million values. On average, one gets in. The chance of getting into at least one is around 63%, not 1 in 10,000. **Smallest test:** 10,000 × 100 ÷ 1,000,000 = 1. **What it took:** telling “this account” from “some account”. It assumes each account has an active code, and the attacker can achieve that by requesting recovery for all of them.

**8. The search rules out what it tried.** **Evidence:** part 4 of the practice. The token made with the time in milliseconds didn’t turn up when searching by seconds, and it does depend on the time. **Smallest test:** `python3 generar.py milisegundos` and the search by seconds: expect `No apareció`; by milliseconds in the same half hour, `Apareció`. **What it took:** reading which seeds were tried.

## The correct ones that look like them

- **1** is correct: both ask for 16 random bytes, 128 bits. Only the way they’re written changes.
- **2** is correct: what’s known doesn’t add values.
- **3** looks like 8 and doesn’t have its flaw: it concludes only about the seeds that were tried. It’s an implication read the right way round: if it had come from one of those, it would have turned up.
- **5** is correct: there’s one result per time. The hash changes how it looks and not how many there are.
- **7** looks like 6 and talks about a single account: 100 out of 1,000,000 is 1 in 10,000.
- **9** is correct: with one more bit, each earlier value splits into two.

Looking for “one wrong per pair” isn’t enough: 1 and 2 are both correct, and 4 has no partner.
