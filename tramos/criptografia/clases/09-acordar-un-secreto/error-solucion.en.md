---
original: 9a90838bc862
---
# Solution: the radio guide

The wrong ones are **2**, **6** and **9**.

## The three wrong ones

**2. In ML-KEM only one party publishes.** That's Diffie–Hellman. In ML-KEM the base publishes its key, and the boat uses it to create the secret and send it encapsulated. **Evidence:** in `encapsular.py` there's a single `generate`, the base's, and what the boat sends comes out of `encapsulate`. **Smallest test:** run `encapsular.py` and look at what travels: a 1184-byte key and a 1088-byte encapsulated secret. **What it took:** not assuming that something that does the same job works the same way. It matters in practice: someone expecting a public key from the boat will look for a fingerprint that doesn't exist.

**6. The same radio checks nothing.** Whoever can change the key can also change the fingerprint that comes after it. The comparison comes out right, and in full, because both things belong to whoever is in the middle. **Evidence:** the EFF guide warns that, if you ask for the fingerprint over the same channel, the attacker sends their own. **Smallest test:** on paper, with the output of `camino.py` with the replacement, change the dictated fingerprint `b6a0 cb4f 76c7 5fea` to `93e4 98b9 1aae 6193`, which is what the relay would do. It matches the key the boat received, and that key isn't the base's. **What it took:** asking who runs each channel, not only whether the two texts are the same.

**9. That they open doesn't say with whom.** With someone in the middle there are two secrets, and the messages open on both stretches. **Evidence and smallest test:** `camino.py` with the replacement. The relay has the base's secret and the boat's, so it can open each message and encrypt it again for the other to open. **What it took:** separating “the other side has my same secret” from “the person I think is on the other side.” A message that opens proves the first.

## The correct ones that look like them

- **1** is correct and looks like 2: it describes Diffie–Hellman, and 2 attributes the same thing to ML-KEM.
- **3** is correct: an altered encapsulated secret gives another secret without warning, and it shows in the first message. It's what `encapsular.py 0` shows. It says “may” because the damaged part could also have been the message.
- **4** is correct, even if it sounds alarming. With p, g and the two public keys the secret is determined: in part 1 you found it with just that. If you did the optional section, so did `adivinar.py`. With large numbers, what's missing is a method that finishes in time.
- **5** is correct and looks like 6. In both the fingerprint is in plain view. The difference is that hearing it doesn't let anyone change it, and running the channel does.
- **7** is correct: the fingerprint checked that key, not the base forever.
- **8** is correct: it's the reason to leave Diffie–Hellman even if the numbers are large. It says “could,” because it depends on a powerful enough quantum computer existing.

Shortcuts don't work here: the wrong ones aren't the longest, and there isn't one in every pair.
