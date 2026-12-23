---
original: 1e5b73afe281
---
# What happened isn’t what was supposed to happen (8 min)

A baseline describes what **happened** over some days. It doesn’t know whether it was all right. Almost all its mistakes come from there, and none of them is fixed with more decimals.

## The window

The days you look at are called the **window**. In this class there are fourteen. Before believing a baseline, it’s worth asking it three questions:

- **Which things in this place don’t fit in that window?** What happens every so often may not have come up.
- **What was inside?** Everything that repeated on those days gets described as usual, whether anyone wanted it or not.
- **Is there a window?** A host that arrived today has no days to compare with.

For none of the three is the calculation enough. You need another piece of data: the list of tasks; the host’s **registration**, which is what gets written down when it arrives: what it’s for and who it has to talk to; or **what each host needs to reach in order to work**. That list is compared with the destinations of every host, including the ones that stayed within.

## When to calculate again

The NIST guide tells apart two ways of keeping the profile:

- **Static:** it doesn’t change until someone asks for another one. Over time it stops looking like the network, so it has to be redone.
- **Dynamic:** it adjusts itself with each new day. It doesn’t get old, but if something grows little by little, the baseline goes along with it and never alerts.

For a small network, a static baseline and a written rule will do. For example:

- it’s recalculated **when something changes on purpose**: a host arrives, a service moves, the opening hours change. You use the days after the change, not a mix;
- also, **every so often**, with a date written down;
- **days with an open deviation aren’t added**. An odd day stretches the range, and tomorrow it hides another one like it;
- the previous baseline is kept, so you can see how far it moved.

## Who decides

The program counts. It can’t decide that something **is all right**, because that isn’t in the flows.

It’s decided by whoever is responsible for that host or that service, who leaves it in writing: what is accepted, why, since when and when it gets reviewed. “It always does that” isn’t a reason. “It’s the price upload, sales asked for it, it’s reviewed in March” is.

If the network is yours, that person is you, and the written line is just as useful: three months from now you won’t remember.

## You decide

**Fictional case.** In a concert band there are four situations. For each one, think about whether the baseline works as it is, whether it has to be recalculated or whether another piece of data is needed, and which:

1. The sheet music archive moved to another server on Monday. Since then, five hosts have a new destination.
2. The press computer stayed within on everything. One of its three destinations isn’t on any list.
3. Today someone plugged in a computer for the conductor.
4. The program that counts the flows recalculates the baseline every night. Nobody has received an alert for two months.

There are no answers below: the ideas come back in the check and in the practice.

## To take with you

- Median and range, together: the median says what an ordinary day is like and the range, how far it went. An end that’s very far away gets looked into before it’s accepted.
- Outside the range is a question. You write what changed, which explanation has to be ruled out and which record does it.
- Within the range isn’t a permission. What was already wrong when you started looking also ended up in the baseline.
- The baseline is recalculated after a known change, without the days that are still open. Whether something is all right is decided by whoever is responsible for it, in writing.

> **Source:** static and dynamic profiles and their limits come from [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §2.3.2; the advice to reflect new hosts and services, from §6.2.3.3. By Karen Scarfone and Peter Mell, NIST, public domain in the United States. Changes: summary in Spanish, with our own rule and cases.
