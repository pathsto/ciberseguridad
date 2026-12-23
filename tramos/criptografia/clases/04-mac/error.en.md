---
original: 1e6f5477fe45
---
# The guide for the new shop

Fictional case. The bakery is going to open another shop, and someone asked an assistant for a guide to connect it. The guide was written for this class. The bakehouse’s receiver works like the one you completed in the lab, and each shop shares a key of its own with the bakehouse. The guide is tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a notice, or a series of notices, and what you expect to happen. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **Guide for connecting a shop**
>
> 1. If a notice passes with the new shop’s key, it could have been calculated by the shop, by the bakehouse or by whoever copied that key.
> 2. The notice number can travel next to the body, outside what the MAC covers: if someone changes it, the notice doesn’t pass.
> 3. Two notices for four trays of figaza can carry different MACs and both be authentic.
> 4. If the receiving program tidies up the JSON before verifying the MAC, it may reject notices that nobody altered.
> 5. With the time inside the notice and a five-minute margin, there’s no need to keep the numbers.
> 6. If a MAC doesn’t pass, don’t write down that notice’s number: the real one may still arrive.
> 7. Changing `==` to `compare_digest` doesn’t change which notices pass, so none of the tests we have will notice the difference.
> 8. If you suspect that someone copied the key, create another one and accept both for a week, so that no notice is lost.
> 9. A notice can pass every check and ask for the wrong quantity, because someone at the shop typed it wrong.

Whoever connects the shop will follow the guide to the letter: whatever you don’t correct, they’ll do.
