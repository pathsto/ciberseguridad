---
original: 84035233d4d8
---
# Encrypting and checking at once

## A code that only the key can produce

Something has to say whether the ciphertext is the one that was stored. That something is a **MAC** (message authentication code): a short code computed from a key and a message. Whoever has the key computes it again and compares. If the message changed, it doesn't match. Someone without the key can't produce the code that belongs to another message.

An ordinary hash isn't enough. It has no key, so whoever changes the file can recompute it and replace both.

## Both things in one operation

**Authenticated encryption** encrypts and computes that code in a single operation. This class uses **AES-GCM**. Inside, it encrypts with a variation of CTR and adds 16 bytes, the **tag**, which do the job of the MAC.

| | Goes in | Comes out |
| --- | --- | --- |
| **Encrypt** | key, nonce, text, associated data | ciphertext with its tag |
| **Decrypt** | key, nonce, ciphertext with its tag, associated data | the text, **or** a rejection |

The next reading explains associated data. For now it stays empty.

Look at the last cell. There's no third result, such as “the text, but doubtful.” If something doesn't match, nothing is handed over.

The nonce isn't secret and is stored next to the ciphertext. It has to be different every time you encrypt with the same key. Repeating it can ruin the protection, including the tag's. In the lab, 12 random bytes are generated for each encryption.

## What it looks like in Python

The `cryptography` library signals a rejection with an **exception**: a signal that stops the program at that point, unless the code says what to do with it. This one is called `InvalidTag`.

```python
try:
    texto = AESGCM(clave).decrypt(nonce, cifrado, None)
except InvalidTag:
    print("RECHAZADO")
```

Here `texto` is the text, `clave` the key, `cifrado` the ciphertext and `RECHAZADO` means “rejected.” `try` means “attempt this.” If `InvalidTag` appears, the rest is skipped and what's in `except` runs. The variable `texto` receives nothing. The `None` at the end says there's no associated data.

## A worked case

The office encrypts `monto=0100 pesos; octubre` with AES-GCM. Someone flips the same bit as before, in place 6.

1. **Did the ciphertext change?** Yes, one byte.
2. **Does the tag belong to what's there now?** No: it was computed with the original ciphertext.
3. **Can they give it the right tag?** They need the key.
4. **Prediction:** a rejection, and no amount on the screen.

```text
RECHAZADO: InvalidTag. No hay ningún texto para mostrar.
```

The second sentence says “There's no text to show.”

## To complete

The first row is solved. Complete the others with “opens” or “rejected,” and the reason:

| What happened before opening | Result and why |
| --- | --- |
| A byte of the ciphertext changed | Rejected: the tag belonged to another ciphertext |
| A byte of the tag changed, and the ciphertext stayed intact | … |
| The nonce of another record is used | … |
| The whole record was copied, untouched, to another folder | … |

## What a result says and what it doesn't

- **A rejection** says that something doesn't match: the key, the nonce, the ciphertext, the tag or the associated data. It doesn't say which, or whether it was an attack or a mistake.
- **Opening** says that someone with the key encrypted exactly that. It doesn't say who, if several people have the key. Nor does it say it's the latest thing they stored.

That's why a rejection isn't covered up. If the program carries on with an old or made-up value, it gives back to whoever made the change part of what the tag had taken away.

> **Source:** the four inputs and the single output, from §§2.1 and 2.2 of [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html). That GCM uses a variation of counter mode, from §5.3 of [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), by Morris Dworkin (NIST), [public domain in the U.S.](https://www.nist.gov/open/license#techpubs); what's lost when the nonce repeats, from its appendix A, and what each result assures, from B. The 16 bytes of the tag, and that `InvalidTag` also appears if the key, the nonce or the associated data are different, from [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), in the cryptography library's documentation. The RFC and the documentation are link only; the SP was paraphrased. The case is our own, and the output is from `gcm.py`, in this class's lab.
