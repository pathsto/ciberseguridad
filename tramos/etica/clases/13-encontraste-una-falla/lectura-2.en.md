---
original: fbd41dda1ea6
---
# What gets published and in how much detail

Reporting in private doesn’t close the question. The people who use the program are at risk too, and they don’t know it yet. When do they find out, and about what?

## Three ways

| Way | What’s done | Its problem |
|---|---|---|
| **Private** | The vendor is told, and the vendor decides whether it’s published | If they don’t answer or don’t want to fix it, perhaps nobody ever finds out |
| **Full** | Everything is published as soon as it’s found | Whoever wants to do harm gets the steps, often before there’s a fix |
| **Coordinated** | It’s reported in private, a date is agreed and it’s published when there’s a fix. If the date isn’t met, whoever reported it may publish anyway | Someone has to decide how long to wait |

The third looks for a middle ground. OWASP, a community that publishes security guides, says the second is very controversial and is best left as a last resort.

## Two sizes of public notice

- **A warning without details** says which program and which versions, what can happen and **what to do today**. It doesn’t give the steps.
- **Publishing everything** adds the steps and the technical explanation.

The steps are useful to two groups. They let defenders check whether they’re exposed and whether the fix works. They save attackers work.

The warning isn’t free either. Naming the feature where the flaw is can be enough for someone experienced to find it. The CERT/CC guide sums it up in one piece of advice: don’t hint that a flaw exists and leave it there. **If nobody can do anything with the message, it only helps whoever attacks.**

## A case to complete

Fictional case. A program for clubs has a flaw: court bookings can be deleted without a password. There’s no fix. Online bookings can be turned off in the settings, and then the flaw doesn’t happen again. Someone is already using it.

First text:

> There’s something very serious in the bookings. More news soon.

Second text:

> Clubs using version 5: someone can delete bookings without a password. There’s no fix yet. Turn off “Online bookings”, under Settings, and write them down on paper. We’ll let you know when the corrected version is out.

Complete this on your sheet before going on:

- With the first text, a club can do ____. Someone who wants to attack learns ____.
- With the second, a club can do ____. Someone who wants to attack learns ____.
- The second is worth it because ____.

Keep what you wrote for the check.

> **Source:** the three ways: “Methods of Disclosure”, in the [Vulnerability Disclosure Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary in a table. Not hinting: “Releasing Partial Information Can Help Adversaries”, in [Disclosure Timing](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/disclosure_timing/), by CERT/CC, link only. The case is our own.
