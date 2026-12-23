---
original: 0b978cc87494
---
# A rule that gets it right can fill the queue (8 min)

An intrusion detection system (IDS) is a program that watches traffic, compares it with rules and **raises an alert** when something matches. Someone has to read those alerts. If almost none of them is any use, people stop reading them, and the useful ones go with the rest.

The first surprise is where the noise comes from. The rule doesn’t have to be bad.

## A worked case

**Fictional case.** In one day, 10,000 connections cross the network of a workshop that makes sleds. Of those, 10 are a problem. A rule detects 9 of those 10 and also alerts on 1% of the others.

1. **The problems.** It alerts on 9 and misses 1.
2. **Everything else.** That’s 10,000 − 10 = 9,990 connections. 1% gives 99.9.
3. **The queue.** 9 + 99.9 gives about 109 alerts.
4. **What’s useful.** 9 out of 109, roughly one in twelve.

| | Connections | With an alert | Without an alert |
| --- | --- | --- | --- |
| They’re a problem | 10 | 9 | 1 |
| They aren’t | 9,990 | about 100 | about 9,890 |

The rule is seldom wrong: once in a hundred. But it has 9,990 chances to be wrong and only 10 to be right. **How much of the queue is useful depends on the rule and also on how many problems there are.** That’s why a rule that works well in one place can be pure noise in another.

## Three numbers, not one

To compare a rule before and after touching it you need three counts:

- **useful alerts:** the ones about a problem;
- **useless alerts:** the rest;
- **missed cases:** problems left **without any alert**.

The third one counts problems, not alerts. If one problem raised three alerts and two remain, no case was missed. If it raised one and that one was silenced, it was.

That number doesn’t come from the queue: what raised no alert isn’t there. It comes from another source, such as the server’s log or someone who reports it. That’s why it’s always “missed cases **that we know of**”.

## Two ways of being useless

The workshop has a rule called “Someone opened the boiler console”. It alerts on any connection to port 8080 on a server. Look at two useless alerts:

- **The rule was wrong.** Someone looked at the canteen menu, which is also served on 8080, on another server. The alert says the console was opened and nobody opened it.
- **The rule was right about something allowed.** The person in charge of the boiler opened the console, as they do every Monday. Exactly what the alert says happened, and they had permission.

Two questions tell them apart, in this order: did what the alert says happen? If it did, was it allowed?

Separating them matters because they’re fixed differently. In the first, you have to change what the rule looks for. In the second, the rule is fine, and correcting it would make it worse: what’s missing is writing down a permission.

Many people call both a “false positive”. The NIST guide defines it as taking something benign for malicious, and both fit there. A 2022 study with security analysts shows the difference: a *false alarm* goes off without any security event having happened; a *benign trigger* is a true alarm about something the organization accepts for a business reason.

> **Reference only:** [NIST SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), end of §2.2, and [99% False Positives](https://www.usenix.org/system/files/sec22-alahmadi.pdf), by Bushra Alahmadi, Louise Axon and Ivan Martinovic, §6, both in English. Paraphrased; the workshop and the numbers are our own.
