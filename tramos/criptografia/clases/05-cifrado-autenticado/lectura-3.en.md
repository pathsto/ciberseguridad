---
original: 106c923b8370
---
# What has to be read and can't change

## The team on the label

The fictional case continues. The office sends encrypted messages to its teams over a radio. Whoever runs the radio doesn't have the key, but needs to know which team to pass each message to. So the message carries an unencrypted label: `cuadrilla=3` (team=3).

If the label is loose next to the ciphertext, anyone can change it and the message still opens, because the tag didn't take it into account.

**Associated data** solves that. It's data that goes into the computation of the tag and **isn't encrypted**. When encrypting, you pass `cuadrilla=3`. When decrypting, you have to pass the same bytes. If they aren't equal, it's rejected.

| | Can it be read without the key? | Does a change get noticed? |
| --- | --- | --- |
| Text | No | Yes |
| Associated data | **Yes**, if it's stored or sent | Yes |
| A loose label, not passed when encrypting | Yes | **No** |

## Three things that get confused

- **It isn't a place for secrets.** It's in plain view.
- **It doesn't come inside the ciphertext.** The library neither stores it nor returns it. Whoever opens has to get it on their own.
- **Having it isn't enough.** It protects only what was passed. If the team was passed and the date wasn't, the date is still loose.

## Where does it come from when opening?

Whoever opens can take that data from two places, and they don't mean the same:

- **From what they already know.** Team 3 always opens with `cuadrilla=3`. A message for team 5 is rejected.
- **From what came with the message.** The program reads the label and uses it. If it opens, the label is genuine: it's the one set by whoever encrypted. What's left to ask is whether it's **the one that was expected**.

In the second case, if the program was looking for something in particular, it has to compare. If it wasn't expecting anything, and only wants to know where the message goes, the verified label is enough.

## How it's written

In `cryptography`, associated data is the third argument of `encrypt` and of `decrypt`. It goes in bytes, and `.encode()` turns a text into bytes:

```python
cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), "cuadrilla=3".encode())
texto = AESGCM(clave).decrypt(nonce, cifrado, "cuadrilla=3".encode())
```

It has to be equal byte by byte: `cuadrilla=3` and `cuadrilla = 3` aren't. If there are several values, write them with their name and a separator, such as `cuadrilla=3;dia=12` (team=3;day=12). Stuck together, `1` and `12` would give the same as `11` and `2`.

## Decide without help

Fictional case. A furniture warehouse keeps in a file one encrypted record per storage box, with what's inside it. Next to each record there's a visible label with the box number, and that number went in as associated data. A customer at the counter asks to see box 8.

Before the check, write down which two numbers the program has at hand, which one you'd use to open and what would happen if someone had swapped two records along with their labels. The reading doesn't solve it.

## To take with you

- That a text can't be read doesn't mean it can't be changed.
- Authenticated encryption hands over the text or a rejection. A rejection isn't covered up.
- Associated data can be read and can't be changed without notice. It protects only what was passed.
- Opening says that someone with the key made it. Whose it is has to be checked by whoever opens.

> **Source:** what associated data is for, and that it's authenticated without being encrypted, from §2.1 of [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html); that it has to be given again when decrypting, from its §2.2. How it's passed in Python, from [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), in the cryptography library's documentation. Both are link only. The cases and the way of writing several values are our own.
