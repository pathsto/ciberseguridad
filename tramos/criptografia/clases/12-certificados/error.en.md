---
original: f781cdca4929
---
# The guide to adding the south zone

Fictional case. The League is going to open another zone, with an intermediate authority `sur` (south), and someone asked an assistant for a guide. Everything works as in the lab: the same limits, the same scripts and one list per authority, good for 7 days. The guide was written for this class. It's tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Guide for the south zone**
>
> 1. A clock in good standing can be rejected just because it didn't bring `sur`'s certificate.
> 2. When `sur` runs `revocar.sh`, the desks that look at its list stop accepting that clock.
> 3. The list can arrive by ordinary email: if someone deletes a line from it, `sur`'s signature doesn't pass.
> 4. If a clock's key is copied, `sur` revokes its certificate and signs another one for that same key.
> 5. No script stops a clock from signing a certificate for another: the desk is what stops it.
> 6. A clock that `sur` issues by mistake with `CA:TRUE` will be rejected, because `sur` has `pathlen:0`.
> 7. The root is delivered to each desk by a separate route, because no other authority answers for it.
> 8. If `sur` is late publishing, a desk that requires a current list also rejects clocks in good standing.
> 9. `openssl verify` answering `OK` doesn't say it looked at a revocation list.

Whoever opens the zone will follow the guide to the letter: whatever you don't correct, they'll do.
