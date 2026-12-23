---
original: 8143cc8d8b64
---
# Ismael’s note

Fictional case. Ismael programmed the workshop’s account recovery and leaves this note for whoever takes over. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a calculation, a run of the lab or a case, with what you expect to see. For the correct ones, write what supports them.

Throughout the note, “the search” is the lab’s, already checked with `comprobar.py`.

> **Tokens: what you need to know**
>
> 1. Guessing a `secrets.token_hex(16)` or a `secrets.token_urlsafe(16)` costs the same, even though one has 32 characters and the other 22.
> 2. Putting `BDN-` in front of all the workshop’s tokens doesn’t make them harder to guess.
> 3. If the search went through a whole window second by second and didn’t find the token, that token didn’t come from `con_semilla` with a second in that window.
> 4. A link with 128 bits from `secrets` can be left without an expiry: nobody is going to guess it.
> 5. If the token is made with SHA-256 of the time in seconds, the attacker tries as many values as if the time were used on its own.
> 6. With six-digit codes and a cap of 100 failures per account, someone who tries on 10,000 accounts has one chance in 10,000 of getting into one of them.
> 7. With that same cap, someone who tries 100 different codes against a single account has one chance in 10,000 of getting in.
> 8. A token that the search by seconds doesn’t find is a token that doesn’t depend on the time.
> 9. Adding one bit to a token chosen at random doubles the number of values you have to try to go through them all.

Whoever receives this note will review other systems with it in hand.
