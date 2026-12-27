---
original: b5530ab074bd
---
# Solution: the March report

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. Not matching another version is what you would expect.** **Evidence:** the hash is the same as that of the 3.0, which is the one requested. **Smallest test:** look at the two lines on the page. If someone had changed the folder, the manifest's hash or one of the files would not match the 3.0, and they do. **Corrected:** “The hash is that of the 3.0 and not that of the 3.1: it is the version that was requested”. **What it took:** comparing with the exact version.

**6. The manifest inside can be redone.** **Evidence:** it is in the same folder as the weights. Whoever changes the weights and computes the list again leaves everything matching. **Smallest test:** in a copy, change a weight, make the manifest again and verify. It gives “Todo coincide” (everything matches). **Corrected:** “If someone had done that, the hash on the page would have shown it”. **What it took:** asking who can change each thing that is compared.

**8. Being the published one is not working well.** **Evidence:** nobody tested the model. No control looks at its answers. **Smallest test:** give it games the network has already sorted and count the right answers. The controls would give the same even if it got them all wrong. **Corrected:** “Tuesday's controls came out fine. Whether it sorts the games well still has to be tested”. **What it took:** separating the three questions: whether it runs something, whether it is the published one and whether it behaves well.

## The correct ones

- **1** is correct: comparing names and hashes loads nothing, and nobody loaded any file.
- **2** is correct: the files match the manifest, and the manifest's hash, the one on the page for the 3.0. It says no more than that.
- **4** is correct: `REDUCE` calls `OrderedDict` when the file is loaded.
- **5** is correct: the list says what it calls, and it is something that creates a dictionary. To decide, you look at what is called, not only at whether there is a call.
- **7** is correct: the folder and the page are on different sites. Someone who could change both could indeed fool this control, and the sentence does not deny it.
- **9** is correct: safetensors has no instructions, and the reader does not judge the numbers. It is also the longest.

2 and 3 are about the hash on the page: one compares it with the requested version and the other, with the one that was not. 6 and 7 are about redoing the manifest. 4 and 5 are about the `REDUCE`, and both are right: running something and being harmful are not the same. 8 has no partner.
