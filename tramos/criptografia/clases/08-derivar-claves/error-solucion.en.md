---
original: 935d8710a73b
---
# Solution: the guide for whoever comes next

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. The same inputs give the same key.** HKDF uses nothing random. Deriving again returns the key that already leaked. **Evidence:** in the checker, `mismo secreto y mismo uso, misma clave` (same secret and same use, same key) gives `bien` with the corrected copy. **Smallest test:** call `derivar(secreto, "caldera")` twice and compare: they're equal. **What was needed:** asking which input changed. To get another key, changing the info is enough, for example from `v1` to `v2`. Then the sheet has to be encrypted again. Any copies someone has taken still open with the old one.

**6. HKDF doesn't add possible values.** The key is 32 bytes long, but there are as many as there are likely phrases. **Evidence:** §4 of RFC 5869 says that HKDF can't increase entropy. **Smallest test:** `pin.py` gives a 32-byte key and finds it in less than a second, because it tries PINs and not keys. With a phrase there are more values, and the calculation is the same: you try phrases. **What was needed:** looking at what goes in, not at the length of what comes out.

**8. Opening doesn't show separation.** Two sheets with the same key also open, each with “its” key. **Evidence and smallest test:** `tren.py`, just as it comes, opens both sheets without errors, and with `filtrar caldera` you see that a single key opens everything. **What was needed:** looking for a test that comes out differently if the keys aren't separated. It's the opposite one: opening passengers with the boiler key has to be rejected.

## The correct ones that look like them

- **1** is correct: it's what `filtrar caldera` shows with the corrected copy. It holds because the secret is strong.
- **2** is correct: the salt isn't secret and can be reused. What separates the sheets is the info.
- **4** is correct: with the same secret and another info, another key comes out. It looks like 3. The difference is that here an input changes.
- **5** is correct: with the secret you can compute the key for any info, including one that doesn't exist yet.
- **7** is correct and looks like 8: that's exactly why their opening isn't enough as a test.
- **9** is correct: that the calculation always gives the same result is what lets you not store the keys. It's the same property that makes 3 false.

Shortcuts don't work here: the longest statement is correct, and 1 with 5, or 2 with 4, are pairs with no error at all.
