---
original: b0cb9958d86c
---
# Changing the master key without touching the files

## Why a key is changed

- **Because it was exposed**, or that's suspected.
- **Because someone who had it left.** They may have done nothing wrong: they no longer need to have it.
- **Because its time was up.** How long each key will be used is set in advance. The less time, the fewer things are tied to it if one day it's exposed.

The period is decided by how much is encrypted, who uses the key and what happens if it leaks. As a reference, NIST, the United States agency that publishes cryptography standards, recommends not going past two years wrapping new keys with the same master key, when there are few of them. Its standards bind that country's federal agencies; for everyone else they're a guide.

## The steps, in order

Fictional case: the same cooperative goes from master key `m1` to `m2`.

1. **Create** `m2` and store it in the key ring. From now on, everything new is wrapped with it.
2. **Redo each card.** Open the data key with `m1`, wrap **that same key** with `m2` and write `m2` as the identifier.
3. **Check** that every file opens and that no card names `m1`.
4. **Retire** `m1`: delete it from the key ring and from its copies.

While step 2 lasts there are two master keys, and the identifier says which one to use for each file. If `m1` is deleted before finishing, the cards that were left can't be opened anymore.

Step 4 has a trap. A **backup** of the folder, made before the change, has the old cards. Restoring it takes `m1`. Before deleting it you have to decide what happens with those backups: redo their cards too, keep `m1` apart and closely guarded, or accept that they'll no longer open.

## What changed and what didn't

The text is encrypted with the data key, and that key is the same one. That's why no box has to be opened or written again. With hundreds of large files, the difference is huge: a few lines per file get rewritten.

It can be checked. A **hash** such as SHA-256 sums up a file in a short fingerprint, and other content gives another fingerprint. If the box's fingerprint is the same before and after, the box didn't change.

That same fact marks the limit: **changing the master key doesn't renew the data keys**. To change a file's data key you have to open the file, encrypt it again with a new key and wrap that key.

## Fill in the rest

The first row is solved. Complete the others with “changes” or “stays the same,” and the reason:

| What is done | The box | The card |
| --- | --- | --- |
| Redo the card for `ladera` with `m2` | Stays the same: its data key is the same one | Changes: another master key wraps the key |
| Give `ladera` another data key | … | … |
| Delete `m1` from the key ring, once nobody uses it | … | … |
| Write `m2` on the card by hand, without redoing what's wrapped | … | … |

And in the last one, does the file open?

> **Source:** the reasons for changing a key, marking each file with the identifier of its own and keeping the previous one while there are old copies, from [Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html); redoing what's wrapped before destroying the old master key, and that the data keys don't change, from [Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html), both by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). What's taken into account for the period and the two years, from §§5.3 and 5.3.6 (item 7) of [SP 800-57 Part 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), by Elaine Barker (NIST), [public domain in the US](https://www.nist.gov/open/license#techpubs). Changes: translation, paraphrase and our own example.
