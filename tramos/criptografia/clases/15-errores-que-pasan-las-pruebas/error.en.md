---
original: 662f3c1ffad3
---
# The guide for reviewing the next program

Fictional case. The bell workshop fixed its backup program. Now the nonce and the salt come from the system's randomness on each backup, the phrase goes through Argon2id and errors aren't covered up. The old program, with the key written inside it, spent a year in a folder seen by those who work with the workshop. The person who made the fixes leaves this guide. It's tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it. It can be a lab command or a step you would do on paper, with what you expect it to give. For the correct ones, write what supports them.

> **Review guide**
>
> 1. That a backup encrypts and opens correctly shows that whoever has the key gets the notebook back. It says nothing about whoever doesn't have it.
> 2. Before fixing, we run the new test. If it already passes, it's no use to us for showing that flaw.
> 3. If we ask for ten thousand codes and none is repeated, the generator is good for secrets.
> 4. When we test that an altered backup is rejected, we also test that the same backup, untouched, opens.
> 5. That our `abrir` rejects the 81 `ModifiedTag` cases doesn't tell us whether we choose nonces well.
> 6. When we take the key out of the code and put it in a separate file, we can leave the same one: that way the old backups still open.
> 7. If we encrypt the same notebook twice with the same date, the two results come out different even though the text hasn't changed, and both open.
> 8. For the backups with a phrase, SHA-256 with a random salt is fine too: the phrase on its own no longer opens anything.
> 9. That the program encrypts correctly doesn't tell us whether the key is in the code. To find out, we read it. And if we take away its key file and it encrypts just the same, it's getting the key from somewhere else.

Whoever gets the guide will follow it to the letter: whatever you don't correct, they'll do.
