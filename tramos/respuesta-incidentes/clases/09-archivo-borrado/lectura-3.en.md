---
original: c0337eb36602
---
# What can be claimed about what came back (8 min)

`icat` returned something. Now you have to say what it is, and how far it goes.

## With a hash and without one

A **hash** is a number calculated from the whole content: if a single byte changes, the hash changes.

- **If there is a hash from before deleting** and it matches, what was recovered is the same as the original. If it doesn't match, something changed, and the hash doesn't say what or how much.
- **If there isn't one**, which is the usual case, you can't claim that it is complete. You look for something else to compare with: a backup, an email that file travelled in, a last line you expected.

Having the exact size is no proof: `icat` always tries to reach the size in the entry. Nor is reading well: pieces of something else read well too.

In the practice you will have the hashes from before, because a program builds the image. It is so that you can check your prediction.

## One sentence per file

The sentence says which part was left and what it rests on:

| What there is | You can write | You can't write |
| --- | --- | --- |
| Only the name and the metadata | “There was a file `_ORARIOS.TXT` of 1,800 bytes” | What it said |
| A part of the content | “The beginning was recovered, up to this line” | “The file was recovered” |
| All of it, with the same hash | “What was recovered is the same as the original” | Who wrote it |

## What the entry doesn't keep

- **Who deleted it.** In FAT there are no owners or accounts.
- **When.** In the entries you are going to see there is no deletion date. There are the ones for creation, last write and last access, which doesn't include the time. Sometimes it can be narrowed down: if another file uses one of its clusters today, it was deleted before that other one got there.
- **Whether anyone read it.** The access date can be moved by a person or by a program that goes through the disk. And recovering the content shows that it was stored, not that anyone opened it.

Those questions need another source: the log of the machine where the disk was used, or asking.

## There isn't always this much left

Each file system deletes in its own way, and a disk can clear what was left. On many **SSDs**, the system says every so often which blocks it no longer uses, so that the drive can discard them. Linux does it with `fstrim`. After that, there may be nothing to recover.

That is why you don't promise. “I'll look at what is left” is true; “I'll get it back” isn't.

## Two precautions

**You work on a copy.** You calculate the hash of the original, copy it and check that the copy gives the same one. At the end you calculate it again, to show that nothing changed.

**What comes out is opened as text and never run.** You don't know what it is until you look at it, and a piece of someone else's program is still someone else's.

## To decide

**Fictional case.** At the library there are no hashes or copies. `icat` returns 1,500 bytes of `_AMILIAS.TXT`: it is a list in alphabetical order, and it ends in “Zárate”. Think about what you would write, what you wouldn't and what would change your mind. There is no written answer: the check has similar cases.

## To take away

- Name, metadata and content are lost separately. Each one proves something different.
- Before opening, you predict: which clusters it used and who uses them today.
- Free isn't intact, and having the exact size isn't being complete.
- The entry doesn't say who deleted it or whether anyone read it.

> **Source:** that SSDs can discard the blocks the file system doesn't use, from [fstrim(8)](https://manpages.debian.org/trixie/util-linux/fstrim.8.en.html), **link only**. Working on a copy and setting the main one aside, from §4.2 of [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), by NIST, public domain in the United States. Changes: paraphrase. Which dates a FAT entry has, from [File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table#Directory_entry), from Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: paraphrase. The sentences and the cases are our own.
