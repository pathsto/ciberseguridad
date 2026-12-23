---
original: 35fa1b322bb1
---
# Two parts to store and one test to run

To compare with your table from reading 2. The backup of `presupuesto.txt` in the place of `visitas.txt` doesn’t open: the info is another. The made-up `visitas.txt` opens, because the public key is enough to make it. Last month’s also opens: it’s genuine and the info doesn’t say when it’s from.

## Why a key with two parts

The workshop’s key is **hybrid**: it joins one from **ML-KEM-768**, designed to resist a quantum computer, and one from **X25519**, an earlier and widely used method. The idea of combining two is that the protection holds if one of the two fails. NIST, the United States standards agency, warns that this also adds complexity and that it’s usually a transitional solution.

The word appears twice with different meanings. In HPKE’s name, “hybrid” means that public-key cryptography is used for the secret and AES for the file. In the key, that two public-key methods are combined.

It matters to do it now: someone can save an encrypted backup today and open it years from now, if a way to do it appears.

## Storing it and putting it back together

The program that creates the key and the one that opens the backups run on different days. In between, the key has to be in a file. The library builds the hybrid key from its two parts, and has no function to save it whole. So **each part** is saved when it’s created:

| | ML-KEM-768 | X25519 |
| --- | --- | --- |
| Private | 64 bytes | 32 bytes |
| Public | 1184 bytes | 32 bytes |

To save, you ask for the bytes of each part:

```python
bytes_mlkem = parte_mlkem.private_bytes_raw()    # 64 bytes
bytes_x25519 = parte_x25519.private_bytes_raw()  # 32 bytes
```

To put it back together, you load each part and join them:

```python
parte_mlkem = MLKEM768PrivateKey.from_seed_bytes(bytes_mlkem)
parte_x25519 = X25519PrivateKey.from_private_bytes(bytes_x25519)
privada = MLKEM768X25519PrivateKey(parte_mlkem, parte_x25519)
```

(`parte` is “part” and `privada`, “private”.) It takes **both**. With just one, or with a part that doesn’t belong, no backup opens. In the practice you complete the same for the public key, where both parts are loaded with `from_public_bytes`.

## Losing it isn’t the same as someone copying it

| | The private key is lost | Someone copies it |
| --- | --- | --- |
| Who opens the backups that already exist | Nobody | The workshop and that person |
| Does creating new keys help? | For the backups to come | For the backups to come |
| Does it fix what was already there? | No. All that’s left is whatever is still unencrypted somewhere | No. You have to treat as read the backups that person could get to |

In both columns, the new key doesn’t touch the past. HPKE says so about the second: if the recipient’s key is exposed, earlier backups can be opened too.

Both can happen together: if the only computer that has it is stolen, the workshop lost it and someone else got it.

## A second copy, and testing it

Against loss, you keep another copy of the private key somewhere else. NIST recommends it for private keys that protect something stored, for as long as what’s stored needs to be opened. It has a cost: each copy is one more place it can be stolen from. Two copies in the same drawer don’t help either, because they’re lost together.

That leaves the **recovery test**. The backup finishing without errors every night only says that it encrypted. To know that it can be recovered you have to do it: take the second copy of the key, open the backups in an empty folder and compare what comes out with the originals.

## To decide without help

Fictional case. An oral storytelling archive records older people. Every night, the recorders encrypt the day’s work with the archive’s public key and upload it to a rented server. The originals are deleted from the recorders after 30 days. The private key is on the office computer. The second copy is on a USB drive, in the drawer of that same desk. There’s a fire and the whole office is lost. The recorders were away on a trip.

Before the check questions, write what can be recovered, what can’t, and which single change you’d make if you could go back. The reading doesn’t solve it.

## To take with you

- The public key encrypts and doesn’t open. That protects the backups, not the originals.
- A backup opening doesn’t say who sent it or that it’s the latest.
- The info field ties the backup to a purpose and a name. It isn’t a secret or a signature.
- The private key is kept in more than one place, and recovery is tested before it’s needed.

> **Source:** what a hybrid solution is after, that it adds complexity and that it’s usually temporary, from §3.2 of [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), and that a private key that opens other keys stored encrypted (*key-transport*) should be backed up while what’s stored is needed, which we apply here to HPKE’s because it does that job, from appendix B.3.8.1 of [SP 800-57 Part 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), both by NIST, public domain in the United States. That what’s encrypted with a lost key can’t be recovered, from “Escrow and Backup”, in [Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html), and that someone can record today to open later, from [Post-Quantum Cryptography](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), both by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes in all four: paraphrased. That exposing the recipient’s key opens what came before, from §§9.1 and 9.7.4 of [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html). The functions and the sizes, from cryptography’s manuals for [HPKE](https://cryptography.io/en/stable/hazmat/primitives/hpke/), [ML-KEM](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mlkem/) and [X25519](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/x25519/). The RFC and the manuals are only linked. The cases are our own.
