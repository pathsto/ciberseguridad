---
original: 90c7c2ccd531
---
# Choosing it at random

## Without agreeing on anything

One way not to repeat is to ask the computer for a random nonce for each message. It's convenient: the station remembers nothing and doesn't have to agree with the others. But chance can repeat. The question is when.

## What gets compared is pairs

Suppose a nonce of 16 **bits**. Each bit can be 0 or 1, so there are 2^16 = 65,536 possible nonces. It looks as if you'd have to send tens of thousands of messages to see a repeat.

That's not so, because each new message is compared with **all** the earlier ones. Message 100 has 99 chances to match. What has to be counted is **pairs**:

```text
pairs = messages x (messages - 1) / 2
```

With 100 messages there are 100 x 99 / 2 = 4,950 pairs. Each pair matches one time in 65,536.

## Two calculations that are enough

**When the first one appears.** If the experiment is repeated many times, the first match appears, on average, near

```text
1.25 x square root of the possible nonces
```

For 16 bits, the root of 65,536 is 256, and 1.25 x 256 = 320. It's an average: one run may repeat at message 60 and another at 800.

**What the probability is with a given number.** Divide the pairs by the possible nonces. With 100 messages, 4,950 / 65,536 gives 0.076: a little over 7 in every 100. It works as long as the result is much less than 1. If it's near 1 or more, a repeat is something to expect.

A square root is easy to work out with powers: half the exponent. The root of 2^16 is 2^8.

## To complete

The first row is solved. Complete the second before going on:

| Bits | Possible nonces | Root | First repeat, on average | With 10,000 messages |
| --- | --- | --- | --- | --- |
| 24 | 16,777,216 | 4,096 | near 5,100 | 49,995,000 / 16,777,216, almost 3: it's to be expected |
| 32 | 4,294,967,296 | … | … | … |

The bits you add go a long way: with 8 more bits, the root is multiplied by 16.

## How much is enough in practice

AES-GCM is almost always used with 96-bit nonces, which are 12 bytes. The NIST standard for GCM asks that, if they're chosen at random, you don't encrypt more than **2^32 times with the same key**: about 4.3 billion.

That's very far from the average, which would be near 1.25 x 2^48. It's on purpose. The standard isn't looking for the moment when a repeat is to be expected, but for it to hardly exist. With 2^32 messages there are about 2^63 pairs. Divided by 2^96 they give 2^-33: one in more than eight billion.

Two details of that rule:

- **The limit belongs to the key, not to the machine.** If three stations share a key, what all three encrypt is added up.
- **The randomness has to be the system's.** In Python, `os.urandom(12)` asks the operating system for 12 bytes. A number taken from the time isn't a random nonce.

Calling the nonce an IV (*initialization vector*), as that standard does, changes nothing: here it's the same thing.

> **Source:** the pairs formula and the value 1.25, adapted from [Birthday attack](https://en.wikipedia.org/wiki/Birthday_attack), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). The 1.25 is from the English edition of that article; the Spanish edition uses 1.2. Changes: excerpt, simplified version and application to nonces. The limit of 2^32, and that it's counted across all machines, from §8.3 of [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), by Morris Dworkin (NIST), [public domain in the US](https://www.nist.gov/open/license#techpubs); the paraphrase is our own. The calculations with 2^63 pairs and those in the table are our own.
