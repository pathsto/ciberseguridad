---
original: 29a098e966f8
---
# Raise the cost without telling anyone (8 min)

Computers get faster, and a cost that was enough stops being enough. The workshop started with 9 MiB and 2 passes, less than the guide’s minimum, and wants to move to 19 MiB and 2 passes. Does everyone have to be asked to change their password?

## What each record says

In the table, each account has four pieces of data:

| Data | Example | What for |
| --- | --- | --- |
| function | `argon2id` | knowing which calculation to repeat |
| cost | 9216 KiB, 2 passes, 1 lane | repeating it with the same numbers |
| salt | `02931735…` | repeating it with the same random value |
| result | `57dab568…` | comparing |

The cost is stored **in each record**, not only in the program’s configuration. With another cost, the same password and the same salt give another result. If the program always used the new cost, it couldn’t check anyone who had signed up before.

Thanks to that, old and new records live together in the same table.

## The only moment when it can be done

Making the new record takes the password, and the workshop doesn’t have it. It has it for an instant: when the person types it to sign in. The program uses that moment:

1. Calculate with the salt and the cost **from the record**.
2. Compare. If it doesn’t match, answer no and **touch nothing**.
3. If it matches and the cost is old, generate a new salt, calculate with the new cost and replace the record.
4. Let them in.

The person never finds out. The order is the delicate part: up to step 2, what was typed is only what someone **says** the password is.

## Those who don’t come back

With this method, the record of someone who doesn’t sign in stays as it was. The guide describes two ways out:

- **Delete** old records after some time and ask those people to recover the account if they come back.
- **Wrap**: use the old result as the input of the new function. The password isn’t needed. The record has to say it carries both steps, and it’s replaced with an ordinary one at the next sign-in.

## In a real system

You’re going to write the sign-up and the sign-in by hand to see each piece. Maintained libraries already include them: `cryptography`, for example, stores the four pieces of data in a single text, `$argon2id$v=19$m=19456,t=2,p=1$` followed by the salt and the result, and checks it with one function. In a system with real people, use that or whatever your framework provides.

## You decide

The workshop raised the cost in May, and almost everyone has signed in since. In June, a copy of the table **from April** turns up in a public folder. Before the check, think about what changed for whoever has that copy and what you’d ask people to do.

## To take with you

- Whoever takes the table can try with nobody to stop them. What’s stored is only good for checking.
- The salt, different for each account, forces them to work account by account. It isn’t secret and it doesn’t make each calculation slower.
- The slow function makes each try more expensive. It doesn’t save a password that’s among the most used.
- The cost goes in the record. It’s raised when the person signs in, and after checking.

> **Source:** adapted from [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), “Upgrading the Work Factor” and “Upgrading Legacy Hashes”, by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, and our own steps and case. Storing the cost in each record is also recommended by [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.1.1.2. The single-text format, from the [cryptography documentation](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/); link only.
