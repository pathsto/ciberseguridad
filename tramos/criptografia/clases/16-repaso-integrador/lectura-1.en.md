---
original: 79739c64f2fb
---
# First the need, then the piece

## A workshop that already knows the names

Fictional case. A workshop makes neon signs. One person draws, another bends the glass and a computer keeps the designs. The owner read about security and turns up with a list: “I want AES, a signature, a certificate and something post-quantum.”

Those are names of pieces. The first thing is missing: **what has to be true**, and **against whom**. With that, the piece almost chooses itself.

## Four questions

1. **Who mustn't read it?** If nobody reading it is a problem, you don't encrypt it.
2. **Who writes it and who checks it?** If they're the same person or the same machine, one key is enough. If whoever checks it mustn't be able to forge it, you need a signature.
3. **How does the key reach each of them?** A shared secret key travels by a secure route. A public one can be handed out, but you have to check whose it is.
4. **How long does it have to last?** A one-week secret and a twenty-year one don't ask for the same thing.

## What each piece gives, and what it doesn't

It's the whole stage in one table. The third column is the one people forget:

| Piece | Good for | Doesn't say |
| --- | --- | --- |
| Hash | Comparing with a reference nobody could touch | Who made the file |
| MAC | Knowing that someone with the key wrote it | Which of those who have it, or whether it's new |
| Authenticated encryption, such as AES-GCM | Keeping it from being read and making a change noticeable | Whether it's the latest, or belongs somewhere else |
| Slow function with a salt | Making it costly to try passwords | Anything, if the password is the first on the list |
| Deriving keys | Separating uses from one strong secret | It doesn't make a weak secret strong |
| HPKE, with the recipient's public key | Letting someone encrypt who can't open it afterwards | Who sent it, in Base mode |
| Signature | Which key approved these bytes | Whether it's correct, current or already used |
| Certificate | Whose a key is, according to an authority | Whether it was revoked, when nobody consults that |

## Do you need public keys?

With a single secret key, the computations are fast. The problem is handing it out: if many people have to talk in pairs, it takes many keys. Public keys solve the handing out and are slower. That's why they're combined: the public ones to sign and to agree on a key, and that key to encrypt the data. HPKE does this internally.

Sometimes public keys are unnecessary. A guide from NIST, the US standards body, names three situations: when the parties already share keys securely, when a single authority manages all of them, and when there is a single person. You'll read it in the practice.

## A worked case

The workshop makes three requests:

| Request | Answers | Choice | Left uncovered |
| --- | --- | --- | --- |
| The computer saves the designs on an external disk, which spends the night in a shared shed. The same computer opens them | Nobody in the shed may read them. The same machine writes and opens | **AES-GCM**, with the key off the disk and a second copy of that key somewhere else | Someone breaking or hiding the disk |
| Any customer has to be able to check that the workshop issued a warranty | It isn't secret. Many people check it, and nobody else may forge it | **A signature**, with the public key published where customers already trust | Whether the sign is any good |
| Knowing whether a file was damaged when copied to a USB stick | It isn't secret and nobody is attacking | **A hash** | A deliberate change by someone who also changes the hash |

In the first one, HPKE would work too. It adds nothing: the same machine would have both keys. None of them needed a certificate: whoever checks already knows where to get the key.

**The extra piece isn't free.** It brings another key to look after, another possible mistake and a false sense of calm.

> **Source:** that secret keys are faster and that more of them are needed when there are many relationships, that the two are combined and the three situations where public keys aren't needed, from §4.5 of [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), by Elaine Barker, NIST, public domain in the United States. Changes: paraphrase. That HPKE's Base mode doesn't prove who sent it, from §9.1 of [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html), link only. The four questions, the case and the tables are our own.
