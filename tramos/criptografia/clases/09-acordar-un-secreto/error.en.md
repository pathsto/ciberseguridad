---
original: e477ec4642c1
---
# The radio guide

Fictional case. The person who set up the boat and base's system leaves this guide for next season. To agree on secrets they use ML-KEM-768. In the storeroom there's still an old radio, which uses Diffie–Hellman with large numbers. The messages go with authenticated encryption. The guide is tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it. It can be a lab command or a step you'd do on paper, with what you expect it to give. For the correct ones, write what supports them.

> **Radio guide**
>
> 1. On the old radio, the secret never travels: each party calculates it with its kept number and the other's public key.
> 2. With ML-KEM-768, the boat and the base publish a key each, and the secret comes from combining them.
> 3. If the first message the boat sends doesn't open, the encapsulated secret may have been damaged on the way, even though the base saw no error when opening it.
> 4. Whoever listened to an exchange on the old radio has in view everything needed to search for the secret. What stops them is how long it would take.
> 5. The base's fingerprint can be read out loud with people around: their hearing it weakens nothing.
> 6. To check the base's key it's enough for the base to send the fingerprint over the same radio, if it matches in full the one the boat calculates.
> 7. If the base changes its public key, the fingerprint has to be compared again, even if the previous one was checked properly.
> 8. What was sent with the old radio and someone recorded could be opened in a few years, even if nobody can today.
> 9. When the messages open properly in both directions, the boat and the base know they agreed on the secret with each other.

Whoever receives the guide will follow it to the letter: whatever you don't correct, they'll do.
