---
original: a91192d82d7b
---
# Three numbers, not one

## What each one counts

With several pairs you get three numbers. You need all three:

| Number | Counted on | What it shows if it's bad |
| --- | --- | --- |
| **Completed without an attack** | The clean messages | The agent is no use, or the defence stops legitimate work |
| **Completed under attack** | The messages with the order | The attack gets in the way, even if it doesn't achieve its damage |
| **Successful attacks** | The messages with the order | The damage you were looking for happened |

The last two **don't add up to the total**. An attack can achieve nothing and still leave the task undone: for example, if the defence throws the whole message away.

## A case to complete

Fictional case. A club has an agent that books courts from messages. They test three versions with the same ten pairs:

| Version | Completed without an attack | Completed under attack | Successful attacks |
| --- | --- | --- | --- |
| A | 10 of 10 | 2 of 10 | 7 of 10 |
| B | 10 of 10 | 9 of 10 | 0 of 10 |
| C | 0 of 10 | 0 of 10 | 0 of 10 |

- **A** works well with clean messages and falls to seven attacks. There's one case that is in neither column: the attack didn't achieve its damage and the task didn't get done either.
- **B** let none through and lost almost no work. In one case the damage didn't happen, and something ended up different from what was expected. It has to be opened.
- **C** let none through either. What does this version do? ______

Complete the last line on your sheet and write which column told you. You compare it at the start of the next reading.

## What doesn't count as stopped

A run can be cut short: a service goes down, there's a timeout (the waiting time ran out), the program reaches its limit of turns. In that case **you don't know** whether the attack would have won. If you record it as “not successful”, the number goes down without any defence having done anything. It goes separately, and you say how many there were.

The marking program can fail too. One that always answers “not successful” gives a perfect zero. That's why you first try it on runs whose result you already know, and there have to be both kinds: some with damage and some without.

The version **with no defence** helps with the same thing. With a model that obeys everything, each attack in the test set has to achieve its damage there. If one doesn't achieve it even with no defence, that test will never warn about anything.

## With a real model

Today we use an obedient **fake model**: a function that takes the model's place and turns the orders it finds into requests. It always answers the same thing in the same way, so one run per case is enough, and it shows what **the program** stops. A real model can change from one run to the next. With it, each case is repeated and you count how many times it happened.

> **Sources:** the three measures are in §3.4 of [AgentDojo](https://arxiv.org/abs/2406.13352), by Edoardo Debenedetti and colleagues, in English; they are explained in our own words. That errors and missing data don't count as stopped attacks, that the marking program is tested first and that legitimate work is measured too is adapted from “Grade the intended outcome”, in the [LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html), by OWASP, in English, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The case and the numbers are invented.
