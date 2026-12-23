---
original: 9080b02a50ec
---
# A key for each use

## Two sheets and a single key

Fictional case. A steam tourist train keeps two encrypted sheets. The **passenger** one says what each person needs in order to travel. The **boiler** one, what has been repaired. Both are encrypted with the same key, because “a single one is easier to look after.”

The workshop that repairs the boiler needs to read its sheet. For that they're given the key, and with it they can also read the passenger one. Nobody meant to give them that permission.

The sheets use **authenticated encryption**, with AES-GCM. This is all you need to know: a sheet opens only with the key that encrypted it. With another one, the library rejects it, hands over no text and says so with `InvalidTag`.

## The rule and its reasons

NIST, the United States agency that publishes cryptography standards, puts it this way: in general, a key is used for only one purpose. It gives three reasons:

1. **Mixing weakens.** Using the same key in two different cryptographic processes may weaken one or both.
2. **Limiting the use limits the damage** if the key is exposed.
3. **Some uses get in each other's way.** A key that opens old files is kept for a long time; another is best destroyed as soon as it expires. If they're the same one, you can't do both.

There's a clarification: if a single operation gives two services, one key is enough. AES-GCM encrypts and authenticates at once, and counts as one use.

On the train, both sheets are encrypted with the same process. The reason that weighs here is the second. Separating by sheet, and not only by process, is our own decision: we follow **who has to be able to read each thing**.

## Two ways of having several keys

- **Generating each one at random.** It works, and you have to store and look after all of them.
- **Deriving them**: computing them from a single secret. You store one, and the others come out of a calculation when they're needed.

This class uses the second, with a function made for it: **HKDF**. It takes a secret and other data that isn't secret, and returns a key.

```text
              + "pasajeros" → HKDF → passenger key
secret
              + "caldera"   → HKDF → boiler key
```

`pasajeros` means passengers and `caldera`, boiler: that's what the lab calls them. The calculation goes one way only. HKDF is built with HMAC, a calculation with a key: seeing the result doesn't let you get back to the key. NIST asks two things of these functions: that the secret can't be worked out from a derived key, and that another derived key can't be worked out either.

## A worked case

The train switches to deriving. The office keeps the secret, which is 32 random bytes. A **byte** is a number from 0 to 255. It gives the workshop only the boiler key.

| What leaks… | Does passengers open? | Does boiler open? | Why |
| --- | --- | --- | --- |
| The boiler key | No | Yes | It's the key to one sheet alone, and it doesn't lead to the other |
| The passenger key | Yes | No | The same, the other way round |
| The program, without any key | No | No | It shows how the calculation is done, and the secret is missing |
| The secret | Yes | Yes | With it you do the same calculations the office does |

**Check:** the last row is the price. Deriving doesn't remove the risk of losing everything at once: it puts it in a single place. That's why the secret isn't handed over. What's handed over is the derived key, and only the one that's needed.

> **Source:** the rule, the three reasons and the clarification, from §5.2 of [SP 800-57 Part 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), by Elaine Barker (NIST), [public domain in the US](https://www.nist.gov/open/license#techpubs); that you can't get back to the secret or go from one derived key to another, and that with the secret all of them can be computed, from its §8.2.4. Changes: translation, paraphrase and our own example. That HKDF is built with HMAC, from [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html). When `InvalidTag` appears, from [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), in the cryptography library. Both are only linked. The case is our own.
