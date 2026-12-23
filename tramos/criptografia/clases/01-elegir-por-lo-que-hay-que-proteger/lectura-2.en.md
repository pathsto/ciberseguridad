---
original: caafa70cee05
---
# What each tool promises

## Five tools

| Tool | Which key it uses | What it gives | What it doesn't |
| --- | --- | --- | --- |
| **Encoding** | None | The data fits where only text gets through | Any protection |
| **Hash** | None | A change shows, if the reference hash is safe | Anyone computes it, including whoever changed the data |
| **MAC** | One, shared | A change made without the key shows | It hides nothing, and doesn't say which of those with the key made it |
| **Authenticated encryption** | One, shared | The same as a MAC, and it can't be read without the key | It doesn't say which of them made it either |
| **Signature** | A pair: one private and one public | A change shows. Anyone can check, and only whoever has the private one signs | It hides nothing |

- A **hash** is a short result computed from the content. If the content changes, so does the hash, except for a coincidence that, with a good one, nobody knows how to find. In the practice you'll use one called SHA-256.
- A **MAC** (*message authentication code*) is like a hash, but you need a key to compute it. Whoever receives it computes it again with the same key and compares.
- **Authenticated encryption** hides the content and, if something doesn't match when it's opened, it warns and hands over nothing.
- A **digital signature** uses two related keys. The **private** one signs, and a single party keeps it. The **public** one checks, and is given to anyone. It isn't a picture of a signature on paper.

## The question that separates a MAC from a signature

With a MAC, **whoever can check can also make one**: both things are done with the same key. That's fine if everyone who has it trusts each other. It doesn't work in two cases:

- many people check, and nobody in that group should be able to make one;
- you have to show someone else which of the two who have the key made it.

That's where you need a signature.

## If two are enough, the one that asks for less

To check a notice between two people who trust each other, a signature works too. But it adds a pair of keys to look after without covering anything that was asked for. In this class we use a simple rule: **of those that meet the whole request, the one that needs the fewest keys**. First none, then a shared one, then a pair. If they tie, like a MAC and authenticated encryption, the one that doesn't add something nobody asked for.

It's a rule for deciding, not a ban. If you choose a bigger one, write down what it adds.

## A case to complete

Fictional case. The plant that dries the seaweed writes down each batch's moisture in a file and sends it to the office. The moisture isn't secret. The file goes through the computer of a carrier, who charges more if the batch is listed as dry. Dante, from the plant, proposes: “We put its hash next to the file. If someone changes it, Delia recomputes it and finds out.”

1. **What has to happen?** A change to the moisture has to show.
2. **Against whom?** Someone who can write to the file, and also to the hash that goes next to it.
3. **Who may hold a key?** Dante and Delia. The carrier, no.

So the proposal isn't enough, because whoever changes the file can also ___.

Think about how the sentence ends and which tool you'd solve it with. You'll answer it in the check.

> **Source:** what each tool gives, and that whoever checks a MAC can also compute it, from §§4.2 to 4.2.3 of [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf); authenticated encryption, from its §4.3. It's by Elaine Barker, NIST, public domain in the U.S. Changes: summary and our own table. That nothing is handed over when something altered is opened, from §2.2 of [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), which is only linked. The rule of choosing the one that asks for the fewest keys and the case are our own.
