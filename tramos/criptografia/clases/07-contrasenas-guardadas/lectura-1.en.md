---
original: ec1d91c14460
---
# Whoever takes the table tries at home (8 min)

Fictional case. In a stained-glass workshop, students book turns for the kiln with a small application. The application keeps a table of accounts. Today it has three: `irma`, `tobias` and `lena`.

What gets stored to recognize each person? The first thing anyone thinks of is storing the password. But more people can see a table than you'd expect: whoever makes the backups, whoever fixes the database, whoever gets in without permission. With the password in plain sight, any of them can sign in as `irma`, here and on every site where she has reused it.

What if it’s stored encrypted? The program needs the key to check each sign-in, so the key is close by. Whoever takes both reads everything.

The way out is different: the program **doesn’t need to read** the password. It only needs to know whether what was typed today is the same as what was typed on the first day.

## Store a result, not the password

A **hash** is a calculation that turns any text into a result of fixed length. The same text always gives the same result, and there’s no practical way to go back from the result to the text. SHA-256 is a very common one. This is how the table would look, with the beginning of each result:

| Account | SHA-256 of the password |
| --- | --- |
| irma | `724599b0f5917cbb…` |
| tobias | `630184e3df0a4681…` |
| lena | `724599b0f5917cbb…` |

At sign-in, the program calculates the hash of what was typed and compares it with the stored one. Nobody can read the password there. It looks solved, and it isn’t.

## There’s no need to read: trying is enough

Whoever copied the table does this on their own machine:

1. Take a password from a list of the most used ones.
2. Calculate its hash.
3. Look for it in the table. If it’s there, they know that account’s password.
4. Move on to the next one.

This is called an **offline** attack. The workshop’s application takes no part: it doesn’t see the attempts, and it can’t count them or stop them.

The table above also gives two things away. Without calculating anything, you can see that `irma` and `lena` have the same password. And each calculation works for all three accounts at once; it can even be brought along already done.

## A different salt for each account

A **salt** is a random value generated at each sign-up that goes into the calculation together with the password. It’s stored next to the result, in plain sight, because it’s needed to repeat the calculation at each sign-in. It has to come from a generator that can’t be predicted: in Python, the `secrets` module.

This is `irma` and `lena`’s password with two example salts:

| Salt | SHA-256 of the salt and the password |
| --- | --- |
| `a1a1…a1` | `32cc483b7b37f726…` |
| `b2b2…b2` | `98d673c817aa55be…` |

They’re 16 repeated bytes, so you can redo the calculation. A real one comes out at random.

What changes:

- Two equal passwords no longer look equal.
- Whatever someone had calculated beforehand is useless.
- Each try counts for a single account. Ten million candidates against three accounts are thirty million calculations, not ten.

What **doesn’t** change: against a single account, it’s still ten million calculations. The salt doesn’t make any of them slower. And SHA-256 is made to be fast: at two million per second, the whole list is done in five seconds.

The other half is missing.

> **Source:** adapted from [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), “Hashing vs Encryption”, “When Password Hashes Can Be Cracked” and “Salting”, by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, and our own case and calculations. That nobody limits the attempts in an offline attack, from [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), appendix A. The hashes were calculated for this class with made-up passwords.
