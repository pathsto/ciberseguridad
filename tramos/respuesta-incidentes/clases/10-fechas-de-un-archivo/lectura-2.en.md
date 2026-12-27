---
original: 0f250e801861
---
# From the dates to the stories (8 min)

The dates don't bring the name of what happened. They bring the result. Whoever investigates goes the other way: they gather several stories and rule out the ones that can't leave that result.

## Three steps

1. **Write several stories**, not one. If you can think of only one, you haven't looked yet.
2. **Apply the rules to each one.** Which four dates would it leave?
3. **Rule out only with a date that doesn't fit**, and say which one. “It looks odd to me” rules out nothing.

What is left is what is **possible**. That a story fits doesn't say it happened: it says the dates don't contradict it.

## A case to complete

**Fictional case.** At a model railway club, `planos.txt` (plans) turns up:

```text
content      2024-05-20T11:00:00Z
metadata     2027-09-14T16:05:30Z
access       2025-08-01T10:00:00Z
birth        2027-09-14T16:05:30Z
```

Ramiro writes four stories about 14 September at 16:05:30:

| Story | Does it fit? | Why |
| --- | --- | --- |
| It had been on this disk since 2024 and it was renamed | No | The **birth** would be from 2024 or earlier |
| It was written from scratch at that moment | No | The **content** would be from that moment |
| It was brought with `mv` from another disk | Yes | It is explained below |
| A line was added to it | … | … |

Complete the last line on your sheet. The answer is at the end of the practice solution.

## `mv` does two different things

- **Within the same disk**, `mv` changes the name or the folder. It is the same file: the birth doesn't move.
- **Between two disks**, changing the name isn't enough. `mv` copies the file, gives the new one the content and access dates of the original, and deletes the old one. The birth and the metadata are from the move.

That is why “it was moved” isn't a complete story. It has to say where from.

## What other data tells them apart

Suppose two are left: `mv` from another disk, or a program that created the file and set those two old dates by hand. The four dates are the same in both. Looking at them for longer doesn't help.

You need a piece of data **that comes out differently depending on the story**, and that is somewhere else:

| Data | If it was brought from another disk | If the dates were set |
| --- | --- | --- |
| A backup of the other disk, from before the 14th | It may have the file with those two dates | There is no reason for it to have it |
| The command history | It may have the `mv` | It may have a command that changes dates |
| The metadata date, with more decimals | It doesn't separate: both leave it new | It doesn't separate |

“May” is there on purpose. If the backup has the file, the first story gains a lot. If it doesn't, perhaps it wasn't made in time.

> **Source:** that `mv` between two filesystems copies and keeps the content and access dates, from the [POSIX standard, mv](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/mv.html), **link only**. The three steps and the case are our own.
