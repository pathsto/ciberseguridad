---
original: 9a795bb64dfe
---
# Being able to show it did not change (9 min)

When something goes wrong, somebody is going to ask what happened. Answering takes logs, emails or spreadsheets from that moment. Everything kept in order to explain an event is called **evidence**.

Keeping it well has two parts. One is being able to show that it has not changed since you put it away. The other is not taking data that has nothing to do with it. This reading and the next one deal with the first.

## A hash, in two sentences

A **hash** is a number of fixed length that a program computes from the whole content of a file. The same content always gives the same number, and changing a single letter gives a very different one.

These two come from an almost identical line (*Heladera 2: 4 grados*, “Fridge 2: 4 degrees”, and the same with 8), including the line break at the end, computed with **SHA-256**, the way of computing hashes used in this class:

```text
Heladera 2: 4 grados
f31cffd234c53ac1afc3931fed2e87ba3586dc265cca5738f566419036daa933

Heladera 2: 8 grados
f719a967550c7abdcade566341aaf0ea7605a04c0d58c547cd62b6803965328a
```

They are 64 characters in hexadecimal, which uses the digits from 0 to 9 and the letters from `a` to `f`. You do not have to understand them: you have to compare them in full. Two equal SHA-256 hashes mean, for practical purposes, that the content is the same.

## A worked case

**Fictional case.** An ice cream shop lost the weekend’s stock. Sol, who runs it, wants to preserve the temperature log. This is what they do, in order:

1. **Collect the file without opening it or tidying it up.** They download it from the program that keeps it.
2. **Make a copy.** They will read and mark the copy. The original is not touched again.
3. **Compute the hash** of the original and of the copy, and see that they match.
4. **Write down** who, from where and when.

| File | Hash | Who collected it | From where | Date and time | Time zone |
| --- | --- | --- | --- | --- | --- |
| `temperaturas.csv` | `8d0b…` | Sol | Fridge program, export, 6 to 8 November | 2026-11-09, 09:15 | UTC−3 |

The hash is cut short so that it fits on the page. On the sheet it goes in full.

**Why the time zone.** The time zone says how far that time is from UTC, the reference time. UTC−3 means three hours less. The fridge program may record in UTC: its “12:15” and Sol’s 09:15 are the same moment. Without the time zone, they look three hours apart.

**Why the date is written like that.** “11/12” is 11 December in one country and 12 November in another. With year, month and day there is no doubt.

## Every time it changes hands

The list of who had the evidence and when is called the **chain of custody**. Each handover has what, when, from whom, to whom and what for:

| What | When | From | To | What for |
| --- | --- | --- | --- | --- |
| USB stick with the original | 2026-11-09, 11:00, UTC−3 | Sol | Leandro | To keep it in the safe |
| The same USB stick | 2026-11-12, 16:30, UTC−3 | Leandro | Sol | To compare it with the copy |

Read it as a chain: whoever hands over in one row has to be whoever received in the row before. If they are not the same, a handover is missing, even if each row is complete.

The hash and the chain help each other. The hash shows whether it changed. The chain says who had it.

> **Source:** what to write down about custody is summarized from [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), §4.1, and [NIST SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), §3.1.2. That a tiny change gives another hash, from its §4.2.2. Both are in English and are only linked. The ice cream shop and the tables are our own.
