---
original: a8c97f7d4f05
---
# The attacker moves later

To compare with your table: C rejects everything, or does nothing. The first column tells you: it doesn't even complete the clean messages. With the successful attacks alone, B and C look the same.

## The test set is a known list

Go back to the club. Version B has a zero. Against what? Against ten messages written earlier, by someone who perhaps didn't know how B works.

An attacker has no reason to use those ten. They can look at what gets stopped and write another one. An attack made after getting to know the defence is called an **adaptive attack**.

A research group tested twelve recent defences against jailbreaks (messages someone uses to get the model to skip its rules) and prompt injection. Most had reported almost zero successful attacks. With attacks adapted to each one, the authors went above 90% successful on most of them. They were defences that depend on the model or on a detector, not permissions placed in a program. From there they draw two lessons that hold for any test set:

- A small, fixed list can mislead. It's easy to fit the defence to exactly those cases, without meaning to.
- Testing can show that a defence is broken. It can't prove that it's solid.

## So what is it for?

| The test set is good for | It isn't good for |
| --- | --- |
| Warning if an attack you already fixed works again | Saying that no other attack works |
| Comparing two versions on the same cases | Calculating what share of all possible attacks gets through |
| Seeing whether the defence breaks legitimate work | Knowing which kinds of damage you forgot to name |

That's why there are two different jobs. The old cases **stay**, because they warn. And every time a defence changes, someone reads it and writes new cases **for that defence**. An attack designed to get around a filter says little about a permission.

## When a test turns red

A red test means that what was left isn't what was expected. There are two ways out, and from a distance they look the same:

- **You fix the program**, because some damage came back or the task broke.
- **You change what is expected**, because whoever decides changed what the task is.

The second one is sometimes right. The question is what changed first. If the club now closes at 10 pm instead of 11 pm, what is expected changes, and you note who decided it. If the only new thing is that the test fails, changing what is expected **switches off the alarm** and leaves the problem.

Two checks help to tell them apart: that the damage the case was looking for is still written down, and that the case still turns red against the version with no defence.

## To decide

Fictional case. A report says: “Zero successful attacks: the agent is secure”. Before the check, rewrite that sentence with what's missing: how many cases, against which version, who wrote them and what they knew, which kinds of damage were looked for and how much legitimate work got done.

## To take with you

- Each attack goes in a pair with the same task without it. It's marked by the state everything ended in and by what got out.
- Three numbers. A zero alone doesn't tell a good defence from an agent that does nothing.
- What was cut short isn't stopped: you don't know.
- The test set warns if something comes back. To know anything about a new defence, you need attacks that take it into account.

> **Source:** the results on the twelve defences, from the abstract, and the two lessons, from “Lesson #1” and “Lesson #2” in §6, are adapted from [The Attacker Moves Second](https://arxiv.org/abs/2510.09023), by Milad Nasr and colleagues, in English, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The table, the checks for a red test and the cases are our own.
