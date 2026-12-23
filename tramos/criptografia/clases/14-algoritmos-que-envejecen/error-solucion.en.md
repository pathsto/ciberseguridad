---
original: aad9ae421e8e
---
# Solution: the plan an assistant put together

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. The copies someone already took don’t change.** They’re still the same bytes, with the key encrypted with RSA. Whatever is done later on the server doesn’t touch them. **Evidence and smallest test:** OWASP’s guide, in stage 2: updating the encryption later can’t protect copies an adversary has already collected. **What was needed:** separating what happens from today on from what has already happened. That’s why it’s done soon and what was left exposed is written down.

**5. It mixes up the two words.** According to IR 8547, after 2030 Ed25519 becomes **deprecated**: it may be used if whoever owns the data accepts the risk. It stops being allowed after **2035**. **Evidence and smallest test:** the EdDSA row in table 2, page 15, and the definitions on page 14. **What was needed:** reading which date goes with which word. If you found a new timeline while studying, the dates may be different; the sentence confuses the two states all the same, because it puts “deprecated” before the date on which it starts.

**7. Reading the version doesn’t stop a false record.** The version is written by whoever puts the message together. If someone can forge version 1 signatures, they write a 1 and it passes. **Evidence and smallest test:** `python recibir.py`, without step 1, accepts message 3, which is false. With step 1 and `--solo-2`, it answers `version`. **What was needed:** asking who chooses the algorithm. The receiver has to decide it, with its list of allowed versions.

## The correct ones that look like them

- **1** is correct and looks like 2: both talk about the same change. 1 says what’s replaced; 2 credits it with a backwards effect.
- **3** is correct: the connection carries coordinates that are secret until 2045, and what’s recorded today could be opened later. A signature doesn’t hold a secret.
- **4** is correct: the team isn’t a United States federal agency, and nothing requires those standards of it.
- **6** is correct: it’s what RFC 6151 says. Removing it from what already works wasn’t urgent, and a new design shouldn’t use it.
- **8** is correct: it’s the step you wrote in `convertir.py`.
- **9** is correct: with `--solo-2`, message 2 is rejected even though it’s good.

Shortcuts don’t work here: the wrong ones are neither the longest nor the shortest. All three look like a true sentence from the class, and that’s why you have to read them in full.
