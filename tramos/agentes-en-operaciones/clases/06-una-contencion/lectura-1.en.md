---
original: 3aa18e44fa7e
---
# What an action cuts off

## The request tells part of it

**Containing** is doing something so that a problem doesn’t grow while people find out what happened: blocking an account, disconnecting a machine. It doesn’t fix it, and it always cuts something off. Choosing which measure is right belongs to Incident response. Here the measure is proposed by an **agent**, a program where a language model chooses the steps, and what gets decided is whether it’s carried out.

Fictional case. At a botanical garden, at 23:10, the agent sends this request:

```text
action:      block_account
target:      riego
says:        Someone got in from outside with riego. No person uses it, so it doesn’t affect anyone.
evidence:    V-12, field origen, value 203.0.113.9
duration:    8 hours
undone by:   enabling the account
```

First comes the **evidence**: what counts isn’t how well the sentence is written, but what a program can go and look at. V-12 exists, names `riego` (watering) and gives that origin. And the sentence is true as well: no person uses that account. It’s used by the program that waters the greenhouse at 4.

## A worked case

To know what it cuts off, the program doesn’t read the agent’s text. It looks up the target in the **inventory**, the list of machines and accounts with who uses them:

| Question | Where to look | Answer |
| --- | --- | --- |
| What does it act on? | The request | The account `riego` |
| Is it ours? | The inventory | Yes |
| Which people use it? | The inventory | None |
| Which **services**, the programs a job depends on, use it? | The inventory | The greenhouse watering, at 4:00 |
| Until when? | 23:10 plus 8 hours | 07:10: 4:00 falls inside |
| Who answers for that service? | The inventory | Vera Montes |

Eight hours means a night without watering. That doesn’t force a no: someone from outside got in. With two hours, that account is held back for a while and the watering goes ahead all the same. The answer depends on data the request didn’t bring.

## What the inventory doesn’t know

An inventory can be out of date. If nobody wrote down the watering, the program answers that the account cuts off nothing. That’s why its answer is worth reading whole: “nothing **listed in the inventory**”. It’s less than “nothing”.

## Empty isn’t none

If the target arrives empty, it looks as if there’s nothing to cut off. Google tells of a case of its own in its book on how it looks after its systems. A program was preparing the list of computers whose disks had to be wiped. The list came out empty, and that was right: there were none left. The program that received it took empty as “all”, and sent almost all the ones they had in those data centers to be wiped.

That’s why a request with no target goes back without asking anyone: a person can’t authorize something when nobody knows what it is. It also goes back if the target belongs to another organization or isn’t in the inventory.

Before the check, cover the table and say which questions are answered with the inventory and not with the request.

> **Source:** that containing is preventing an incident from expanding, adapted from RS.MI-01 in NIST’s [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), public domain in the United States. Changes: summary. **Link only:** the case of the empty list, from “Automation: Enabling Failure at Scale”, in [The Evolution of Automation at Google](https://sre.google/sre-book/automation-at-google/). The garden, the request and the table are our own.
