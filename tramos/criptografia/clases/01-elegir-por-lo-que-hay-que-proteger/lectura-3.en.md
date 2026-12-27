---
original: a0bd21453219
---
# The secret goes in the key

## “Nobody knows how it works”

An algorithm is the list of steps the tool follows. It sounds reasonable that hiding it adds security. The rule in the field is the opposite, and dates from 1883: **a system has to stay secure even if everything about it is known, except the key**. It's called Kerckhoffs's principle.

There are three reasons to follow it:

- **A key gets changed; an algorithm, not so easily.** If the key leaks, you make another. If the secret was the method, you have to invent a new one and change it in every program that uses it.
- **The method ends up being known.** It's on every computer that uses it, and whoever wrote it knows it, even after they leave.
- **If nobody reviewed it, you don't know whether it holds.** That whoever invented it can't break it says little. A published algorithm can be studied by many people looking for weaknesses its author didn't think of.

That's why you don't invent one of your own or write a known one by hand: you use a maintained library. OWASP's guidance on custom algorithms is a single sentence: *Don't do this*.

The reverse holds too. Someone knowing which algorithm you use isn't a flaw. The key being inside a program that's given to everyone is: it's no longer secret.

## What none of the five solves

- **That the data is true.** If someone writes down a weight wrong and the MAC is computed afterwards, the MAC comes out fine. It protects from the moment it's computed, not before.
- **That it's new.** A genuine notice from last month is still genuine. If that matters, you have to put the date or a number inside what gets protected, and look at them.
- **That it doesn't get lost.** Encrypting a backup doesn't stop it being deleted. And if the key is lost, the backup is lost.
- **That the key is well kept.** With the key, anyone can pass for someone they're not.

When a request falls here, the right answer is “none of these”, plus the measure that does fit: weighing in front of two people, making another copy, keeping the key better.

## How to answer a request

A good answer fits in four lines:

1. what needs protecting and against whom;
2. who is going to have a key, if one is needed;
3. the tool, and why the one that asks for less isn't enough;
4. what's left uncovered.

If the request doesn't say one of those things, don't guess it: ask.

## Takeaways

1. First what needs protecting, against whom and who may hold a key. Then, the tool.
2. Encoding doesn't protect, and anyone can recompute a hash.
3. Whoever can check a MAC can also make one. If that's a problem, you need a signature.
4. The secret goes in the key, not in the method. And no tool makes false data true.

> **Source:** the principle and the reasons, from [Kerckhoffs's principle](https://en.wikipedia.org/wiki/Kerckhoffs%27s_principle), by Wikipedia authors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own examples. Not using custom algorithms, from “Custom Algorithms”, in [Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: none, the sentence is quoted. That a MAC doesn't detect errors from before it was computed, and that its key has to stay secret, from §4.2.2 of [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), NIST, public domain in the U.S. That a genuine message can be repeated and how it's rejected, from “Replay Attack Protection”, in [Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), by OWASP, CC BY-SA 4.0. Changes: summary.
