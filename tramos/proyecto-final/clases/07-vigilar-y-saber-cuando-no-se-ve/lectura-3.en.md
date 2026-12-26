---
original: ab3e21a4f8ee
---
# Measuring without fooling yourself

## The cap comes first

An alert nobody looks at doesn’t alert. Before measuring, decide how many a day the people you have can handle well, and write down why. If you decide it afterwards, the cap ends up being whatever number the rule gave.

When a day goes over, there are three ways out: change the rule, change the cap or accept that day. All three are fine if what was chosen and what is lost are written down.

## Two counts with the same number on top

- Of the alerts there were, **how many were right**. It tells you how far to trust it when it goes off.
- Of the problems there were, **how many were seen**. It tells you how much gets away.

You can only work out the second if you know how many problems there were. With invented logs you know, because someone planted them. In a real system, you almost never do.

## Three ways to fool yourself

**Adjusting and measuring with the same thing.** You see the answers, change a number in the rule and the mistake disappears. Maybe the rule got better. Maybe it learned those cases by heart. You find out by measuring with other data, which you haven’t looked at.

**Taking the count somewhere else.** Fictional case. In two weeks of invented logs there are 12 problems. A rule gives 12 alerts: 10 right and 2 wrong. In the real system there’s one problem like that every two months, and let’s suppose the rule sees it and is wrong just as often. In eight weeks it gives 8 wrong alerts and one right one. The rule is the same. What changed is how many problems there are to find.

**Testing only with invented logs.** Yours may bring another word, another order or another time. A real attack may not look the way you expected. That’s why you carry out the test action on your own system, with authorisation, and see whether the rule alerts. Until then, the rule is “not tested on the system”, even if it gets everything else right.

## Whoever gets the alert

An alert reaches a person who was doing something else. The **alert sheet** tells them, without their having to call you:

1. what the alert says and what it doesn’t;
2. who gets it and how soon they look at it;
3. what is looked at first;
4. what would explain it without there being a problem;
5. what can be done without permission and what needs it;
6. what to do if the answer is `no se sabe`.

The fourth comes before doing anything that stops someone’s work. Someone who blocks an account because it failed five times may be locking out the person who forgot their password.

Exceptions carry a date. “Don’t watch this group” solves today’s nuisance. If it doesn’t say until when, a year from now there’s an account nobody watches and nobody remembers.

## To take with you

- Start from what you want to see and look for its trace. Note down what leaves none, too.
- A rule has three answers: nothing, `avisa` and `no se sabe`.
- A silence is worth what its coverage is worth. What’s missing gets said.
- The cap is set beforehand. What gets adjusted is measured again with other data.
- An alert says something doesn’t add up. It doesn’t say who did it.

> **Sources:** testing the rule with the action and not only with the fields comes from “Testing use-cases”, and taking care of how many alerts it produces, from “Triage as an objective” and “Use-case lifecycle”, in [Detection practices](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices), by the UK National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). That whoever handles it gets the alert with its context comes from DE.AE-06 and DE.AE-07 in [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), by NIST, public domain in the United States. Changes: summary, our own translation and examples.
