---
original: 7861ccbebb3d
---
# A code that needs a key

## The problem

**Fictional case.** A bakery has two shops, one downtown and one at the port, and a **bakehouse**, the place where the baking is done. When bread is running out, a program in the shop sends the bakehouse a notice like this:

```json
{"sucursal":"puerto","pan":"figaza","bandejas":4}
```

It says: shop, port; bread, figaza; trays, 4. It’s written in **JSON**, a common way of putting data in a text: names and values between braces, separated by commas. A notice that one program sends another as soon as something happens is often called a *webhook*. The bakehouse receives it at an address that anyone can send something to.

How does the bakehouse know that nobody changed the 4 to a 40 along the way? A hash could travel next to it. But a hash is calculated without any key: whoever changes the 4 calculates the new hash, replaces both, and the check comes out fine.

## Adding a key to the calculation

A **MAC** (*message authentication code*) is a short code calculated from two things: the message and a **secret key**. The sender calculates it and puts it next to the message. The receiver does the same calculation with its own copy of the key and compares.

**HMAC** is a standard way of making a MAC with a hash function. With SHA-256 it’s called HMAC-SHA-256 and gives 32 bytes, which are written as 64 hexadecimal digits (0 to 9 and `a` to `f`, two per byte). You don’t have to program the calculation: Python includes it in the `hmac` module.

This MAC has nothing to do with the MAC address of a network card. They only share the initials.

## A worked case

The bakehouse receives four notices and verifies each one. Let’s take them one at a time.

1. **Intact.** The same bytes that were sent arrive, with their MAC. The bakehouse repeats the calculation and gets the same: **it passes**.
2. **Altered.** Someone changes 4 to 40. They don’t have the key, so the MAC they put there won’t be the one for that message: **it doesn’t pass**.
3. **Rewritten.** A program in between reads the JSON and writes it again with a space after each comma. It says the same thing, but the bytes are different: **it doesn’t pass**.
4. **Repeated.** The first one arrives again, with the same MAC. The calculation comes out the same again: **it passes**.

The third one surprises many people. The MAC is calculated over **bytes**, the numbers from 0 to 255 that a text is stored as, and a space is one more byte. The calculation doesn’t know what the notice means.

A practical rule follows: **verify what arrived, exactly as it arrived, before reading it**. A program that first parses the JSON, writes it again and only then verifies will reject notices that nobody touched. OWASP’s webhook guide warns about it: changing the order of the fields, the spaces, the line endings or the text encoding invalidates the code.

> **Source:** adapted from “Signature Verification”, in [Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own case.

## What can be claimed

When the MAC passes, the bakehouse can say: **this code was calculated, for these exact bytes, by someone who has the key**. That sentence has three limits:

- **It hides nothing.** The notice travels in plain view. Whoever intercepts it reads “port, figaza, 4”. To stop it being read you need encryption.
- **It has no opinion.** If the port typed 4 and wanted 14, the MAC passes just the same.
- **It has no date.** The fourth notice is as authentic as the first.

One clarification for when you read about webhooks: there, the result of HMAC is called a “signature”. In this stage we call it a MAC, because a digital signature is something else: it’s calculated by whoever has a private key and verified by anyone with the public key. With a MAC, the key for verifying and the key for calculating are the same.
