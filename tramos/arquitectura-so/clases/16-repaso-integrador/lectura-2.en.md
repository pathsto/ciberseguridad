---
original: 4bbda2f7bbe4
---
# A test that separates, one change at a time

## Restarting isn’t a test

The server doesn’t answer and someone says “restart it.” Sometimes it comes back. What did you learn? Almost nothing: the restart changed many things at once and took away what there was to look at, such as which processes were running and which configuration they had loaded. It can also make things worse: if the configuration file is broken and the service was still using the previous version, after a restart it won’t start.

A **test that separates** meets three conditions:

1. It comes from **two possible causes**, written down beforehand.
2. It gives a different result depending on which one is true.
3. It looks without changing, or changes **a single thing** that you know how to undo.

When people are waiting, sometimes you have to get it working first and understand it later. In that case, copy what you can see beforehand: messages, codes, permissions, processes. It takes a minute and can’t be recovered.

## What you looked at before may not hold now

An observation talks about the moment it was made. If at 10 the permissions were fine and at 11 someone “tidied the folder,” the 10 o’clock listing rules out nothing about the 12 o’clock error. Look again, and put together the two outputs you’re going to compare: the one from before and the one from after **your** change, with nothing in between.

## The oral’s three steps

The oral is the spoken part of the final assessment, and you give it to yourself. It asks for three things about a decision: explaining it, predicting what happens if something changes and checking it. They’re the same steps as in a repair. An example with the hardware store’s price server, which answers on `127.0.0.1:8080`:

| Step | An answer that isn’t enough | An answer that is |
| --- | --- | --- |
| **Explain** | “I put `127.0.0.1` because that’s how it was in the class” | “With `127.0.0.1` it only answers the same machine. With `0.0.0.0` it would answer on any of its addresses, and nobody asked for that” |
| **Predict** | “If I change it, it may fail” | “If I change 8080 to 8081 in the file and don’t reload, 8080 keeps answering. After reloading, 8080 refuses and 8081 answers” |
| **Check** | “It works now” | “I request both ports before and after reloading, and write down the four results” |

The right-hand column has something in common: **it can be wrong**. “It may fail” is never wrong, and that’s why it doesn’t show that you understand.

If the prediction fails, it isn’t a disaster. Say so, look for which assumption was wrong and make another one. In an oral that’s worth more than an answer that adjusts itself to the result.

## To complete

Fictional case. On a farm, `cosecha.sh` saves the day’s report. Today it shows this:

```text
./cosecha.sh: line 7: /srv/quinta/informe.txt: Permission denied
```

There are two possible causes:

- **A.** The file already exists, belongs to another account and won’t let you write to it.
- **B.** The file doesn’t exist and the folder won’t let you create it.

Someone suggests running it with `sudo`. Complete this on paper before going on:

1. `ls -l /srv/quinta` separates A from B because…
2. Running it with `sudo` doesn’t separate them because…
3. And it also leaves something new, which can break tomorrow’s run: …

The check doesn’t ask about it. You’ll find the answer while working on the practice.

> **Source:** that an ideal test rules out one group of hypotheses and supports another, that active tests can change later results, that the first thing is for the system to work as well as it can and that this doesn’t stop you from keeping evidence, from [Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/), by Chris Jones, in *Site Reliability Engineering* (Google, 2017), [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/): it’s only linked to. The oral’s three steps are those of the stage’s assessment. The cases and the table are our own.
