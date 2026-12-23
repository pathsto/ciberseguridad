---
original: 9ac7fd5e2271
---
# How far a test goes

## Three ways of showing

Misuse flaws don't all show the same way:

| How it shows | Example | What you do |
| --- | --- | --- |
| **By looking at the result** | Two backups with the same nonce | Compare what comes out |
| **By setting up the situation** | A secret code made with `random` | Put yourself in the attacker's place |
| **By reading the program** | A key written in the code | Say which line gives it away |

**The second.** `random` computes its values from a number, the **seed**. With the same seed it gives the same thing. It's meant for simulating, not for secrets. A code made this way looks perfect, and a thousand of them all come out different. To show it, set the seed, ask for a code, set it again and ask for another.

**The third.** A key read from a file and the same key written in the code encrypt in the same way. No result tells them apart. What changes is who has it: anyone who receives the program. There's still something you can test: take the key away from where it's supposed to be. If the program encrypts just the same, it got it from somewhere else.

## Passing doesn't mean it's right

A phrase chosen by a person is no good as a key just as it is. It takes a **slow function with a salt**, such as Argon2id. The **salt** is a random value that's stored alongside and changes with each backup. The slowness makes each attempt expensive for whoever is trying phrases.

Suppose your test shows that the phrase on its own no longer opens the backup. Someone fixes it with SHA-256 and a salt. SHA-256 is a hash: a very fast computation. The test passes, and whoever takes the backup can try millions of phrases per second.

A test says that **that** flaw, seen in **that** way, isn't there. That's why you don't choose between testing and reading: you do both.

## Cases that others have already written

You don't have to imagine every case. A **test vector** is a published case: it comes with the key, the data and what has to happen. **Wycheproof** is a public, free collection, with many cases that have to be rejected. For AES-GCM it has 81 flagged `ModifiedTag`: the **tag**, the code that checks the backup, is changed in different ways. A program that looks at only part of the tag would accept some of them.

Two precautions:

- **Run them through your program.** If you give them straight to the library, you're testing the library. In the workshop, the library rejects all 81 and the program accepts them.
- **They test what they test.** Each case comes with its nonce and its key. They say nothing about how you choose yours.

## Fixing isn't only changing the line

Taking the key out of the code doesn't make those who already saw it forget it. An exposed key stops being used to encrypt and is replaced with a new one. The old backups are opened with the previous one, in a controlled place, and encrypted again. Whatever someone already took, they can still read.

## Decide without help

Fictional case. A toy museum issues passes with a program that uses `secrets`, the Python module that is meant for secrets. The tests needed a known pass. So the assistant added this: if a file called `modo-prueba` (“test mode”) exists in the folder, the pass is `0000`. All twenty tests pass.

Before the check, write down what could go wrong, what you would check and on which computer. The reading doesn't solve it.

## To take with you

- A test is worth as much as the bad programs it keeps out. That what's encrypted opens keeps out hardly any.
- Write the test before fixing and watch it fail.
- Every rejection comes with its control: the same thing, without the defect, has to open.
- What doesn't show in the result is read in the code. And an exposed key gets changed, not moved.

> **Source:** that `random` isn't for security, from the Python documentation: [random](https://docs.python.org/3/library/random.html); link only. That a password needs a function to turn it into a key, and asking whether there are keys in the code, from [A04:2025](https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/), by OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Argon2id and the salt, from the [OWASP password guide](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The vectors, from [Wycheproof](https://github.com/C2SP/wycheproof), by C2SP and contributors, [Apache 2.0](https://github.com/C2SP/wycheproof/blob/main/LICENSE). What is done with an exposed key, from §5.5 of [SP 800-57 Part 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), by Elaine Barker (NIST), [public domain in the US](https://www.nist.gov/open/license#techpubs). Changes: paraphrase and our own examples.
