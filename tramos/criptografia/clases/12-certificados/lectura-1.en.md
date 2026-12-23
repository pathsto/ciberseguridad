---
original: 87a5ef0bbe6b
---
# Who may sign

## The loft's clock

Fictional case. A league organizes homing pigeon races. In each loft there's a clock that notes what time each bird came back and **signs** the sheet. The League's race desk receives sheets from hundreds of clocks it has never seen.

A reminder from class 11. A digital signature uses two keys that are created together: the **private** one signs and the **public** one checks. The private one stays inside the clock. The public one is handed out.

A signature that passes says it was made by whoever has the private key of that pair. It doesn't say whose pair it is. That's what the **certificate** is for: a short document that ties a **name** (`reloj-07`) to a **public key**, and that carries the signature of someone who answers for that tie. That someone is a **certificate authority** (CA). (`reloj` means clock, and `norte`, north. Names in the lab stay in Spanish.)

In class 11, the key came from a list the agent already had. With hundreds of clocks, keeping that list at every desk is a lot of work. With certificates, the desk needs to trust one authority and know how to check what it signed.

## A chain of three

The League uses three steps:

| Certificate | Signed by | What it's for |
| --- | --- | --- |
| `raiz` (root) | `raiz`, itself | It's the starting point. Its key is kept switched off and used a few times a year |
| `norte` | `raiz` | Signs the clocks in the north zone, every week |
| `reloj-07` | `norte` | Signs sheets |

Since nobody answers for the root, the desk has it saved beforehand and received it another way. That's called a **trust anchor**. `norte` is an **intermediate** authority: if something happens to its key, it gets replaced without changing the root at every desk.

To accept `reloj-07`, the desk builds the **chain**: from the clock to `norte` and from `norte` to the root, signature by signature. The clock has to bring `norte`'s certificate. It's fine that it comes from outside: if the root didn't sign it, the chain doesn't get there.

## Signing isn't having permission

`reloj-07` has a private key. With it, it can sign anything, including a certificate for `reloj-99`. That signature will be properly made, and the chain `reloj-99` → `reloj-07` → `norte` → `raiz` reaches the root. So can anyone who receives a certificate hand out others?

No, because whoever signs also writes **limits** inside the certificate. There are three:

| Limit | In `norte` | In `reloj-07` |
| --- | --- | --- |
| Is it an authority? | `CA:TRUE` | `CA:FALSE` |
| How many authorities can there be below it? | `pathlen:0`: none | Doesn't apply |
| What is the key used for? | Signing certificates and lists | Signing data |

The first two go in a field called **basicConstraints**. The third, in **keyUsage**. They're written by the authority, not by whoever requests the certificate, and the signature covers them: if the clock changes `FALSE` to `TRUE`, `norte`'s signature stops passing.

These limits don't hold anyone's hand back. The clock signs anyway. The one who enforces them is **whoever verifies**.

## A worked case

`reloj-99` arrives, signed by `reloj-07`. The desk has the root, and it was sent the certificates of `norte` and `reloj-07`.

1. **Does it reach the root?** Yes, and all three signatures are fine.
2. **Was each of the signers allowed to sign?** `raiz` and `norte` say `CA:TRUE`. `reloj-07` says `CA:FALSE`. **It's rejected.**
3. **What would change the decision?** `norte` signing `reloj-99`. One more signature from `reloj-07` wouldn't.

## Why these keys are P-384

For signing, in this stage we use **ML-DSA**, designed to also resist a large quantum computer. In this class we work with files from OpenSSL, a program widely used to make certificates. OpenSSL has had ML-DSA since version 3.5, and many machines have an earlier one: Ubuntu 24.04 comes with 3.0. That's why we use **P-384**, an elliptic curve, **for now**.

P-384 **is not post-quantum**: it will have to be replaced. In October 2026, NIST, the United States standards agency, published a timeline: it deprecates signatures of this kind after 2030 and stops allowing them in its standards after 2035. On December 3 it asked for the change to be sped up and announced more aggressive deadlines. When writing this class, on December 23, we didn't find that it had published them. The rules you're about to see, who may sign and how it's cancelled, are the same with either algorithm.

Before the check, cover the tables and say from memory who writes the limits and who enforces them.

> **Source:** what `CA`, `pathlen` and the key's use say, and that with `CA:FALSE` that key must not be used to check certificates, from §§4.2.1.3 and 4.2.1.9 of [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html). How the chain is built and what an anchor is, from [openssl-verification-options](https://docs.openssl.org/3.5/man1/openssl-verification-options/). Since when OpenSSL has had ML-DSA, from its [change log](https://github.com/openssl/openssl/blob/master/CHANGES.md). All three are only linked. The timeline, from §4.1.1 and table 2 of NIST's [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), and the request to speed up, from its [statement](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security): both are public domain in the United States. The case and the tables are our own.
