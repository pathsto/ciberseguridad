---
original: fb52d0686e98
---
# A number that can't go back

## Counting instead of drawing lots

The other way is to keep count: message 1, message 2, message 3. As long as the **counter** moves forward, it doesn't repeat. It doesn't depend on luck, but it depends on memory. The station switches off when its battery runs out, so the number has to be kept in a file.

What's kept in `contador.txt` (counter) is the next number to use. Today it says 41.

## The order matters

| Step | If it saves **afterwards** | If it saves **beforehand** |
| --- | --- | --- |
| 1 | Reads 41 | Reads 41 |
| 2 | Encrypts and sends with 41 | Saves 42 and waits for confirmation |
| 3 | Saves 42 | Encrypts and sends with 41 |

Suppose the battery cuts out between steps 2 and 3.

- **Saves afterwards:** message 41 has already gone out and the file still says 41. When it comes back, the next message goes out with 41. **It repeats.**
- **Saves beforehand:** the file already says 42 and 41 was never used. There's a gap, and a gap does no harm. The nonce travels with each message, so the office opens 42 without needing 41.

## What that order doesn't fix

**A restored copy.** The memory card breaks and someone puts in a copy from last week. In the copy the counter says 30, and the numbers up to 41 had already been used. The next messages repeat from 30 onwards. Saving beforehand doesn't help: the file is whole and properly written, but it's old.

**Two stations with the same key.** Each one keeps its own count properly and both start at 1. They repeat from the first day, without any power cut.

## How each thing is fixed

| Problem | A fix that is enough |
| --- | --- |
| Restart | Save the next number before using the current one, and wait for confirmation |
| Two machines with the same key | A part of the nonce that's different for each machine, or one key for each |
| Restored copy | Put in a **new key** before encrypting again |

The rule is that **the pair** of key and nonce doesn't repeat. With a new key, the counter can go back to 1 without danger.

If you know the last number used and none has repeated, moving the counter forward past that number also works. With an old copy you hardly ever know: if in doubt, new key.

Both parts fit in the 12 bytes of AES-GCM. NIST suggests 4 bytes for the machine and 8 for the counter:

```text
[ machine: 4 bytes ][ counter: 8 bytes ]
```

The machine number is also something that can be copied by accident.

## Random or counter

| | Random, 12 bytes | Counter |
| --- | --- | --- |
| Has to remember something | No | Yes, the last number |
| A restart makes it repeat | No | Only if it saves after using |
| Restoring the files makes it repeat | No | Yes, if it goes on with the same key and the copy's number |
| Limit | 2^32 uses per key, adding up machines | Until the numbers run out |

## If it has already repeated

Skipping that number and carrying on isn't enough. As you saw, in AES-GCM the tag can no longer be trusted for **that key**. You have to stop using it and put in a new one. The two repeated messages are taken as read, and whatever arrived afterwards with that key can no longer be taken as genuine just because it opens.

Sending a message again isn't repeating a nonce, if it's **the same encrypted bytes**. Whoever is listening receives the same thing twice and gains nothing. The problem is encrypting another text with that nonce.

## To decide without help

Fictional case. The group is setting up station 4. To save time, someone copies the whole card from station 2, which works perfectly: it uses AES-GCM, saves the counter before using it and has its machine number in the nonce.

Before the check, write down which three things travelled in that copy and which one you'd change before switching on station 4. The reading doesn't solve it.

## To take away

- The nonce can be seen. What it can't do is repeat with the same key.
- With one of the two texts, a repeated nonce hands over the other. In AES-GCM it also allows forgery.
- At random, a repeat depends on the pairs and arrives much sooner than it seems. With 12 bytes and fewer than 2^32 uses per key, it hardly exists.
- A counter is only as good as its memory. After restoring a copy, new key.

> **Source:** saving the next number and waiting for confirmation before encrypting, the part that's different for each machine, and changing the key when coordinating is difficult, from §§3.1 and 3.2 of [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), which is only linked. The two parts of 4 and 8 bytes, from §8.2.1 of [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), by Morris Dworkin (NIST), [public domain in the US](https://www.nist.gov/open/license#techpubs), paraphrased in Spanish and translated. The case, the comparison and the restored-copy example are our own.
