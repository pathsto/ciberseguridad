---
original: 24f563f31355
---
# What switching off takes away (8 min)

A **trace** is something left over from what happened: a file, an open connection, a line in a log. They don't all last the same. Data is **volatile** if it is lost when the machine is switched off.

The **order of volatility** is the list of what gets collected, from what lasts least to what lasts most. It helps you decide what to do before someone presses the power button.

## Two questions, not one

For each trace, ask:

1. **Where does it live?** In memory, which is wiped when the power goes, or on disk.
2. **Does it survive a restart?** Here this means something precise: after a normal restart, can you read it with ordinary commands?

Often the first one answers the second:

| Trace | Where it lives | Does it survive? |
| --- | --- | --- |
| Which programs are running | Memory | No |
| Who the machine is connected to now | Memory | No |
| A saved document | Disk | Yes |

In three cases you have to look more closely.

## The program that was deleted while it was running

Each running program is a **process**, and Linux gives it a number, the **PID**. Deleting a file takes its name out of its folder. But if a process is using it, Linux keeps the contents until that process ends.

Meanwhile you can read it another way: `/proc/PID/exe`, with the number of the process in place of `PID`. `/proc` isn't on the disk: it is a folder that Linux builds on the spot to say what it is doing.

On a restart, the process ends and that way in disappears. Some of the contents may stay on the disk until other data overwrites them, but looking for them is a different job and nothing guarantees they will turn up.

## The `/tmp` folder

`/tmp` holds temporary files. In a new installation of Debian 13 it **lives in memory**, even though it looks like any other folder. An upgraded machine also moves it to memory, from the first restart. If someone configured it differently, or if `/tmp` has its own partition, it is on the disk.

And being on the disk isn't enough. An upgraded Debian may have a rule that **empties `/tmp` every time it starts**. There, the first answer is “disk” and the second, “no”.

## The logs

Debian 13 gathers the system's messages in a log called the *journal*. With the factory configuration, it is stored on disk if the folder `/var/log/journal` exists; if not, it stays in memory. A new installation of Debian creates it.

There is one more detail: ordinary messages can take up to five minutes to reach the disk. A normal restart saves them before switching off. A power cut may take the latest ones.

## A worked case

**Fictional case.** In a bookshop, the computer at the till is running a program that nobody installed. The owner wants to switch it off. Before anything happens, Nuria completes this table:

| Trace | Where it lives | Does it survive? | Why |
| --- | --- | --- | --- |
| The program that is running | Memory | No | A restart ends every process |
| The price list that changed today | Disk | Yes | It is a saved file |
| An odd file in `/tmp` | Disk: she checked last month | No | That computer empties `/tmp` when it starts |
| The system log | Disk: `/var/log/journal` exists | Yes | It stays in a file |

With that she already knows what can't wait until tomorrow: the program and the file in `/tmp`. Notice that Nuria **didn't guess** where `/tmp` lives: she had checked it before, when there was no hurry.

Before the check, cover the table and say the two questions you ask about each trace.

> **Source:** the order of volatility comes from [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), by Brezinski and Killalea, **link only**. Also link only: what `/proc/PID/exe` shows, in [proc_pid_exe(5)](https://manpages.debian.org/trixie/manpages/proc_pid_exe.5.en.html); `/tmp` in memory and how it is cleaned, in §§5.1.6 and 5.2.1 of the [Debian 13 release notes](https://www.debian.org/releases/trixie/release-notes/issues.en.html); the rule that empties a folder, letter `D`, in [tmpfiles.d(5)](https://manpages.debian.org/trixie/systemd/tmpfiles.d.5.en.html); where the journal is stored and how often it reaches the disk, `Storage=` and `SyncIntervalSec=`, in [journald.conf(5)](https://manpages.debian.org/trixie/systemd/journald.conf.5.en.html). The explanation, the two questions and the bookshop are our own.
