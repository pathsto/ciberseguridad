---
original: f8645a495e35
---
# The list is written first

## From the rule to the list

If you read the summary first, it’s easy to take what the summary tells as what matters. That’s why the list of what can’t be missing is written **before**, looking only at the rule. Three questions are enough to build it:

1. **Which facts does the rule name?** Each one is a line.
2. **What has to be the same, or come afterwards?** The same account, the same machine, an earlier request. Each one is a relationship.
3. **If the answer were “there was none”, which source would have to be complete?**

Fictional case. At a toy library, the rule is: “call the owner if an account that failed five sign-ins then got in from the same address”. The list from before:

```text
fact         | ? | failed     | five failed sign-ins
fact         | ? | successful | a successful sign-in afterwards
relationship | ? |            | the same account in the failures and in the success
relationship | ? |            | the same address in the failures and in the success
fact         | ? | complete   | the source had no gaps, if no success appears
```

The question mark is the event’s id, which you don’t know yet. It’s filled in later, with the records open.

## How a program looks for it

Once the ids are in, a short program, the **control**, can look for each line in the summary:

| Line | What it looks for | Example at the toy library |
| --- | --- | --- |
| **fact** | A sentence that names the event **and** its item | `J-09` and `successful` |
| **relationship** | **One single sentence** that names all the events **and** the item they share | `J-07`, `J-09` and `192.0.2.44` |

What matters is “one single sentence”. Look at these two:

> The caja account failed at 23:10 (J-07). At 23:40 there was a successful sign-in (J-09).

Both ids are there. If the control looked for them in the whole summary, it would say the relationship is there. By asking for one sentence that joins them with the item they share, it notices that it’s missing.

An **absence**, such as “there were no sign-ins from outside”, has no event that shows it. The control can’t look for its id: you read it yourself, and see whether the source was complete.

## One to complete

At the same toy library, another rule: “if more than 200 files are downloaded at night, call the owner, unless the same account gave notice before”. The summary says:

> At 02:15 the juegos account downloaded 340 files (K-05). There was a notice of a download noted at 17:00 (K-02).

Complete in your notes: “The facts the rule needs are there: …. The missing relationship is…. The line on the list would be: relationship | … | … | …. With this summary alone, the decision is… because…”.

> **Source:** separating the count of facts from the count of relationships, and searching with words and identifiers set beforehand, adapted from §4.4, table 2 and §6 of [The AI Sedition Acts](https://arxiv.org/abs/2612.13127), by Talasila and colleagues, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and a simpler version for records. The three questions, the control and the cases are our own.
