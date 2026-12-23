---
original: dd62e909c7f3
---
# The five parts of a rule

## What a policy is for

A **policy** is the set of rules an organization gives itself in order to work. The security policy says, for example, how people log in to the systems or who they tell if something goes wrong.

A policy can read very well and be of no use at all. “Data will be looked after with the utmost commitment” does not tell anyone what to do today at 9. Nor does it let you know, at the end of the month, whether it was done.

The National Cyber Security Centre (NCSC), the UK’s public cyber security body, describes two ways of getting it wrong. If the rules go into too much detail, they soon become unwieldy and outdated. If they are vague, people are left alone with a risk they do not know how to handle. Either way, people may lose the will to deal with the subject.

## A worked case

Fictional case. A veterinary clinic keeps its appointment book on a computer. A month ago the computer broke and two weeks of appointments were lost. So someone wrote this rule:

> “Copies of the appointment book will be made on a regular basis.”

It sounds good. To find out whether it is any use, we ask it five questions:

| Question | What the rule says | What is missing |
| --- | --- | --- |
| **Who?** | “Will be made” | Nobody knows whether it is their job. Each person may think someone else did it |
| **What do they do?** | “Copies of the appointment book” | Where. A copy on the same computer breaks along with it |
| **When?** | “On a regular basis” | Once a year is regular too |
| **Which record shows it?** | Nothing | At the end of the month there is no way to know whether it was done |
| **What if they cannot?** | Nothing | If the disk is missing, that day there is no copy and nobody finds out |

To answer them you have to know how the clinic works: it opens from Monday to Saturday, the last person to leave closes the till, and there is an external disk that keeps the date of each copy. The new rule:

> **Who:** the person who closes the till.
> **What they do:** copy the appointment book to the external disk and put it away in the cupboard.
> **When:** Monday to Saturday, before leaving.
> **Which record shows it:** the date of each copy, which stays on the disk.
> **If they cannot:** they tell Marta that same night, by phone, and Marta makes the copy when the clinic opens.

It is longer and it is easier to follow. Whoever closes has nothing left to interpret.

## What the record does not show

The date on the disk shows that a copy was made that day. It does not show that the copy opens or that it is complete. For that someone would have to test it, and that would be another rule.

Write down both things: what the record shows and what it does not. If you only write down the first, a record with every date in place makes people believe the appointment book is safe.

## Not everything has to be a rule

Before writing one, ask what harm it prevents. At the clinic, losing two weeks of appointments has already happened. The NCSC asks organizations to test each rule and look for three things: that it contributes something to security, that everyone can use it, and that it points the same way as what the organization wants to do.

> **Source:** the two ways of getting it wrong and the three things to test are summarized from [Principle 6: Provide well-maintained cyber security rules and guidelines](https://www.ncsc.gov.uk/collection/cyber-security-culture-principles/principle-6), by the UK’s NCSC, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary. The five questions and the case are our own.
