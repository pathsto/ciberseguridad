---
original: 9599b08f7cbf
---
# Solution: the guide for next season

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. Anyone can recompute a hash.** SHA-256 uses no key. Whoever can write to the folder changes the ciphertext, computes the new hash and replaces both. **Evidence:** `ctr.py 6 8` shows that the change is made without the key, and computing a hash doesn't ask for it either. **Smallest test:** change a byte of the ciphertext, store the hash of what's left and run the check: it matches. **What was needed:** asking who can produce the check code. With the AES-GCM tag, only whoever has the key. The hash would work if it were kept where that person can't write, and the guide puts it in the same folder.

**5. Associated data isn't encrypted.** It goes into the computation of the tag and nothing more. **Evidence:** §2.1 of RFC 5116 defines it as data that's authenticated and not encrypted. Besides, it isn't in the result: whoever opens has to get it from somewhere else, and in this ledger it comes from the row, which isn't encrypted. **Smallest test:** on paper, write the row as it's left in the folder, with the ID number, the nonce and the ciphertext, and mark what can be read without the key: the ID number can be read in full. Then delete it from the row and try to open with the key: it's rejected. That's why it has to be at hand, and encrypting didn't hide it. **What was needed:** separating “goes into the function” from “ends up hidden.”

**7. Old is still genuine.** An earlier record of Ilda's was encrypted with the same key and with her name. **Evidence and smallest test:** `registros.py viejo`, with the corrected copy, shows October's amount in November without any rejection. **What was needed:** remembering that the tag says someone with the key made it, not that it's the latest. It would take a value such as the month or the version, known to whoever opens from somewhere else.

## The correct ones that look like them

- **1** is correct: it's what `ctr.py` shows. It resembles 2, which starts from the same point and proposes a fix that doesn't fix it.
- **3** is correct: the library's documentation lists those causes, and the message doesn't tell them apart.
- **4** is correct: 25 bytes of text gave 41. Encrypting doesn't hide the length.
- **6** is correct and resembles 7. In both, the record is intact and in the wrong place. The difference is what's in the associated data: the person is there, and the date isn't.
- **8** is correct: a rejection covered up with an old value lets whoever broke the record choose.
- **9** is correct and resembles 5: both are about something in plain view. The nonce doesn't need to be secret; an ID number does.

Shortcuts don't work here: the wrong ones are neither the longest nor the shortest, and there isn't one in each pair.
