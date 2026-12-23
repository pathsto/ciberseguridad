---
original: cce00153b53c
---
# A secret, but with whom?

To compare with your table from reading 2. With one byte changed there's no error, the secrets are different and it shows when the first message doesn't open. With 1087 bytes there is an error: the size is wrong, and no key is needed to see that.

## The relay

The fictional case goes on. Between the boat and the base there's a relay owned by someone else, which receives each message and transmits it again. Whoever runs it can do more than listen: they can **change what it repeats**.

With Diffie–Hellman they do this:

1. The base sends its public key. The relay keeps it and passes the boat **its own**.
2. The boat sends its key. The relay keeps it and passes the base, once again, **its own**.
3. Each party does its calculation, without any error.

The result is two secrets: one between the base and the relay, and another between the relay and the boat. The boat encrypts a message; the relay opens it, reads it, encrypts it again with the other secret and sends it. The base opens it without trouble.

This is called a **man-in-the-middle attack**. Notice what did **not** fail: nobody guessed a number, the messages open and authenticated encryption rejects nothing. The exchange did what it promises: agree on a secret with whoever sent the key. It never said who that was.

A stronger algorithm doesn't change this. With ML-KEM, the relay replaces the only public key, the base's, opens what the boat sent and encapsulates another secret for the base.

## The fingerprint over another channel

You have to check that the key that arrived is the one that left. Since a key is long, what gets compared is its **fingerprint**: a short digest, calculated with a hash. If the key changes, the fingerprint changes.

The base reads out its fingerprint and the boat compares it with that of the key it received. It matters **which way** it's read out:

- **Over the same radio, it's no use.** The relay can change the fingerprint too.
- **Over another channel, it works**: in person, or by phone, with you calling a number you already had. To fool you, someone would have to control both channels at once.

The fingerprint isn't secret. It doesn't matter if someone hears it; it matters that they can't change it. And it's compared **in full**: it's possible to search for another key with the same beginning.

## Each party checks the key it uses

In Diffie–Hellman two keys travel, so there are two fingerprints to compare. In ML-KEM there's only one, the base's. If the boat checks it, it knows whom it encapsulated for. The base, on the other hand, **doesn't know who encapsulated**: its key is public and anyone can use it. That takes another proof, such as a signature from the boat.

On the internet nobody makes a phone call to open a page. That job is done by **certificates**: a signature that ties a name to a public key. The idea is the same: besides agreeing on a secret, you have to check with whom.

## To decide without help

Fictional case. An aquarium has a tablet at each tank. The main office publishes an ML-KEM-768 key. When each tablet is installed, a person compares the full fingerprint with the one engraved on a plaque, in the main office's room. Then the tablet encapsulates a secret and starts sending temperatures.

Before the check, write down what the tablet knows about the main office and what the main office knows about the tablet. The reading doesn't solve it.

## Takeaways

- With public keys, two parties agree on a secret that someone who only watches doesn't get, if the size and the algorithm are the right ones.
- ML-KEM does Diffie–Hellman's job with another mechanism. An altered encapsulated secret gives no error: it gives another secret.
- That the messages open doesn't say whom you agreed with.
- The fingerprint is compared in full and over a channel that whoever is in the middle doesn't run.

> **Source:** the person in the middle with two separate agreements, adapted from [Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange), “Security and practical considerations,” by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The fingerprint, why it's compared over another channel and why every character is checked, adapted from [Key Verification](https://ssd.eff.org/module/key-verification), by the Electronic Frontier Foundation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That the other party has to be authenticated separately with ML-KEM too, from [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html)'s post-quantum guide, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own cases.
