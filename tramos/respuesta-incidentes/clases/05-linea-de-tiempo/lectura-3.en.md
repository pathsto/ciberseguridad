---
original: f38b47c26958
---
# Ten lines you can defend (8 min)

With the dates and the logs together there are hundreds of lines. Nobody can decide with that. The work is to reduce them to a few, each of which can be checked.

## What a line has

| Column | Example |
| --- | --- |
| Time, in UTC | `2027-05-11T17:28:50Z` |
| Fact | `ventas` comes in from 198.51.100.20 |
| Source | `/var/log/auth.log` |
| Quote | `Accepted password for ventas from 198.51.100.20` |
| What is deduced | It could be whoever changed the prices two minutes later |
| What is missing | Who was using the account |

**The fact and the deduction go apart.** The fact is what anyone can find again with the quote. The deduction is yours, and it says “could” if there is another possible explanation. If someone disagrees, they argue about that column and not about the whole report.

**What has no time goes in too.** It goes where you think it happened, says “no time” and explains why you put it there.

## Three mistakes that look fine

**1. Looking where there is most movement.** An update changes hundreds of files in a minute and covers up everything else. Before suspecting, look for that minute in the package log. If it is there, a single line explains the hundreds. If it isn't, keep looking: it could also be a restored backup or a change of permissions.

**2. Believing the oldest date.** A file with content from 2023 and created yesterday **wasn't on that disk in 2023**. There are two possible stories: it arrived yesterday and brought its date with it, as with `cp -p`, or someone gave it that date. The dates on their own don't say which.

**3. Counting once what happened twice.** If someone corrected a file in the morning, the only content date is the correction's. The change that was corrected is no longer in any date. It may be in a note, in a backup or nowhere.

## What the disk can't tell

- What was seen on a screen, or what went out over the network, if nobody logged it.
- What was in memory.
- What was deleted or overwritten, unless something was left over.
- Who was sitting at the keyboard.
- Why they did it.

“I found no traces” and “it didn't happen” are different sentences. The first says where you looked. The second calls for a source that would have recorded it if it had happened.

## Somebody else's file is handed over closed

If a file that nobody recognises shows up in the timeline, it isn't run. It is taken out of the image, its **hash** is computed, a number that changes if a single byte changes, and it is looked at only as text. Whoever studies it later receives the file, its hash and a record: which image it came from, where it was, what makes it suspicious and what isn't known.

## To decide

**Fictional case.** The ice cream shop also has this line, and Mirta doesn't know whether to include it:

```text
cron.log   2027-05-11T14:45:01-03:00 CRON[771]: (ventas) CMD (/home/ventas/copia-diaria.sh)
```

`copia-diaria` means “daily backup”. Think about what it lets you deduce and what it doesn't, and what you would look for before deciding. There is no written answer: the check has similar cases.

## To take away

- Each file keeps only its last change. The logs keep the earlier ones.
- `c` is for metadata and not for creation. The content date can be set by hand.
- First everything to UTC, and then the order.
- Fact, quote and deduction go in different columns. What is missing is written down too.

> **Source:** that the creation of the first suspicious files usually coincides with the logs of the intrusion, and bringing everything together like the pieces of a puzzle, from §14.7.6 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.dealing-with-compromised-machine.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Its example is a real attack from 2004. Changes: paraphrase, and our own columns and examples. The three mistakes and the list of what the disk doesn't tell are our own.
