---
original: 8fb39f203b7c
---
# Solution: the guide for reviewing the next program

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. That they don't repeat doesn't say where they come from.** `random` also gives ten thousand different codes. **Evidence:** the Python documentation says that module isn't for security, and with the same seed it gives the same values. **Smallest test:** with the unfixed program, ask for ten thousand codes and see that they're different; then set the seed twice, as in `prueba_codigo_sin_semilla`, and see that it repeats. The first test passes and the generator is the bad one. **What it took:** telling “it doesn't repeat” apart from “it can't be computed.”

**6. The key has already been seen.** It spent a year in a folder with other people. **Evidence:** that folder, and §5.5 of NIST's SP 800-57, which requires that a compromised key stop being used to encrypt. **Smallest test:** move the old key to `clave.txt`, make a new backup and open it with the key that appears in the old program: it opens. **What it took:** asking who has it, not where it is. The reason the guide gives points to something real, because with a new key the old backups don't open. That's solved by opening them with the previous one and encrypting them again.

**8. That the phrase on its own doesn't open it doesn't say how much trying another one costs.** **Evidence:** SHA-256 is fast. Where the class was tested, it did some 3,400,000 computations per second; Argon2id, some 70. The salt isn't secret: it goes in the backup. It forces the computation to be repeated for each backup and doesn't make it slower. **Smallest test:** measure how long each function takes to convert a thousand phrases. **What it took:** looking at which function converts the phrase, because the padded-phrase test passes with both.

## The correct ones that look like them

- **1** is correct: it says what the round trip shows and where it ends.
- **2** is correct: a test that passes with the bad program doesn't tell it from the good one.
- **4** is correct: it's the control. Without it, a program that rejects everything would pass too.
- **5** is correct and looks like 3. In both, a good result falls short. Statement 5 admits it and 3 doesn't.
- **7** is correct: the nonce is new on each encryption, and another nonce gives another ciphertext. Each result carries its own, so both open. You can see it by calling `cifrar` twice. The `guardar` command is no use for showing it: with the same date, the second backup overwrites the first.
- **9** is correct and looks like 6: both are about taking the key out of the code. Statement 9 says how to find it, and not what to do if it has already been seen. Taking the file away works in one direction only: if the program stops encrypting, the old key may still be written there, in a comment for example. That's why you have to read.

Shortcuts don't work here: the length of a sentence doesn't separate the wrong ones from the correct ones, and there isn't one per pair.
