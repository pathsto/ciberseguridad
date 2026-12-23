---
original: 6488a92acecb
---
# Solution: the guide to installing another agent

The wrong ones are **2**, **6** and **7**.

## The three wrong ones

**2. The same order doesn’t always carry the same signature.** Used as it comes, ML-DSA mixes a fresh random value into every signature. **Evidence and smallest test:** `python primera_firma.py` signs the same order twice, says `False` when it asks whether the signatures are equal, and both pass. If the agent remembered signatures, the order Irene sent twice would be carried out twice. **What was needed:** remembering what identifies the order, which is its number.

**6. What the agent has is Irene’s public key, not the private one.** You verify with it and you don’t sign. **Evidence and smallest test:** `python mac_o_firma.py` shows that the public key can’t sign and that an order signed with another key doesn’t pass. Whoever breaks into an agent can do damage: move that agent’s gates without any order, or change its list. What they don’t get is a new signature of Irene’s. **What was needed:** asking which of the two keys is in each place. With a MAC, the sentence would be true.

**7. Returning a key doesn’t erase it.** Bruno may have a copy, and the agent doesn’t find out that he returned it. As long as `bruno` is on the list, his signature passes. **Evidence and smallest test:** `python seis_casos.py` lets message 1 pass, and with `--sin-irene` the same message stops passing. The list changed and nothing else did; it’s the same with Bruno. **What was needed:** finding what the agent looks at to decide. It looks at the list.

## The correct ones that look like them

- **1** is correct: bytes are what gets signed. Case 7, which you added in part 3, shows it.
- **3** is correct: public keys aren’t a secret. The damage is in adding or changing one.
- **4** is correct: no step in `decidir` knows which gate was the right one.
- **5** is correct and looks like 6: both talk about someone getting hold of a key. In 5 it’s the private one, which is the one for signing.
- **8** is correct: the context it was signed with isn’t the one the agent uses. It’s case 5.
- **9** is correct: the library raises the same exception in all three cases.

Shortcuts don’t work here: the wrong ones aren’t the longest or the shortest, and two of them have no similar sentence next to them.
