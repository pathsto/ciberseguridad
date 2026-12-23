---
original: 8629b1a67b60
---
# The same number, twice

## The nest messages

Fictional case. A group looks after falcon nests in a mountain range. Each nest has a station: a camera, a small computer and a radio. The station reports how many eggs there are and where. Anyone can listen to the radio, and some people steal eggs. That's why the messages are encrypted.

**Encrypting** means transforming a text with a **key** so that it can only be read with that key. The result is the **ciphertext**. The station and the office have the same key.

The way of encrypting in this reading is **AES-CTR**: AES is the algorithm and CTR is the mode of using it. With the key it builds a **sequence** of bytes that looks random and combines it with the text, position by position. A **byte** is eight zeros or ones, enough for one unaccented letter. With a single key, the same sequence would always come out. To make it change, a **nonce** is added: a number that goes with each message. Another nonce, another sequence.

The nonce travels in plain view, because the office needs it to build the same sequence. Someone seeing it isn't a problem: without the key, they can't build it. The problem appears if it **repeats with the same key**.

## Combining twice undoes it

The operation that combines is called **XOR**. It compares two bits (zeros or ones): if they're equal it gives 0, and if they're different it gives 1.

```text
text        0011
sequence    1100
ciphertext  1111
```

If you combine the ciphertext with the sequence again, the text comes back: `1111` with `1100` gives `0011`. Whatever is combined twice disappears.

## A solved case

The station sent two numbers, each one encrypted in four bits. Because of a fault it used the same key and the same nonce, so the sequence was the same. Someone heard both messages and knows that the first one said 3, `0011`, because it was published. They don't have the key and don't know the sequence.

| What they have | Bits |
| --- | --- |
| Ciphertext of the first | `1111` |
| Ciphertext of the second | `1001` |
| Text of the first | `0011` |

1. **They combine the two ciphertexts.** `1111` with `1001` gives `0110`. Each ciphertext had the sequence inside. When they're combined, the sequence went in twice and disappeared: what remains is the first text combined with the second.
2. **They take out the text they know.** `0110` with `0011` gives `0101`.
3. **They read the result.** `0101` is 5.

**Check:** encrypting a 5 with the sequence, `0101` with `1100`, gives `1001`. That's the second ciphertext.

Nobody found out the key and AES wasn't broken. Using the same number twice was enough.

## How far it reaches

- **If they know one of the two texts,** they recover the other up to the length of the one they know. For the rest they have nothing to take the sequence out with.
- **If they know neither,** they still get something. Where the two texts have the same letter, the combined ciphertexts give zero. If the messages start the same way, it shows, and likely words can be tried out.
- **If the nonce is different,** each ciphertext carries another sequence. Combining them cancels nothing.

## With authenticated encryption it's worse

A real system doesn't use AES-CTR on its own, because it doesn't detect changes. It uses **authenticated encryption**, such as **AES-GCM**. When encrypting, it adds a 16-byte code, the **tag**. Whoever opens the message checks it with the key and rejects an altered one.

Inside, AES-GCM encrypts with a variant of CTR. If the nonce repeats with different texts, two things happen:

- **Both messages are exposed**, with the same calculation as before.
- **The tag stops being trustworthy for that key.** With the two ciphertexts, whoever is listening can find out an internal value that is used to make tags. From then on they can build false messages that open fine. This reaches everything that uses that key, not just the two messages.

The calculation for the second part is mathematics that isn't needed here. The result is enough, along with another fact: whoever opens them gets no signal. Both messages open fine.

> **Source:** what is lost when a nonce repeats in GCM, from §5.1.1 of [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), which is only linked. That repeating in counter mode exposes the data, and that in GCM it allows forgery without whoever opens it noticing, from appendix A of [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), by Morris Dworkin (NIST), [public domain in the US](https://www.nist.gov/open/license#techpubs). Changes: paraphrase, translation and our own example. The case and the four-bit calculations are our own.
