---
original: 11ce6e5378a7
---
# The whole disk, and not only the files (8 min)

To study a compromised machine you work on a **copy**. The original is put away: if something goes wrong, you make another copy and start again. If what gets spoiled is the original, there is nothing to go back to.

## Two ways of copying

| | File by file | Whole disk |
| --- | --- | --- |
| What it copies | The folders and files you can see | Every byte, in the same order |
| What was deleted | Doesn't come along | What hasn't been overwritten yet comes along |
| Free space | Doesn't come along | Comes along |
| Size | What the files take up | The size of the disk, even if it is almost empty |
| Time | Less | More |

NIST calls the first one *logical backup* and the second one *bit stream imaging*. The result of the second is an **image**: a file that holds, byte for byte, the same as the disk.

Why does what you can't see matter? Because deleting a file doesn't usually erase its contents. It removes its name from its folder and leaves the space available. As long as other data doesn't overwrite it, it may still be there.

**You don't always need the whole disk.** NIST gives an example: you don't take down a server used by hundreds of people to collect one person's files. If someone may later face a trial or disciplinary action, it recommends the image.

## With the machine off

A machine that is on writes to its disk even if nobody touches it. If you copy it like that, the beginning and the end of the copy are from different moments, and there is nothing to compare it with.

That is why you copy with the machine off and the disk connected to **another** computer. Turning it on “for a minute, to copy” doesn't work either: starting up already changes the disk.

Switching off has a cost too: what was in memory is lost. That is collected beforehand.

## A hash, in two sentences

A **hash** is a number that a program computes from the whole contents of a file or a disk. The same contents always give the same number, and changing a single byte gives a very different one.

We use **SHA-256**, which gives 64 letters and digits. The NIST guide is from 2006 and talks about SHA-1 and MD5; it warns that people had to move to a stronger one, such as SHA-256.

## Three hashes, and not one

| | When | What it shows |
| --- | --- | --- |
| 1 | Of the original, **before** copying | What everything else is compared with |
| 2 | Of the **copy** | If it matches 1, they have the same contents |
| 3 | Of the original, **after** copying | If it matches 1, copying didn't change it |

The third is the one most often forgotten. Without it, the copy may be fine and nobody knows whether the original is still the same.

## A worked case

**Fictional case.** At a notary's office, Amalia copies the disk of a computer that is already off, and notes:

| Step | Hash | What it leads to |
| --- | --- | --- |
| Original, 14:02 | `7c1e…` | It is the reference |
| Copy, 15:10 | `7c1e…` | The copy has the same as the original at 14:02 |
| Original, 15:55 | `7c1e…` | Copying it didn't change it |

The hash is cut short to fit on the page; in the record it goes whole. Then Amalia puts the original away and works on the copy.

Does that show that nobody touched the computer **before** 14:02? No. The first hash is from that moment, and it says nothing about what came earlier.

Before the check, cover the tables and say what each of the three hashes is for.

> **Source:** the two ways of copying, the server example, not copying the whole disk of a machine in use and the three hashes, from §§4.2.1 and 4.2.2 of NIST [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), public domain in the United States. Changes: translation, paraphrase and SHA-256 instead of SHA-1. That a deleted file may still be on the disk is in §4.1.3. The table of the three hashes and the notary's office are our own.
