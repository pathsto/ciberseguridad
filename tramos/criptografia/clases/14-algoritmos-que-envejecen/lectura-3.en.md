---
original: 6f542ec86b47
---
# Changing version and closing the old one

To compare with your table from reading 2. The newsletter signed with Ed25519 is **planned**: it’s pre-quantum public key and it hides nothing. The key agreed with `X25519MLKEM768` is **noted and left**: it’s already post-quantum.

## The version number

The team signs a **record** for each find. It wants to move from Ed25519, an elliptic curve, to ML-DSA-65. So that whoever receives it knows which algorithm to verify with, each record says its version. The names are in Spanish, as in the lab: `datos` is the data and `firma`, the signature.

```text
{"version": 1, "datos": "ficha 3: costilla, capa 2", "firma": "9ae1…"}
{"version": 2, "datos": "ficha 6: vértebra, capa 3", "firma": "07bc…"}
```

During the change, both kinds will arrive. The base looks at the number, picks the algorithm and verifies the signature. It works.

## The door left open

Imagine that a few years from now someone learns to forge Ed25519 signatures. The team already signs everything with ML-DSA. Is it safe?

No, if the base **still accepts** version 1. The attacker doesn’t touch version 2. They write a false record, put `"version": 1` on it and sign it with what they know how to break. The base reads “1”, verifies with Ed25519 and accepts it.

The version number **was chosen by whoever put the message together**. It’s the same problem as the key that comes inside the message, from class 11.

When two programs negotiate which algorithm to use, this is called a **downgrade attack**: someone influences the choice so that the weak option comes out. In a file there’s no negotiation, but the idea is the same. Security is that of the **weakest version still accepted**, not that of the newest one.

## The receiver has its own list

The solution is a list of **allowed versions**, which is in the receiver’s program and not in the message:

1. Is the record’s version on my list? If it isn’t, it’s rejected, even if the signature passes.
2. Does the signature pass, with that version’s algorithm?

During the change the list is `{1, 2}`. Afterwards, `{2}`. The security change happens on the day the 1 is removed, not on the day the 2 is added.

And what if version 2 also signed the number “2”? It’s a good thing to do: that way nobody can change the label on a good record. But it doesn’t stop a false record made from scratch in version 1.

## The order of the change

| Step | What’s done | If it’s skipped |
| --- | --- | --- |
| 1 | The receiver learns to read version 2 | New records are rejected |
| 2 | The senders move to 2, one by one | Someone is still sending 1 |
| 3 | The old archive is converted | The old records stop passing |
| 4 | The 1 is removed from the list | The door is left open |

Step 4 needs a **date and an owner**. Without them, “for compatibility” lasts for years.

## Converting isn’t signing everything again

To move an old record to version 2 you have to sign it again. Before that, you have to verify the old signature. If it doesn’t pass, converting it would put a new, valid signature on something nobody knows who wrote.

And there’s a time to do it: while the old signature still means something. The day anyone can forge version 1 signatures, one passing won’t prove a thing.

## With secret data it isn’t enough

With signatures, rejecting version 1 stops the false record. With **encryption** it’s different. If someone sends a secret in the old version and the receiver rejects it, the secret **has already travelled** badly protected, and may have been recorded. What protects you there is the **sender** no longer using the old one.

## To decide without help

Fictional case. A snail farm has eight scales that send signed weighings. Seven already sign in version 2. The eighth can’t be updated, and its replacement arrives in three months. The receiver’s list says `{1, 2}` for all of them.

Before the check, write down what someone who can forge version 1 signatures can do today, and what you’d change without waiting the three months. The reading doesn’t solve it.

## To take away

- An inventory says where each algorithm is, what it protects and until when. Without the date you can’t decide.
- First you replace the pre-quantum public key that protects long-lived secrets. AES-256 isn’t on that list.
- For each deadline you note who asks for it and whom it binds; for each piece of news, whether the source states, infers or recommends.
- The change is finished when the receiver stops accepting the old version.

> **Source:** the downgrade attack and why the choice of algorithm has to be protected, from §3.2.3 of [CSWP 39-upd1](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf), by Elaine Barker and colleagues, NIST, public domain in the United States. Updating those who verify before those who sign, keeping access to old material and putting a date on each exception, adapted from stages 3 to 5 of [Post-Quantum Cryptography](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: paraphrased, and applied to a file, which is our own addition. The format and the cases are our own; the signatures are made up and cut short.
