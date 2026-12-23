---
original: 1a68885c251a
---
# The guide for the new stations

Fictional case. The person who set up the nest stations leaves this guide for whoever comes next. The messages are encrypted with AES-GCM and 12-byte nonces. The guide is tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a lab command, a calculation, a step-by-step trace on paper or the sentence in the standard that contradicts it. For the correct ones, write what supports them.

> **Guide to nonces**
>
> 1. The nonce travels unencrypted next to each message, and someone listening to the radio can't read the message because of having seen it.
> 2. If the counter is saved before each send, you can go back to an old copy of the card and carry on sending without touching anything else.
> 3. If a message didn't arrive, the station can send exactly the same encrypted bytes again, with the nonce they already had.
> 4. A station that asks the system's random generator for each nonce doesn't need to remember the previous one after running out of battery.
> 5. Two stations can use the same key with counters that start at 1, if the first 4 bytes of the nonce carry the station number.
> 6. Two stations that share the key and choose their nonces at random will repeat one within a few weeks, because neither knows which ones the other used.
> 7. If the counter is saved before being used and the battery cuts out right after, a number may be missing, and the office still opens the messages that follow.
> 8. If a nonce was repeated with two different messages, you skip that number and carry on with the same key: the other messages are in no danger.
> 9. When two different messages arrive with the same nonce and the same key, the office's program opens both without showing any error.

Each station sends about a hundred messages a day. Whoever receives the guide will follow it to the letter: whatever you don't correct, they'll do.
