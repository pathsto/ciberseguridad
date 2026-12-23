---
original: ff1f7ef76390
---
# Encrypting without being able to open

## The laptop that travels

Fictional case. A workshop restores pipe organs, the large instruments some churches have. Odilia travels with a laptop and notes down measurements, quotes and visits. In the visits she writes sensitive things: “the key is under the flowerpot”.

Every night, a program makes a backup of those files and leaves it in a shared folder. More people have access to it, so the backup is encrypted. The laptop spends the week in cars and guesthouses: it can get lost or end up in someone else’s hands.

With ordinary authenticated encryption there’s **a single key**: the one that encrypts also opens. If the laptop has to encrypt, it carries that key. Whoever ends up with it opens every backup, last year’s included.

## One key to encrypt and another to open

The workshop creates two keys together:

- The **public key** encrypts. It goes on the laptop and anyone can see it.
- The **private key** opens. It stays in the workshop.

There’s no known practical method for getting the private key from the public one. So the laptop can make a backup and can’t open it afterwards, not even the one it made a minute ago.

| | A single key | A key pair |
| --- | --- | --- |
| What the laptop carries | The key that encrypts and opens | Only the public one |
| Who opens the backups | The laptop and the workshop | The workshop |
| What whoever keeps the laptop can open | Every backup | None |

## What’s inside a backup

This class uses **HPKE** (*Hybrid Public Key Encryption*), a public specification that joins three known pieces:

1. The public key is used to create a single-use secret, which is left **encapsulated**: only the private key recovers it.
2. A key is calculated from that secret: it’s said to be **derived**.
3. That key encrypts the file with **AES-GCM**, which is authenticated encryption: if something changes, it doesn’t open.

The backup carries both things stuck together: the encapsulated secret and the encrypted file. Since the secret is new each time, two backups of the same file come out different. This is real output from the lab. It says that the text is 49 bytes long and the backup 1185, and that two backups of the same text aren’t equal (`False`):

```text
El texto mide 49 bytes. La copia mide 1185
Cifré dos veces el mismo texto. Las dos copias son iguales: False
```

The extra 1136 bytes are always the same amount: 1120 for the encapsulated secret and 16 for the AES-GCM check. That’s why whoever sees the backup doesn’t read the file, but knows how long it is.

## A solved case

On Thursday the laptop is stolen. What does whoever has it get?

| What’s there | Can they read or use it? | Why |
| --- | --- | --- |
| This week’s files, unencrypted on the laptop | **They read them** | The program encrypts the backups, not the originals |
| The backups in the shared folder | They can’t open them | The private key is missing, and it was never on the laptop |
| Last month’s files, already deleted from the laptop and left only as backups | They can’t read them, if they were really deleted | What they have is encrypted backups |
| The public key | They can use it | It’s for encrypting files for the workshop |

The first row is the one people forget most. Encrypting for the workshop protects the backups. The originals need another protection, such as encrypting the laptop’s disk. And if someone already controls the laptop while Odilia works, they read the files before they’re encrypted.

The last row looks harmless. The next reading shows why it isn’t entirely.

Before the check questions, cover the tables and say from memory what this design protects and what it doesn’t.

> **Source:** the three pieces, that each encryption uses a new secret and that the file’s length isn’t hidden, from the abstract and §§9.7.4 and 9.7.6 of [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html). The use with a public key and that two backups of the same text come out different, from [HPKE](https://cryptography.io/en/stable/hazmat/primitives/hpke/), from the cryptography library. Both are only linked. The case is our own. The output is from `primera_copia.py`, from this class’s lab, trimmed.
