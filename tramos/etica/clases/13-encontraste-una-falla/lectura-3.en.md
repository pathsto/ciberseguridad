---
original: e70342e33a67
---
# A fixed deadline or case by case

How long do you wait? There are two serious answers, and they don’t match.

## The same date for everyone

Project Zero, a team at Google that looks for flaws, publishes its rule: **90 days** after the report it makes the details known, whether there’s a fix or not. If it finds evidence that someone is already using the flaw against real people, it’s **7 days**. It allows exceptions and says it has granted five in 12 years.

Those numbers go out of date. The page, read on 23 December 2026, announces 60 days from 2 February 2027 and 30 from 3 January 2028. Open it on the day you use it.

## It depends

The CERT/CC guide answers that there’s no right number and suggests looking at the facts:

- **For going earlier:** someone is already using it; the vendor doesn’t respond or isn’t acting in good faith; everyone affected has already updated.
- **For waiting:** the vendor hasn’t finished yet, but is making progress; the possible harm is very serious; something new turned up that changes the problem.

It also says every agreed date is provisional: the attacker didn’t sign the agreement.

| | Fixed deadline | Case by case |
|---|---|---|
| **Who it protects best** | Those who’d be using a program whose vendor delays endlessly | Those who’d be exposed if it’s published before it can be fixed |
| **What it risks** | Publishing the steps when the fix is close | “A little longer” repeating itself and nobody finding out |
| **What it requires** | Stating the rule from the first report | Writing down which facts would change the decision |

## A rule that says something else

INCIBE-CERT’s policy lists “sharing the vulnerability with third parties” among the actions that aren’t allowed. It isn’t a secret forever: that organization coordinates with the vendor and does the publishing itself. **It’s that organization’s rule.** OWASP and CERT/CC accept, under certain conditions, that whoever found the flaw publishes it. Before reporting through a channel, read what it asks for.

## This class’s questions

To decide case by case, answer in order:

1. **Is someone already using it?** Then the people at risk need to know today what to do, even if there’s no fix.
2. **Is there a fix already?** Then they have to find out that it needs installing. The steps can wait until many have done it.
3. **Does whoever is fixing it answer and make progress?** If so, wait until a date. If not, insist through another route. If you’ve already insisted, ask a coordinator for help. If the date has passed and nothing moves, publishing is an option.

It’s an aid for putting the facts in order. You can depart from it if you say which fact leads you to a different answer.

## If the system isn’t yours

Everything above is about a flaw seen **on a copy of your own**. An authorization says who allows the testing, of which system and how far; without one, nothing is tested on someone else’s system.

Sometimes the flaw turns up by itself: you open your bill and see someone else’s. Then you **stop**, don’t copy that data or test whether it happens again, write down the time, the page and what you had clicked, and **tell** whoever runs that system.

## To take away

- A useful report lets the flaw be repeated on a copy of one’s own and says what wasn’t tested.
- A warning is worth it if whoever reads it can do something today.
- The fixed deadline and case by case protect different people. Say who your choice leaves exposed.
- On someone else’s system: stop, don’t copy and report.

> **Sources, link only:** Project Zero’s [Vulnerability Disclosure Policy](https://projectzero.google/vulnerability-disclosure-policy.html); CERT/CC’s [Disclosure Timing](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/disclosure_timing/), [Public Awareness](https://certcc.github.io/CERT-Guide-to-CVD/topics/phases/public_awareness/) and [Troubleshooting](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/cvd_recipes/); INCIBE-CERT’s [Vulnerability Disclosure Policy](https://www.incibe.es/en/incibe-cert/about-us/vulnerability-disclosure-policy). The table and the three questions in order belong to this class. This isn’t legal advice: what may be tested and published also depends on the law and the contracts in each place.
