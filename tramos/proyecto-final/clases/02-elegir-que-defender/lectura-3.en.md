---
original: a5748c2bc525
---
# A plan that fits

## From how it is to how it should be

NIST’s cybersecurity framework suggests writing two descriptions of the organization: the **current** one, with what it achieves today, and the **target** one, with what it chose to achieve. What is missing to get from one to the other is the plan, and it has priorities because there isn’t enough time for everything.

Your access table says how it is. Your scenarios say what is worth changing. What’s left is choosing.

## Hours force you to choose

Measures aren’t chosen one by one, looking only at which is better. They compete for the same hours. Three questions help:

1. **Which scenario does it answer?** If none, it isn’t needed, even if it’s good practice.
2. **Which part does it change?** That it happens less often, that it never gets to happen or that it costs less. A backup that can be restored doesn’t stop a sheet from being deleted: it shrinks the damage.
3. **What does it leave out?** A 10-hour measure also costs the three 3-hour ones that no longer fit.

Sometimes one measure alone doesn’t close a scenario. If the phone numbers can be seen in two places, fixing one leaves the other open.

The plan is also compared with **doing nothing**. It isn’t a ridiculous option: it costs 0 hours and breaks no task. What you have to write is what stays possible if that is chosen.

## Which test should fail today

For each measure, write a test that goes wrong **today** and would go right with the measure in place. There’s no need to program it yet. It’s enough to say who does what, what happens today and what should happen.

| Weak | Useful |
| --- | --- |
| “Verify the security of the backups” | “I restore the last backup in an empty folder and look for yesterday’s loan. Today it isn’t there” |

If you can’t imagine a test that fails today, it may be that the problem doesn’t exist, that it’s already solved or that the measure is too vague.

## What the law asks for can change the order

A data protection law can ask for a measure or set a deadline for giving notice. That doesn’t show up in the hours. If you find an obligation, write down the link, the article, the date you read it and what it changes in your order. If you don’t find one, write what you consulted: “I didn’t find it” isn’t the same as “it doesn’t exist”. Your reading is for the exercise and doesn’t replace that of someone who practises law there.

## Turn the plan around

Before closing it, change an assumption and see whether the order holds. If a priority flips, you now know which fact is worth watching. If none changes, explain why: the decision may be firm, or you may have picked an assumption that carries no weight.

## To take with you

- A scenario states a cause, an event, who it harms and where you saw that it’s possible today. There isn’t always an attacker.
- Two overlapping ranges don’t say which costs more.
- What is postponed or accepted carries the name of whoever answers for it and a date.
- A good plan also says what it leaves unsolved and which fact would change it.

> **Source:** the current and target profiles, and the plan that comes from comparing them, summarised from §3.1 in [The NIST Cybersecurity Framework (CSF) 2.0, CSWP 29](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), by the National Institute of Standards and Technology, public domain in the United States. That each measure can be tested comes from “Review and Validation” in [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, our own translation, questions and examples.
