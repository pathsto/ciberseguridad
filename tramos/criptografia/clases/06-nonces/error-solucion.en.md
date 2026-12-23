---
original: 957eb92972fa
---
# Solution: the guide for the new stations

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. An old copy brings an old counter.** Saving before sending takes care of the moment of the power cut. The copy isn't cut short: it's whole, and it says a number that has already been used. **Evidence and smallest test:** on paper, write the file as it was on the day of the copy, for example 30, and the numbers used since then, from 30 to 41. After restoring, the next message reads 30, saves 31 and goes out with 30, even though it respects the order. **What was needed:** telling “the file was written properly” apart from “the file is the latest one”. With a new key, you can carry on.

**6. Not knowing what the other one used doesn't make them repeat.** With random nonces, the messages of the two stations are simply added up. **Evidence and smallest test:** the calculation. Two stations with a hundred messages a day make 73,000 a year. In ten years, 730,000 messages make about 266 billion pairs, and 2^96 is a 7 followed by 28 digits. The probability is about 3 in 10^18. **What was needed:** counting pairs and dividing, instead of going by the lack of coordination. Coordinating is necessary with counters. At random, what you watch is the limit of 2^32 uses among all of them.

**8. What is lost is the key, not the number.** **Evidence and smallest test:** the sentence in §5.1.1 of RFC 5116. It says that repeating affects the confidentiality of those two messages, and also “*all of the authenticity and integrity protection provided by that key*”. The messages that follow could be forged. **What was needed:** separating the two kinds of damage. Secrecy is lost in two messages; trust in the tag, in all those of the key.

## The correct ones that look like them

- **1** is correct: the nonce isn't enough to build the sequence. The key is missing.
- **3** is correct and looks like 8: in both, the same nonce appears twice. In 3 nothing new is encrypted; they're the same bytes.
- **4** is correct: at random there's no memory to lose.
- **5** is correct and looks like 6. With counters the different part is needed, and 5 has it.
- **7** is correct and looks like 2. Saving beforehand works for the power cut, which is what 7 says, and not for the copy.
- **9** is correct: it's what `avisos.py gcm` showed. For opening, there's nothing odd about either of them.

Shortcuts don't work here: the wrong ones aren't the longest or the shortest, and there isn't one for each pair.
