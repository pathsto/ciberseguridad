---
original: 11cd261de4b2
---
# The same job with another mechanism

## Why not stay with Diffie–Hellman

A powerful enough quantum computer could find Diffie–Hellman's kept numbers even if they're enormous. None like that is known today. The problem is that someone can **record today** what goes over the radio and open it when one exists.

**ML-KEM** is a standard from NIST, the United States institute for technical standards, designed to withstand that attack as well. The practice uses ML-KEM-768, the size NIST recommends by default. Many systems combine it with an earlier method, so as not to depend on just one.

## It isn't a bigger Diffie–Hellman

Both serve the same purpose: ending up with a secret that someone who only watches doesn't get. The route is different. ML-KEM is a **key encapsulation mechanism** (KEM):

1. The base generates a key pair and **publishes one of them**.
2. The boat uses that public key. Two things come out of that operation: a new secret, which it keeps, and the **encapsulated secret**, which it sends.
3. The base opens what arrived with its private key and gets the same secret.

| | Diffie–Hellman | ML-KEM |
| --- | --- | --- |
| Who publishes a key? | Both parties | Only one |
| Where does the secret come from? | From a calculation each one does | One party creates it and sends it encapsulated to the other |
| What can be seen on the way? | Two public keys | One public key and one encapsulated secret |

In Python, with the `cryptography` library:

```python
privada = MLKEM768PrivateKey.generate()                      # the base
secreto_barco, encapsulado = privada.public_key().encapsulate()  # the boat
secreto_base = privada.decapsulate(encapsulado)               # the base
```

The documentation calls the encapsulated secret the *ciphertext*. It's always 1088 bytes long, and the public key, 1184. A byte is a number from 0 to 255.

## If what travels changes

The boat sends the encapsulated secret and a byte changes on the way. You'd expect an error, and there isn't one. The standard asks for the opposite: the base gets **another secret**, which looks nothing like the boat's, and no warning. It's called **implicit rejection**.

When does it show, then? When the secret is used. Messages are encrypted with **authenticated encryption**, a way of encrypting that rejects whatever doesn't open properly. With two different secrets, the first message is rejected. In `cryptography`, that rejection is called `InvalidTag`.

## From the secret to the key

It's better not to use the secret directly for everything. **HKDF** is a function that, from a strong secret, draws separate keys, one for each use. You pass it a text that says what the key is for, such as “whale watching: messages.” With another text you get another key. The program in the practice does it this way.

## To complete

Copy the table. The first row is solved. Complete the others before the check:

| What happened on the way | Does `decapsulate` give an error? | Do both parties have the same secret? | When does it show? |
| --- | --- | --- | --- |
| Nothing | No | Yes: it's the one the boat created | There's nothing to notice |
| A byte of the encapsulated secret changed | No, because the standard asks for… | | |
| The last byte was lost: 1087 arrived | | There's no secret at the base | |

For the last one, think about whether the base can tell without using any key.

> **Source:** the quantum risk, that things are recorded today to be opened later, the recommended size and that it's usually combined with another method, adapted from the [Post-Quantum Cryptography Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary. The steps, the sizes (table 3) and implicit rejection (§6.3), from NIST's [FIPS 203](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf), in the public domain in the United States. The use in Python, from [ML-KEM key encapsulation](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mlkem/), and what HKDF's text is for, from §3.2 of [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html): both are link only.
