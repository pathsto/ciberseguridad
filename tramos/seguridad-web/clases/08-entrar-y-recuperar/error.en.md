---
original: 000000000000
---
# The notes on the two doors

Fictional case. Someone fixed the workshop’s sign-in and recovery with the rules in parts 2, 3 and 4 of the practice, and left these notes. **Three of the nine are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you would send or look at and what you expect to see. For the correct ones, write what supports it.

> **Notes for whoever carries on**
>
> 1. `ana` and an invented name get the same code and the same page. You also have to look at how many hashes are calculated: if it only happens with `ana`, the delay can tell them apart.
> 2. Since it counts by the name typed, the limit also stops someone who tries a single password on a thousand accounts.
> 3. While the wait lasts, not even the right password gets in. If it did, someone could keep trying during the wait and the correct one would open the door for them anyway.
> 4. Attempts made during the wait do not lengthen it. If they did, someone who never stops trying could keep `ana` out for as long as they liked.
> 5. The database holds the SHA-256 of the token, not a slow hash like the one for passwords. It is enough because the token is 32 random bytes: it is on no list and cannot be run through completely.
> 6. The link expires after 30 minutes. The test moves the simulated clock forward 31 and checks that the password did not change, so there is no need to wait half an hour to run it.
> 7. Since the link expires after 30 minutes, there is no need to use it up when it is used.
> 8. We requested a link with another address in the `Host` header, and the message went out with the one in the configuration. That proves that this header does not decide where the link leads.
> 9. When a link is requested, the page says the same for `ana` and for an invented name. That shows that no message was written for the invented one.

With these notes, another person is going to add the second factor and send the messages by email.
