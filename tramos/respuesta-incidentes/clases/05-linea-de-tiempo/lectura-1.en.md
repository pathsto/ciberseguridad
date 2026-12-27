---
original: 6d27b700ed81
---
# Four dates, and no story (8 min)

Someone got into a machine and you want to know what they touched. The first thing people look at is the dates of the files. They are useful, with one limit that changes everything: **each file keeps only the last time**. If it was edited on Monday and on Wednesday, Monday is gone.

## The four

In ext4, the filesystem of many Linux machines, each file has four dates. The tools show them with a letter:

| Letter | Name | What it says |
| --- | --- | --- |
| `m` | modification | The last time the **content** changed |
| `a` | access | The last read that was recorded |
| `c` | change | The last time the **metadata** changed: permissions, owner, name or size |
| `b` | birth | When the file was created **on this disk** |

The `c` isn't for creation. That is the most common mix-up.

Changing the content moves the metadata too: that is why `m` and `c` usually go together. When they don't match, there is something to find out.

## What moves each one

We tested it on an Ubuntu 26.04, with ext4 and the default options:

| What was done | `m` content | `a` access | `c` metadata | `b` creation |
| --- | --- | --- | --- | --- |
| Create the file | Now | Now | Now | Now |
| Add text to it | **Now** | Same | **Now** | Same |
| Change its name (`mv`) or its permissions (`chmod`) | Same | Same | **Now** | Same |
| Read it | Same | Sometimes | Same | Same |
| Copy it (`cp`): the new file | Now | Now | Now | Now |
| Copy it keeping dates (`cp -p`): the new one | **The original's** | The original's | Now | Now |
| Give it another date (`touch -d`) | **Whichever is asked for** | Whichever is asked for | **Now** | Same |

Three things to look at in that table:

- **Reading leaves little trace.** Linux comes with an option, `relatime`, that records a read only if the previous one was older than the last change, or if more than a day has gone by.
- **The content date can be set by hand** or come from somewhere else. The metadata date is set by the system, and there is no common command to set it back.
- **A program may save in another way.** Some create a new file and give it the old one's name. Then the creation date is new too.

## A worked example

**Fictional case.** At an ice cream shop, the list `precios.txt` (prices) has these dates. They are in **UTC**, the reference time that is the same everywhere, which is why they end in `Z`:

```text
b  2027-02-01T12:00:00Z
m  2027-05-11T17:31:10Z
c  2027-05-11T17:40:02Z
a  2027-05-11T17:31:15Z
```

Mirta reasons like this:

1. **Creation, 1 February.** The file has been on that disk since then.
2. **Content, 17:31:10.** It is the last time that what it says changed. There may have been ten changes before: they can't be seen.
3. **Metadata, 17:40:02.** Nine minutes later something else changed: the name, the permissions, the owner or some date. It wasn't the content, unless someone set the 17:31 one by hand.
4. **Access, 17:31:15.** There was a read five seconds after it was saved. There may have been others before 17:40:02 that weren't recorded. After that time, with `relatime`, a new read would have moved this date.

Who changed it? **The dates don't say.** For that you have to go to another source.

Before the check, cover the tables and say which letter moves when a permission changes.

> **Source:** what each date records and what changes it, from [inode(7)](https://manpages.debian.org/trixie/manpages/inode.7.en.html); `relatime`, from [mount(8)](https://manpages.debian.org/trixie/mount/mount.8.en.html); which dates `touch` sets, from [touch(1)](https://manpages.debian.org/trixie/coreutils/touch.1.en.html). All of it **link only**, in our own words. The second table comes from a test of our own, with kernel 7.0 and `stat`. The ice cream shop is our own.
