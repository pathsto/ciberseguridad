---
original: df5dee35a8c4
---
# What a passkey proves

## A signature instead of a code

Omar works at the same centre and gets into the panel with a **passkey**. When he turned it on, his phone created two keys that form a pair:

- The **private key** makes signatures. It stays on the phone or in the manager that keeps his passkeys.
- The **public key** verifies signatures. It’s the only one the panel stores.

The private key can’t be worked out from the public one by any known practical method. Whoever copies the panel’s list of public keys can’t sign with it. That’s a big difference from codes.

When Omar wants to get in, the panel sends a **challenge**: a long random text, new each time. The browser passes it to the phone, Omar unlocks it and the phone signs. His fingerprint or his PIN don’t travel: the panel only receives a notice that they were checked.

## What gets signed

Two parts are signed together. If anything changes in either of them, the signature stops passing.

| Part | Who writes it | What it says |
| --- | --- | --- |
| Client data | The browser | The type of response, the challenge and the **origin**: the address of the page that asked for the signature |
| Authenticator data | The phone or the security key | The hash of the **RP ID** and the **flags** |

- **Origin** is the address up to just before the first slash: `https://panel.anillado.example`. Another name or another port is another origin.
- **RP ID** is the name of the site the passkey was created for. RP comes from *relying party*, the site that relies on it. It arrives as the SHA-256 hash of that name.
- **Flags** are yes-or-no notices stored in a single number. **User presence** is worth 1: someone touched or approved. **User verification** is worth 4: the device checked the person, for example with the PIN. The two together add up to 5. There are others: 8 and 16 say that the passkey can be copied to other devices and that it already has a copy. That’s why a correct response can bring 29.

## A worked case

The panel sent the challenge `Tym8pr…`. It expects the origin `https://panel.anillado.example` and the RP ID `panel.anillado.example`. This arrives, and the signature passes with Omar’s stored key:

```text
tipo webauthn.get · desafío Tym8pr… · banderas 5
origen https://pruebas.panel.anillado.example · RP ID panel.anillado.example
```

`tipo` is the type, `desafío` the challenge, `banderas` the flags and `origen` the origin.

1. **Is it a sign-in response?** Yes: `webauthn.get`. A registration one says `webauthn.create`.
2. **Is it this sign-in’s challenge?** Yes.
3. **Is the origin on the list?** No: it’s a test page. **It’s rejected.**

The signature is well made. It says, quite honestly, that the signing was done on another page. If the panel looked only at the signature, it would accept. What protects is that the signature passes **and** that what was signed is what the panel expected.

A browser allows this case: a page can ask for signatures for its own name or for the one above it. That’s why it’s best to choose the narrowest RP ID that works and to compare the full origin.

## To complete

The three responses have the right type, origin and algorithm, and the signature passes. The panel requires presence and verification. The first row is solved. Complete the others:

| Challenge | RP ID | Flags | Accepted? Why? |
| --- | --- | --- | --- |
| This sign-in’s | `panel.anillado.example` | 1 | No: there was presence, and verification is missing |
| The one used yesterday | `panel.anillado.example` | 5 | … |
| This sign-in’s | `panel.anillado.example` | 29 | … |
| This sign-in’s | `anillado.example` | 5 | … |

> **Source:** the list of what the server checks, the narrowest RP ID and the difference between presence and verification, from the [Passkey Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), adapted: translated, trimmed and with our own case. What the site sends and what the browser returns, from [Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/), paraphrased. What gets signed and how much each flag is worth, from §§6.1 and 7.2 of [Web Authentication, Level 3](https://www.w3.org/TR/webauthn-3/), by the W3C, which is only linked.
