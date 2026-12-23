---
original: b66da7503cb0
---
# Encrypting raises no alarm

## The crew's ledger

Fictional case. A sheep-shearing crew travels from farm to farm and is paid per animal. The office keeps what it pays each person in a shared folder. Since many people have access to it, each payment is stored encrypted.

**Encrypting** means transforming a text with a **key** so that it can only be read with that key. The result is the **ciphertext**. Here the same key is used to encrypt and to decrypt, and only the office has it.

The algorithm is **AES**. An encryption algorithm is always used in a particular way, called a **mode**. This reading uses **CTR** mode (Counter). It also needs a **nonce**: a value that isn't secret and that must not repeat with the same key.

With that, someone who opens the folder without the key can't read the amounts. Does that mean they can't change them either?

## Inside a digit

The computer stores text as **bytes**: numbers from 0 to 255, in this case one per character. Each byte is eight **bits**, zeros or ones. In the bytes for digits, the first four bits are always `0011` and the last four are the number:

| Digit | Last 4 bits | Digit | Last 4 bits |
| --- | --- | --- | --- |
| 0 | `0000` | 5 | `0101` |
| 1 | `0001` | 6 | `0110` |
| 2 | `0010` | 7 | `0111` |
| 3 | `0011` | 8 | `1000` |
| 4 | `0100` | 9 | `1001` |

From left to right, those four places are worth 8, 4, 2 and 1. To **flip** a bit is to turn it from 0 to 1 or from 1 to 0. In the 0, flipping the one worth 8 gives `1000`, that is, 8. In the 9 it does the opposite: `1001` becomes `0001`, which is 1. It isn't addition.

## What CTR does

With the key and the nonce, AES builds a sequence of bytes that looks random. CTR combines each byte of the text with the byte in the same place in the sequence. Where the sequence has a 1, the bit of the text is flipped; where it has a 0, it stays the same. That operation is called **XOR**. To decrypt, the same sequence is built and the same bits are flipped.

That's where the problem comes from. If someone flips a bit of the ciphertext, **that same bit** of the text comes out flipped when it's decrypted, and no other.

## A worked case

The payment is `monto=0100 pesos; octubre` (amount=0100 pesos; October). Someone without the key wants it to say more.

1. **Where is the amount?** Counting from 0, `monto=` takes up places 0 to 5. The first digit is in place 6.
2. **What does it say there?** A 0, which ends in `0000`.
3. **Which bit gets flipped?** The one worth 8, to leave `1000`.
4. **Prediction:** the amount will say 8100.

This is real output from the class lab. It shows each byte as two characters, in hexadecimal. The rows are the original text, the ciphertext, the altered ciphertext and what it decrypts to:

```text
texto original:    monto=0100 pesos; octubre
texto cifrado:     43 3c 95 9e ed c6 f4 a2 4c f5 1e 89 e4 94 4b 9b dc 94 c8 d7 25 6a d5 57 bf
cifrado alterado:  43 3c 95 9e ed c6 fc a2 4c f5 1e 89 e4 94 4b 9b dc 94 c8 d7 25 6a d5 57 bf
se descifra como:  monto=8100 pesos; octubre
```

A single byte changed, the one in place 6: `f4` became `fc`. The program decrypted without any error and showed a payment that was tidy and false.

**Check:** AES wasn't broken. Nobody found out the key or read the text. CTR kept its promise, which is that the text can't be read. Detecting changes isn't part of that promise.

## What they had to know

To choose the 8, whoever changed it knew two things: where the digit was and what it said. Neither one needs the key if the format is always the same and the amount is known from somewhere else. Without knowing what it said, they can still change it, but not choose what it turns into.

> **Source:** that in counter mode flipping a bit of the ciphertext flips the same bit of the text, from appendix A of [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), by Morris Dworkin (NIST), [public domain in the U.S.](https://www.nist.gov/open/license#techpubs). Changes: paraphrase, translation and an example of our own. That encrypting this way gives secrecy and not authenticity, and that the CTR nonce isn't secret and must not repeat, from [Symmetric encryption](https://cryptography.io/en/stable/hazmat/primitives/symmetric-encryption/), in the cryptography library's documentation; link only. The case is our own. The output is from `ctr.py`, run on macOS with Python 3.12.8 and cryptography 51.0.1.
