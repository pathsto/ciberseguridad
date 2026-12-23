---
original: b584a0a7b651
---
# Where it is, what it protects and until when

## What gets recorded today

Fictional case. A paleontology team works in a valley. It has found places with fossils that it will dig up little by little, over almost twenty years. The coordinates have to stay secret until 2045: if they become known, someone may get there first.

The team encrypts those coordinates. Nobody can read them today. But someone can **keep an encrypted copy** and wait for a way of opening it to appear. That’s called “harvest now, decrypt later”.

The way that causes most concern is a large quantum computer. It could break the most widely used **public-key** algorithms. None like that exists today, and nobody knows for certain when there will be one. That’s why the useful question isn’t “is it broken?” but “how long does it have to hold?”.

An algorithm is chosen with a date on it.

## Three families

| Family | Names you’ll come across | Against a large quantum computer |
| --- | --- | --- |
| **Pre-quantum** public key | RSA, Diffie–Hellman and elliptic curves: ECDH, X25519, ECDSA, Ed25519, P-256, P-384 | It would break them |
| **Post-quantum** public key | ML-KEM, for agreeing on keys; ML-DSA and SLH-DSA, for signing | Designed to resist it |
| No public key | AES, SHA-256, HMAC | Much less affected: keys and hashes of a good size are enough |

The first row is the one that has to be replaced. **AES-256 isn’t in that row.**

ML-KEM does the job of Diffie–Hellman: two parties end up with the same secret without having sent it in plain sight. Many programs combine it with X25519 and call it `X25519MLKEM768`. The secret stays protected as long as either of the two holds, so it counts as post-quantum.

## What gets written down

An **inventory** has one line per **use**, not per program. A single file can have two uses. Each line has:

- **where** it is and which **algorithm** it uses;
- **what it protects**: that it can’t be read, or that you know who made it and that it hasn’t changed;
- **until when** that protection has to last;
- **who** is responsible.

## The rule

Answer in order and stop at the first yes:

| | Question | Decision |
| --- | --- | --- |
| 1 | Is it pre-quantum public key, and does it protect data that must stay secret after 2030? | **Replace now** |
| 2 | Is it pre-quantum public key, for anything else? | **Plan**, with a date and an owner |
| 3 | Is it something else? | **Note it and leave it**, and say when it’ll be looked at again |

If a piece of information is missing, you don’t guess: the decision is to **find it out**.

The rule belongs to this class. It puts a single change in order, the move to post-quantum. An algorithm already known to be breakable for what it’s used for, such as MD5 in a signature, falls outside it: it’s changed now, and that’s the reason.

## A worked case

The **coordinates archive** is on a rented server. Each file is encrypted with AES-256-GCM, with a key of its own. That key travels with the file, encrypted with the RSA-2048 public key of Delfina, who looks after the data.

That’s two uses:

| Use | Protects | Until | Decision |
| --- | --- | --- | --- |
| AES-256-GCM encrypts the coordinates | That they can’t be read | 2045 | **Note it and leave it**: it isn’t public key |
| RSA-2048 encrypts each file’s key | That they can’t be read, indirectly: whoever opens the key opens the file | 2045 | **Replace now**: it’s pre-quantum public key, and what it protects must stay secret after 2030 |

The second line is easy to miss. Whoever looks at the file sees “AES-256” and feels reassured. But to read the coordinates it’s enough to break the weakest link, and that’s RSA.

Replacing it protects the copies made from now on. The ones someone may already have taken are still under RSA. That’s why it’s best to do it soon and to write down what was left exposed.

## The date doesn’t come from the algorithm

The same RSA-2048 could be protecting the camp’s menu, which nobody will care about next week. There the rule says “plan”. The algorithm is the same; what changes is how long the secret has to last.

Before the check, cover the rule and say from memory which two things have to be true to replace now.

> **Source:** that no such computer exists yet, “harvest now, decrypt later” and that what counts is how long the secret has to last, from §3 of [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), by Dustin Moody and colleagues, NIST, public domain in the United States. That symmetric algorithms and hashes are much less affected, from the introduction to its tables 6 to 8. What goes into an inventory, that copies already taken can’t be protected afterwards and that a hybrid secret holds while either of the two holds, adapted from [Post-Quantum Cryptography](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), stages 1 and 2, by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That MD5 is no good in a signature, from §2 of [RFC 6151](https://www.rfc-editor.org/rfc/rfc6151.html), which is only linked. Changes: paraphrased. The case is our own. So is the rule: it takes the year 2030 from IR 8547.
