---
original: 3dd3e7ba9c4d
---
# The guide for the second laptop

Fictional case. The workshop is going to buy another laptop for Elvio, and someone asked an assistant for a backup guide. Both laptops use the lab’s programs: the same public key, the same info with the file name and the same shared folder, where more people can write. The guide was written for this class. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: one or more lab commands and what you expect them to give. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **Backup guide for Elvio’s laptop**
>
> 1. Elvio’s laptop can carry the same public key as Odilia’s: neither one’s backups can be opened with it.
> 2. Whoever looks at the shared folder without any key can know how long each original is, even if they can’t read it.
> 3. If a backup opens with the workshop’s key, it was made by Odilia’s laptop or Elvio’s.
> 4. Two backups of the same file being different doesn’t say that the original changed: every backup comes out different.
> 5. If someone puts the measurements backup in the place of the visits one, the workshop can’t open it, because the info carries the file name.
> 6. Since the info carries the file name, an old visits backup put in the place of the new one doesn’t open either.
> 7. If the X25519 half of the private key is lost and no other is stored, the backups that already exist don’t open any more.
> 8. If someone copies the workshop’s private key, creating new keys is enough for the earlier backups to be protected again.
> 9. When a backup gives `InvalidTag`, that result alone doesn’t say whether the backup, the key or the info changed.

Elvio will follow the guide to the letter: what you don’t correct, they’ll do.
