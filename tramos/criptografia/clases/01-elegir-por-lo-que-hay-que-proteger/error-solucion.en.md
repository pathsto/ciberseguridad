---
original: 583c2cbeac50
---
# Solution: the guide for the cooperative

The wrong ones are **4**, **5** and **8**.

## The three wrong ones

**4. The hash next to it doesn't detect someone who can write to the folder.** **Evidence:** computing a hash asks for no key. Whoever can change the weight can also write the new hash. **Minimal test:** `huella.py`, with `referencia = huella(cambiado)`: the last line gives `True` with a false weight. **What was needed:** asking against whom. Against a copying error, that hash would be enough; against someone in the folder, no: it only shows if they forget to change it. It needs a MAC, with a key those people don't have.

**5. Whoever can check a MAC can make one.** **Evidence:** the screens and the office have the same key, and both things are done with it. “Only for checking” is an intention, not a limit of the tool. **Minimal test:** the fifth line of `marca.py`: a mark made with the screen's key is accepted. **What was needed:** telling “someone who has the key made it” from “the office made it”. The screens being trusted is a good reason to use a MAC, but it isn't something the MAC proves. To show it, you'd need a signature.

**8. A signature doesn't make what's signed true.** **Evidence:** the signature says that those bytes were signed by whoever has the private key and that they didn't change afterwards. If the moisture was measured or written down wrong, the wrong number gets signed. **Minimal test:** in `marca.py`, compute the mark of a text with a made-up moisture: `acepta` gives `True`. It's a MAC and not a signature, but the limit is the same: neither of them looks at the batch. **What was needed:** asking from which moment it protects. Whatever happened before signing is left out.

## The correct ones that look like them

- **1** is correct: Base64 is used so that the data fits, and nothing else is promised.
- **2** is correct. It looks like 4, because it promises that the change shows, but here, without the key, you can't make a file that opens properly.
- **3** is correct: the same hash that fails in 4 works here, for two reasons. The problem is the signal and not a person, and the reference is where nobody else writes.
- **6** is correct and looks like 5. It talks about someone who does **not** have the key, which is what a MAC does solve.
- **7** is correct: unlike with a MAC, checking and making use different keys.
- **9** is correct: the secret goes in the key. Something would have to change if the key became known, or if a weakness turned up in the algorithm.
