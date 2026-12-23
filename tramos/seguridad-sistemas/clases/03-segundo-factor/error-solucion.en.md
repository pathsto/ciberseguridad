---
original: 87a2618e6d61
---
# Solution: the guide for the panel’s second factor

The wrong ones are **3**, **5** and **7**.

## The three wrong ones

**3. The origin being signed doesn’t check it.** The signature says nobody changed it afterwards. Which origin it is, the panel has to look at. **Evidence and smallest test:** `python diez_respuestas.py` shows response B: the signature passes and the origin is `https://pruebas.panel.anillado.example`. If you take the origin step out of `decidir.py`, `python check.py passkeys` marks three cases. **What was needed:** separating “it didn’t change” from “it’s the one I expected”.

**5. The code works if it arrives in time.** It changes every 30 seconds, and the panel also accepts the previous one: there’s up to a minute to pass it on. **Evidence and smallest test:** `python sitio_falso.py` sends the panel, 8 seconds later, the code Nadia typed on the fake page, and the panel accepts it. **What was needed:** asking how long a program takes to pass it on, not a person.

**7. The flags of a correct response can add up to more than 5.** A passkey that has a copy also brings 8 and 16. **Evidence and smallest test:** response E in `python diez_respuestas.py` brings 29, with presence and verification. With the guide’s rule, `python check.py passkeys` marks it for review. **What was needed:** looking at each flag separately, not at the sum.

## The correct ones that look like them

- **1** is correct: the panel computes the codes with that secret, and anyone who has it does the same calculation.
- **2** is correct: a public key verifies and doesn’t sign. 1 and 2 are both about copying a list, and what changes is what’s in it.
- **4** is correct with this check: it records the step only when it accepts. `python check.py codigos` tests it in «el código del paso actual, después de equivocarse» (the current step’s code, after a mistake). That doesn’t mean the panel needn’t limit attempts.
- **6** is correct: today’s challenge is a different one. It’s response D. The signature passes just as it did yesterday.
- **8** is correct: it’s response I. The signature passes and the algorithm is no longer on the list.
- **9** is correct: asking for the code is what the fake page in `sitio_falso.py` does, and it’s enough.

Shortcuts don’t work here: the wrong ones are neither the longest nor the shortest, and 3 and 6 both talk about a signature that passes.
