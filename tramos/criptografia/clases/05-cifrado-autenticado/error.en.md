---
original: 9833ac2fde1c
---
# The guide for next season

Fictional case. The person who built the crew's ledger leaves this guide for whoever comes next. The program uses AES-GCM, with a new random nonce for each record and the person's name as associated data, taken from the row about to be paid. The office has the key. The guide is tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it. It can be a lab command or a step you'd do on paper, with what you expect it to give. For the correct ones, write what supports them.

> **Guide to the payment ledger**
>
> 1. AES-CTR hides the amounts from anyone without the key, but it doesn't stop that person from changing them.
> 2. If the SHA-256 hash of each ciphertext is kept in the same folder, with AES-CTR nobody can change an amount without it being noticed.
> 3. When `InvalidTag` appears we don't know whether what failed was the key, the nonce, the ciphertext, the tag or the associated data.
> 4. Each encrypted record takes up 16 bytes more than the text, not counting the nonce, and its length tells you how many bytes the text had.
> 5. An ID number can go in the associated data too: since it goes in when encrypting, nobody sees it without the key.
> 6. One of Tomasa's records placed in Ilda's row is rejected, even if nobody has changed a single byte of it.
> 7. If an old copy of the whole folder is restored, the records that have changed since then will be rejected.
> 8. If a record doesn't open, the last known amount isn't paid: you report it and look for another copy or enter it again.
> 9. The nonce is stored next to the ciphertext, in plain view, and that doesn't weaken the protection as long as it isn't repeated with the same key.

Whoever receives the guide will follow it to the letter: whatever you don't correct, they'll do.
