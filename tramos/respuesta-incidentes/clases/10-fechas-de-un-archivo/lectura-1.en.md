---
original: 409d366eb47e
---
# Four dates, four rules (8 min)

Someone says: “this file is from 2019, the date says so”. Which date? In ext4, the filesystem of many Linux machines, each file has four. Each one has its rule, and none of them tells the whole story.

| Date | What it keeps | How `stat` shows it |
| --- | --- | --- |
| **Content** | The last time what the file says was written | `Modify` |
| **Metadata** | The last time the content was written or a piece of the file's data changed: permissions, owner, name or some date | `Change` |
| **Access** | The last read that was recorded | `Access` |
| **Birth** | When this file appeared on this disk | `Birth` |

`stat` is the command that shows them. Birth is also called creation.

**`Modify` and `Change` aren't the same.** Writing to the file moves both. Changing a permission moves only `Change`.

## The access date skips reads

Recording every read would mean writing to the disk every time something is read. That is why Linux comes with an option, `relatime`, that records a read in only two cases:

- if the saved access isn't later than the last change of content or metadata;
- if the saved access is more than a day old.

So an access date that doesn't move does **not** mean that nobody read the file.

## The same file or a new one?

Before looking at a date, ask yourself this question. It decides almost everything.

- **The action touches a file that was already there:** the birth stays the same. The others move or not, according to the table above.
- **The action leaves a new file**, like a copy: the birth and the metadata are from that moment. **The content and the access depend on the program.** It can set the time of that moment or copy the ones from the original.

Copying an old date onto a new file isn't a trick: many programs do it so that it isn't lost. In the practice you'll see which ones do and which don't.

## A worked case

**Fictional case.** A tailor's shop keeps `medidas.txt` (measurements). The times are in **UTC**, the reference that is the same everywhere, and that is why they end in `Z`:

```text
content      2027-03-02T10:00:00Z
metadata     2027-06-15T18:30:00Z
access       2027-03-02T10:20:00Z
birth        2027-01-08T09:00:00Z
```

Nora reasons like this:

1. **Since when has it been there?** This file appeared on this disk on 8 January.
2. **When was what it says written?** For the last time, on 2 March. There may have been changes before: they can't be seen.
3. **What happened on 15 June?** Something that moved the metadata and not the content. A change of name, of permissions or of owner is enough.
4. **Was it read after June?** Nothing was recorded. And here that says something: the saved access is earlier than the metadata, so `relatime` would have recorded the first later read.

Step 4 holds if the disk uses `relatime`. Other mount options don't record any read.

Before the check, cover the table and say which dates adding a line moves.

> **Source:** what each date keeps and what moves it, from [inode(7)](https://manpages.debian.org/trixie/manpages/inode.7.en.html); `relatime`, from [mount(8)](https://manpages.debian.org/trixie/mount/mount.8.en.html); the names `stat` shows, from [stat(1)](https://manpages.debian.org/trixie/coreutils/stat.1.en.html). All **link only**, in our own words. That changing the name moves the metadata in ext4 comes from this stage's tests. The tailor's shop is our own.
