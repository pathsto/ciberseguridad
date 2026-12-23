---
original: b28dd6e223d4
---
# The same deception, two results

To compare with your table from reading 2: the one with yesterday’s challenge is rejected, the one with flags 29 is accepted (1 + 4 + 8 + 16) and the one with the other RP ID is rejected.

## An identical page

Nadia and Omar receive an email with a link. It leads to `https://panel-anillado.example`, a copy of the panel with a hyphen where a dot should be. Neither of them notices.

**Nadia types the code.** Whoever built the page receives it and sends it straight to the real panel. It’s the code for the current step and nobody has used it. The panel accepts it: it has no way of knowing it went through somewhere else. Rejecting repeats doesn’t save her, because the other one got there first.

**Omar tries to use the passkey.** Three things can happen:

| What the fake page asks for | What happens | Who stops it |
| --- | --- | --- |
| A signature for `panel.anillado.example` | That name isn’t its own or the one above it | The browser |
| A signature for its own name | Omar has no passkey for that site | The device |
| A faulty browser signs anyway | The response says `https://panel-anillado.example` in the origin | The panel, if it looks |

Whoever built the page can’t correct the origin afterwards: it’s inside what was signed, and the signature would stop passing. Omar didn’t have to notice anything. This is called **resisting phishing**, the deception of a site that passes itself off as another.

The browser’s rule has one exception: the real site can publish a list of other origins of its own that may also ask for its passkey.

## What a passkey doesn’t fix

- **Another, weaker door.** If the panel says “passkey not working? Use a code”, the fake page will say the same. The account is as protected as its weakest route, recovery included.
- **What happens after getting in.** Whoever steals an open session doesn’t need to sign in again.
- **Permissions.** Knowing who got in doesn’t say what they can do.

## Touching isn’t the same as checking who it is

A USB security key can sign with just a touch. That’s presence: someone was there. It doesn’t say who. With verification, the key also asked for a PIN or a fingerprint. If the site wants the passkey to count as two factors, it has to ask for verification **and** look at the flag in the response.

## Which algorithm is accepted

Every passkey is born with an algorithm and doesn’t change it. The panel stores it at registration and has a list of the ones it accepts. In this class the list has one: **ES384**, which signs with the P-384 curve.

P-384 is used **for now**. It isn’t **post-quantum**: it isn’t designed to resist a large quantum computer, and it will have to be replaced. OWASP asks sites to offer ML-DSA first, which is, wherever the device and the site support it. On 3 December 2026, NIST asked for that change to be sped up.

Retiring an algorithm leaves real people out. When the centre took **ES256**, which uses the P-256 curve, off the list, the old passkeys went on signing correctly and the panel started rejecting them. Each one is replaced by registering another, not by changing a value in the panel.

## To decide without help

Fictional case. A model aircraft club accepts passkeys. It checks the type, the challenge, the origin, the RP ID and the signature. It asks the browser for verification, but doesn’t look at the flag when the response comes back. Its page says: “you sign in with two factors”.

Before the check, write down whether that sentence holds up and what you’d change. The reading doesn’t solve it.

## To take away

- A code says that someone has the secret or has just got hold of the code. It doesn’t say where it was typed.
- A passkey signs the challenge and the origin. The signature is worth something if the server checks that they’re its own.
- The signature passing is one of eight checks, not the result.
- The account is as protected as the weakest route that’s still open.

> **Source:** why a code typed by hand doesn’t resist phishing and a response tied to the site’s name does, from §3.2.5 of [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), by NIST, which is only linked. What a passkey doesn’t fix, the risk of the alternative route, verification as a second factor and the retirement of algorithms, from the [Passkey Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), adapted: translated, trimmed and with our own cases. The schedule for retiring ES256 is that project’s own policy. The browser’s rule and its exception, from §§5.1.4 and 5.11 of [Web Authentication, Level 3](https://www.w3.org/TR/webauthn-3/), by the W3C, which is only linked. The call to speed up the change, from the [NIST statement](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) of 3 December 2026, public domain in the United States.
