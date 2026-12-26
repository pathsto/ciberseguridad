---
original: 3457304daafc
---
# Make every try cost something (8 min)

To let `irma` in, the workshop does **one** calculation. To find her password, whoever copied the table does **one per candidate**. If each calculation is more expensive, `irma` doesn’t notice and the list becomes extremely long.

That’s what password hashing functions are for: slow on purpose, and with a **cost** you choose (the *work factor*). With round numbers, similar to the ones you’re going to measure, and a list of ten million against one account:

| Function | Calculations per second | Whole list |
| --- | --- | --- |
| SHA-256 | 2,000,000 | 10,000,000 ÷ 2,000,000 = 5 seconds |
| Argon2id | 50 | 10,000,000 ÷ 50 = 200,000 seconds, about 56 hours |

A sign-in with the second one takes a fiftieth of a second.

## What you choose

**Argon2id** is the one the OWASP guide recommends. It has three numbers:

- **memory**, in KiB (1 KiB is 1024 bytes; 1 MiB, 1024 KiB; 1 GiB, 1024 MiB): how much space each calculation takes while it runs;
- **passes**: how many times it goes over that memory;
- **lanes**: how many parts it’s split into to work at the same time.

Memory matters because an attacker wants to do thousands of calculations at the same time, for example on a graphics card. If each one takes 19 MiB, a thousand at once need about 19 GiB.

On 23 December 2026, the guide gave as a minimum 19 MiB, 2 passes and 1 lane, plus four other combinations it considers equivalent: with less memory it asks for more passes. If Argon2id isn’t available, it suggests **scrypt**, which comes with Python. These values change over the years: look them up in the guide, not in an old class.

## Three limits

**What you measure isn’t how long it takes someone else.** Your number comes from one program, on your machine, doing one calculation at a time. An attacker can use more machines and faster programs. The measurement is good for comparing two functions under equal conditions. It’s no good for promising “it holds for 56 hours”.

**The order of the list matters more than its length.** You start with the most used ones. At 50 per second, candidate number 1,000 comes up after 20 seconds. A slow function multiplies the work; it doesn’t save a password that’s among the first. That’s why it’s also worth rejecting the most common ones at sign-up.

**You pay the cost too.** Each sign-in does the same calculation. If forty people sign in at the same instant and each calculation takes 19 MiB, 760 MiB have to be free. With an excessive cost, someone can bring the application down just by sending many sign-ins, even wrong ones. The guide gives a general rule: a calculation should take less than one second. And it says to test on the machine where it’s going to run.

## Complete the reason

Fictional case, with made-up measurements. The workshop tries three costs of Argon2id on its server, with one lane. It has 2 GiB free, and on Mondays at eight, when kiln bookings open, up to forty people sign in together.

| Cost | One calculation | Memory per calculation |
| --- | --- | --- |
| A: 7 MiB, 1 pass | 3 ms | 7 MiB |
| B: 19 MiB, 2 passes | 20 ms | 19 MiB |
| C: 1 GiB, 3 passes | 1,600 ms | 1 GiB |

Copy and complete: “I’d choose ____ because ____. I rule out ____ because, with forty sign-ins together, ____. I rule out ____ because the guide, for that memory, asks for ____.” The last piece of data is in the guide’s “Argon2id” section, which you read in an optional part of the practice: if you don’t have it, leave it blank.

> **Source:** adapted from [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), “Using Work Factors”, “Argon2id” and “scrypt”, by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, and our own case, tables and calculations. Rejecting the most common passwords, from [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.1.1.2.
