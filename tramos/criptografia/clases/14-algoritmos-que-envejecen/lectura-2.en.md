---
original: 5ec0b854162b
---
# Who asks for the deadline and whom it binds

## Two words that aren’t the same

In October 2026 NIST, the United States standards agency, published IR 8547, with a timeline for leaving pre-quantum public-key cryptography behind. It uses two words with a precise meaning:

- **Deprecated**: it may be used, but there’s a risk. Whoever owns the data examines it and decides whether to continue.
- **Disallowed**: it’s no longer allowed for that use.

The timeline is the same for RSA, Diffie–Hellman and elliptic curves, whether for agreeing on keys or for signing:

| From | What changes |
| --- | --- |
| After 2030 | Deprecated |
| After 2035 | Disallowed **in NIST’s standards** |

The algorithm doesn’t stop working in 2036. What ends is the permission of whoever follows those standards. And its not being deprecated today doesn’t mean it carries no risk: you’ve already seen that what’s recorded today may be opened later.

## Dates age too

On December 3, 2026, NIST asked for the change to be sped up and announced that it will soon publish a **more aggressive** timeline. When writing this class, on December 23, we didn’t find that it had published it. That’s why the practice starts by checking whether the dates have changed.

## Whom each one binds

| Who | What it asks for | Whom it binds |
| --- | --- | --- |
| NIST, IR 8547 | The timeline above | United States federal agencies. Their most important systems have earlier deadlines: the end of 2030 for agreeing on keys and the end of 2031 for signing |
| NSA, December 2026 advisory | Making an inventory and speeding up the change | It’s addressed to that country’s national security systems, its Department of War and the companies that supply it |
| OWASP, post-quantum guide | Retiring P-256 now, among other things | Nobody by itself: it’s a community’s recommendation |

For the valley team, which is none of those, all three are a **reference**. They become an obligation if a law, a contract or a client requires them.

“It doesn’t bind me” isn’t the same as “it doesn’t matter to me”. If a serious source asks for a shorter deadline, it’s written down: what it asks for, who asks, whom it binds and what you decide.

## A worked case: two sources, one algorithm

The local museum’s website shows a certificate signed with ECDSA, on the P-256 curve. A certificate is a signed file that says whose the site’s public key is. It hides nothing. What do you write?

1. **The rule.** It’s pre-quantum public key and it encrypts nothing: it signs. It goes to **plan**.
2. **Who asks for a shorter deadline.** OWASP asks for P-256 to be retired now. It doesn’t bind the museum.
3. **The decision.** The certificate is renewed every 90 days. The museum sets the date at the next renewal and names who does it.

“Plan” sets the **latest** you can wait, not the least you must. If changing is cheap, it’s brought forward.

Change it to what? The best option is ML-DSA. If the program doesn’t accept it yet, one bridge is P-384, which OWASP keeps as an alternative. It’s **for now**. P-384 is an elliptic curve too, it isn’t post-quantum and it has the same dates in the timeline.

## Who says it and how they know

News about an algorithm passes through many hands. Before writing it down, ask what the source is doing:

| The source… | What it sounds like | What you can write |
| --- | --- | --- |
| **States** | “We found”, “we will publish” | “X states that…”. If it doesn’t show the proof, say so |
| **Infers** | “This suggests”, “likely” | “X infers, from Y, that…” |
| **Recommends** | “Retire”, “don’t use” | “X recommends…”. A recommendation may be caution: it doesn’t prove that something is broken |
| **Doesn’t say it** | Whoever told you about it said it | Nothing, until you find who said it |

An example from 2011: RFC 6151 says that MD5 is no longer any good where collisions matter, as in a signature, and that removing it from HMAC isn’t urgent. Whoever sums it up as “MD5 is broken” loses half of it. So does whoever sums it up as “there’s no hurry with MD5”. The same text adds that a new design shouldn’t use HMAC-MD5.

## To complete

The first row is solved. Complete the others with the rule from reading 1:

| Use | Decision | Why |
| --- | --- | --- |
| Key agreed with ECDH P-384, to send reports that are secret until 2040 | Replace now | It’s pre-quantum public key and the secret goes past 2030. Its being P-384 changes nothing |
| Ed25519 signs the monthly newsletter, which is public | … | … |
| Key agreed with `X25519MLKEM768`, to send reports that are secret until 2040 | … | … |

> **Source:** the definitions, the timeline and the earlier deadlines for the most important federal systems, from §§4 and 4.1 and tables 2 and 4 of [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), by Dustin Moody and colleagues, NIST. The announcement, from NIST’s [statement of December 3](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security). Whom the NSA advisory is addressed to, from note 1 and page 7 of the [American Hospital Association’s copy](https://www.aha.org/system/files/media/file/2026/12/national-security-agency-cybersecurity-advisory-immediate-actions-to-push-toward-post-quantum-december-2026.pdf): we couldn’t compare that copy with the original. All three are public domain in the United States. Retiring P-256 and using P-384 as the classical alternative, from stage 2 of [Post-Quantum Cryptography](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). MD5, from the start of §2 of [RFC 6151](https://www.rfc-editor.org/rfc/rfc6151.html), which is only linked. Changes: paraphrased. The case and the tables are our own.
