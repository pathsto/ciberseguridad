---
original: 89bfd9de5a6b
---
# Three questions before the tool

## The request is almost never the problem

Fictional case. A cooperative harvests seaweed on the coast. Delia runs the office; Rufino, the boat. Rufino asks: “Encrypt the map of the beaches with the most seaweed.” It's a request with the tool already chosen, and we still don't know what he wants to prevent.

Before choosing, you answer three questions:

1. **What has to happen?** That nobody outside reads it, that a change gets noticed or that people can check who it comes from. Each one is a different **property**.
2. **Against whom?** A bad signal that cuts the file short, someone who changes it on purpose, someone who already works with you. They can't all do the same things.
3. **Who may hold a key?** A **key** is a secret piece of data the tool uses. What matters is who has it, who doesn't and whether any of those who have it shouldn't be able to pass for someone else.

## The properties

| Property | What it promises | Example |
| --- | --- | --- |
| **Confidentiality** | Only whoever has the key can read it | The members' bank accounts |
| **Integrity** | If it changed, it shows | The tide table people download |
| **Source authentication** | You can check who it comes from | The notice that a beach is closed |

They don't come together. A notice can be public and need an origin you can check. A file can be encrypted and nobody notice that it was changed.

Look too at what integrity promises: that the change **shows**. It doesn't prevent it.

## Encoding doesn't protect

**Encoding** is writing the same data in another form, with a rule everyone knows. **Base64** writes any file using only letters, numbers and a few signs, so that it gets through places that accept nothing but text. `Algas` (seaweed) ends up like this:

```text
QWxnYXM=
```

It looks like a secret, but there's no key: anyone can apply the rule backwards. It's for the data to **arrive**, not for it to be protected.

## A solved case

Back to Rufino's map.

1. **What has to happen?** You ask him, and he says he sends it from the boat through a message group that also has people from other companies. He doesn't want them to read it. Besides, if someone changes it, people would go to the wrong beach. That's two properties: confidentiality and integrity.
2. **Against whom?** People who can see the message and resend a changed one. It isn't a fault in the signal.
3. **Who may hold a key?** Rufino and Delia. Both make and read maps, and neither distrusts the other. They can have the same one.

**The decision:** authenticated encryption, a tool that with a single key prevents reading and reveals changes. The next reading compares it with the others.

**What's left uncovered:** someone resending an old map, which was properly made. And if the phone with the key gets lost, whoever finds it can read the maps.

Rufino had asked to “encrypt”, and encrypting is what they ended up doing. But now you know why, and something he hadn't said came up: the changes.

> **Source:** the properties, from §§4.1 and 4.2 of [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), by Elaine Barker, NIST, public domain in the U.S. Changes: summary and our own examples. That Base64 gives no confidentiality, from §12 of [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648.html), which is only linked. The three questions and the case are our own.
