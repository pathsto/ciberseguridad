---
original: cd86020ca85e
---
# What a passing signature says

## An order for a sluice gate

Fictional case. An irrigation consortium shares out the water of a canal among several fields. An **agent**, that is, a program that receives tasks and does them with the tools it was given, opens and closes the northern gates. It’s called `riego-norte`. Irene works in the office and sends it orders:

```text
Abrir la compuerta 3 durante 40 minutos
```

(“Open gate 3 for 40 minutes.” The lab’s texts are in Spanish.) The message crosses a network that many people use. The agent needs to know whether the order is the one Irene sent. For that, Irene **signs** it.

A **digital signature** uses two keys that are created together:

- The **private key** makes signatures. Only Irene has it.
- The **public key** verifies signatures. Anyone can have it.

There’s no known practical method for getting the private key from the public one. That’s why the public one can be handed out.

In this class we use **ML-DSA**, an algorithm standardized by NIST, the United States standards agency. It’s designed to resist even someone with a large quantum computer. You won’t see its maths: a library uses it, and you have to know what it’s answering.

## What gets signed: the bytes

A computer stores a text as a row of small numbers, the **bytes**. The signature is calculated over those bytes, not over what they mean.

Verifying a signature takes three things: the bytes that arrived, the signature and the public key. The answer is one of two: it **passes** or it **doesn’t pass**. This is real output from the lab (`PASA` is “passes”, `NO PASA` is “doesn’t pass”):

```text
PASA     Abrir la compuerta 3 durante 40 minutos
NO PASA  Abrir la compuerta 3 durante 90 minutos
```

The second order carried the first one’s signature. With a single character changed, it no longer passes. It wouldn’t pass either if someone added a space that doesn’t change the meaning.

## A solved case

The 40-minute order arrives, with a signature that passes with Irene’s public key. What can be stated?

| Statement | Does the signature say so? | Why |
| --- | --- | --- |
| These bytes are the ones that were signed | Yes | If they had changed, it wouldn’t pass |
| They were signed by whoever had Irene’s private key | Yes | Without it, you can’t make a signature that passes |
| Irene signed them in person | Not quite | Someone may have copied her key or used her computer |
| Opening gate 3 is the right thing to do | No | Irene may have picked the wrong gate |
| The order is from today and hasn’t been carried out yet | No | The same bytes with the same signature pass today, tomorrow and a year from now |

The first two rows are what a signature promises. The others have to be settled some other way: by looking after the key, reviewing the content and noting down what was carried out.

## Who can forge one

There’s another way to know whether a message changed: a **MAC** (*message authentication code*). It’s calculated from the message and a **shared secret** key: the same one on both sides. Whoever receives it repeats the calculation and compares.

That’s the difference. To verify a MAC you need the same key that’s used to make it. If the agent can verify a MAC of Irene’s, it can also forge one. With a signature, the agent has only the public key: it verifies and can’t sign for her.

| | MAC | Signature |
| --- | --- | --- |
| Key to make it | The shared one | The private one |
| Key to verify it | The same one | The public one |
| Can whoever verifies it forge it? | Yes | No |

There’s nothing wrong with a MAC: it’s shorter and faster, and it’s enough when the two sides trust each other. It isn’t enough when you later have to show which of the two wrote it.

Before the check questions, cover both tables and say from memory which two things a passing signature states.

> **Source:** what each key is for, that only whoever has the private one can sign and that everything depends on it staying secret, from §4.2.3 of [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), by Elaine Barker, NIST, public domain in the United States. Changes: paraphrased, with our own case. That signatures cost more than a MAC, from the start of its §4.2. That ML-DSA is designed to resist a large quantum computer, from the introduction to [FIPS 204](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.204.pdf), by NIST, public domain in the United States. That whoever can verify a MAC can also forge it, from question 6 of [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), adapted. The output is from this class’s lab, trimmed.
