---
original: 221b89c21932
---
# A deviation is a question (8 min)

Let’s work something out. You measure the same thing for fifteen days, and all fifteen are alike: nothing changed. What’s the chance that the last one falls outside the range of the other fourteen?

It falls outside if it’s the highest of the fifteen or the lowest. Since none of them is special in any way, the highest can be any of them, and so can the lowest: **2 in 15**, around 13%. With twenty hosts and one measure per host, that would be two or three alerts a day without anything having happened.

The calculation assumes comparable days and no ties, and in a real network that’s only half true. It’s good enough for what matters: **“outside the range” doesn’t mean “attack”**. It means there’s something to find out.

## Three things per deviation

So that an alert doesn’t end in “how odd”, you write three things:

1. **What changed**, with numbers: the measure, how much it used to be and how much it was.
2. **Which everyday explanation has to be ruled out**: something that could happen in that place without anyone doing anything bad.
3. **Which record rules it out or confirms it**, and what it should say.

**Fictional case.** In a puppet theatre, the lighting computer usually sends between 20 and 30 MB a day to a single address. Yesterday it sent 400 MB to two.

| | |
| --- | --- |
| **What changed** | Bytes: 400 MB, with a maximum of 30. Destinations: 2, it was always 1. The hours are the usual ones |
| **What has to be ruled out** | That someone uploaded the video of the show to the theatre’s website |
| **Which record does it** | The website’s: there has to be an upload at that time, from that computer and of a similar size |

Look at the last line. “Asking whether someone uploaded something” isn’t enough: a record is useful if it can **contradict** the explanation.

## The explanation has to cover everything

The website’s record shows a 380 MB upload. That explains almost all the bytes and one of the two destinations. Was the other one explained too? Only if the upload used both addresses. If not, the second destination is still open, even if it’s small.

It’s the most comfortable mistake: finding a good explanation for one part and stretching it to the rest.

## Complete one

In the same theatre, the box office sends 2 GB every night to the backup server, at 03:00 UTC. Last night, at that time, there was no flow at all. Complete the missing lines before going on:

| | |
| --- | --- |
| **What changed** | Bytes: almost 2 GB below the minimum. There was no activity at 03, which was a usual hour |
| **What has to be ruled out** | ______ |
| **Which record does it** | ______ |

You’ll use it in the check.

## How it ends

A deviation you’ve looked into ends in one of these three ways:

- **explained**: a record covers everything that changed;
- **unwanted**: a record shows that this wasn’t supposed to happen, whether it’s a mistake, a forgotten program or something worse;
- **open**: it isn’t known yet. You write down what’s left to look at, and you call it neither an attack nor a false alarm.

Robin Sommer and Vern Paxson studied why these methods are hard to use outside the lab. One of the reasons is this distance: a program like this reports what it hadn’t seen before, harmful or not, and whoever handles it needs to know what it means.

> **For reference only:** [Outside the Closed World](https://www.icir.org/robin/papers/oakland10-ml.pdf), §III.C, by Robin Sommer and Vern Paxson, in English. Paraphrase. The 2 in 15 calculation and the cases are our own.
