---
original: 2cec8d274969
---
# The guide for the panel’s second factor

Fictional case. The ringing centre is going to add another panel and someone asked an assistant for a short guide. The new panel works like the one in the lab: it accepts the code for the current step and the one for the previous step, once only, and checks passkeys with the same eight steps. The guide was written for this class. It’s tidy and sounds sure of itself. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command from the lab and what you expect it to give. For the correct ones, write what supports them. You don’t need to run anything: writing the test down is enough.

> **Guide for the new panel**
>
> 1. Whoever copies the list of secrets for the codes can compute those accounts’ codes.
> 2. Whoever copies the list of passkey public keys can’t get in with it.
> 3. If the signature passes, the origin has already been checked, because it’s inside what was signed.
> 4. A mistyped code doesn’t use up the good code: the person can correct it and get in.
> 5. A code typed on a fake page is no use to anyone, because it changes every 30 seconds.
> 6. A passkey response saved yesterday doesn’t work today, even though its signature still passes.
> 7. To require presence and verification, accept only responses with flags equal to 5.
> 8. If you take ES256 off the list, anyone with an ES256 passkey will have to register another, even though theirs signs correctly.
> 9. If the panel offers a code to anyone who can’t use their passkey, the fake page can ask for that code.

Whoever builds the panel will follow the guide to the letter: whatever you don’t correct, they’ll do.
