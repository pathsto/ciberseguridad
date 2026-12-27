---
original: a26c631a5026
---
# What breaks, what is ruled out and who fixes it

## Three things that can break

| What breaks | Question | Example |
| --- | --- | --- |
| **That it works** | Does it answer in time to those who need it? | A huge photo keeps the page thinking for half an hour |
| **That it is right** | Does it answer what it should answer? | A common stamp comes out “rare” |
| **That it keeps private things private** | Can something be taken out of it that was not meant to leave? | By asking a lot, someone works out which photo a member uploaded |

They are the availability, integrity and confidentiality you already know. In models, there are two private things: their **data** and, if it is not published, the **model itself**, which can be copied by asking enough questions.

Choose what breaks **first**. If the model answers straight away but wrongly, being right is what broke, even if it later has to be switched off.

For models that generate text, NIST adds a fourth objective: getting around the restrictions set by the owner. It does not appear in today's case, because no model has restrictions of that kind.

## The model and what surrounds it

The model hardly ever does the harm alone. The model says “rare”; the **application**, the program around it, books the appointment. So for each threat you look for two fixes:

- **In the model:** reviewing or removing data, training again, measuring with difficult cases.
- **Around it:** who can write to the folder, how large a photo can be, checking that the file is the one that was trained, what is done with the answer.

Both are useful and they do not do the same thing. Training with retouched photos can reduce mistakes; it does not guarantee that none remain. If a person looks at the photo before booking, a mistake by the model no longer costs an appointment, unless that person also gets it wrong. And there are things that can only be covered up from around the model: if it learned a phone number, hiding it on the page does not take it out of the weights.

## Ruling out is work too

A table with everything someone ever read about attacks does not help you decide. A threat stays if both of these hold:

1. Someone can control what is needed.
2. There is something to lose.

If the card shows that one of them fails, the threat is ruled out, and you write two lines: **which fact rules it out** and **which change would bring it back**. If two facts rule it out, both may have to change. “It is unlikely” does not rule anything out: that puts threats in order, it does not delete them.

Try it with no help on this one: “Someone asks thousands of times on the club's page to copy the model”. Note whether it stays or is ruled out, with the fact from the club's card. You will compare it in the check.

## To take with you

- A model can be tampered with while it is trained, while it is stored and while it is used.
- Controlling and knowing are two different columns.
- What can break is that it works, that it is right or that it keeps private things private.
- You rule out with a fact, and that fact can change.

> **Sources:** the three objectives come from §2.1.2 of [Adversarial Machine Learning (NIST AI 100-2 E2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), by NIST, and the fourth, from §3.1.2. Told in our own words. The two conditions for a threat to stay, the case and the examples are our own.
