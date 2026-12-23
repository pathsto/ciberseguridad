---
original: 9fadf79ff118
---
# A strong secret is not a password

## Thirty-two bytes that look strong

Fictional case. On the train they suggest not storing the secret any more: let it be a four-digit PIN that everyone remembers. They put it through HKDF and out comes a 32-byte key. It looks just like any other.

Whoever wants to open the sheet doesn't try random 32-byte keys. They try **PINs**. There are 10,000, from `0000` to `9999`. For each one they do the same calculation as the train, because the salt and the info are in plain view, and see whether it opens.

The key has 32 bytes, and it can only be one of 10,000. HKDF didn't add any. The RFC says it with the word **entropy**, which here measures how hard a value is to guess: HKDF can concentrate the entropy there is, but not increase it.

## The question that decides

It isn't how many characters the secret has or how odd it looks. It's this one:

> **From how many values was it chosen, and who chose?**

- **A machine chose, at random.** You can count. With *n* equally likely values, there are up to *n* to try. Twelve letters drawn from 26 are 26 × 26 × … × 26, twelve times.
- **A person chose.** You can't count by the length. People choose phrases, names and dates, and whoever is searching starts there.

Big numbers are written in **bits**: a secret of *b* bits comes from 2ᵇ equally likely values. Each extra bit doubles the amount. Thirty-two random bytes are 256 bits.

In this class, the cutoff is **128 bits**. It's a strength that NIST also accepts for after 2030.

## What a slow function does

With a password you can't add possible values, but you can make each attempt more expensive. That's what **slow functions** are for, such as **Argon2id**: each calculation takes up memory and time on purpose. HKDF is fast, because with a strong secret nobody gets to try all the values.

| Secret | What to use | Why |
| --- | --- | --- |
| Random, 128 bits or more | HKDF | It can't be gone through. Slowing each calculation adds nothing useful |
| Chosen by a person | Slow function, with a salt | The likely values are few: each attempt has to cost |
| Random, but from few values | Replace it with a bigger one | A slow function delays the search and doesn't prevent it |

A slow function doesn't turn a bad password into a good one. It buys time. With 10,000 PINs, very little.

If several keys have to come from one password, you can chain them: first the slow function, once, and then HKDF with one info per use. HKDF does the separating and adds no strength.

## What falls together

A key derived from a password can be used to **check candidates**. Whoever has it tries a password, does the calculation and compares. An encrypted file does the same job: it opens or it doesn't.

## Decide without help

Fictional case. A photo lab uses as its secret the date and time its printer was first switched on, with milliseconds. It puts it through HKDF with a salt of 32 random bytes. Someone who took a copy of the files knows which day it was.

Before the check, write how many values have to be tried, what the salt changes and what you would change. The reading doesn't solve it.

## To take with you

- One key for each use. What's handed over is the derived one, never the secret.
- The info separates. With the same secret, the same salt and the same info, the key is the same and nobody says so.
- A derived key is worth, at most, what the secret is worth. The 32 bytes say nothing.
- Random, large secret: HKDF. Password: slow function.

> **Source:** that HKDF concentrates entropy and doesn't increase it, and that it brings nothing to slow down whoever tries passwords, from §4 of [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html). That a derived key is no stronger than the secret, and that keys are derived from a password with a function that costs more, from §8.2.4 of [SP 800-57 Part 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), by Elaine Barker (NIST), [public domain in the US](https://www.nist.gov/open/license#techpubs); the 128 bits, from its table 4. Using 128 as the cutoff is this class's decision. Argon2id, from [OWASP's password guide](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, paraphrase and our own examples. The RFC is only linked.
