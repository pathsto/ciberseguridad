---
original: 155781f97c3a
---
# The logs fill in the rest (8 min)

The dates say that something changed. A **log** says what happened, line by line, and keeps what came before. Three are nearly always useful on a Linux machine:

| Log | What it tells |
| --- | --- |
| Logins, `auth.log` | Which account came in, from which address and when it left |
| Packages, `dpkg.log` | Which program was installed or updated |
| Scheduled tasks, `cron.log` | Which task was changed and which was launched |

`cron` is the program that launches tasks at a set time. Not every machine keeps these files: some Debian machines have the logins and the tasks in another format, which is read with `journalctl`.

## Before bringing them together, a single time zone

Each source writes the time in its own way:

```text
auth.log     2027-05-11T14:28:50-03:00
dpkg.log     2027-05-11 14:32:00
file         2027-05-11T17:31:10Z
```

- **The first says its time zone.** `-03:00` is three hours behind UTC. To turn it into UTC you add three: 17:28:50Z.
- **The second doesn't say it.** `dpkg.log` writes the machine's local time, and you have to find out which one it was.
- **The third is already in UTC.**

If you put them in order without converting, the file ends up three hours after the other two. It actually happened in between.

**How do you find out the time zone?** With two clues that confirm each other:

1. The machine has it configured. On Linux, `/etc/localtime` is usually a link to a file with the name of a zone, such as `America/Lima`.
2. The same event appears in two sources. If `dpkg.log` says 14:32:00 and the files in that package changed at 17:32:00Z, the difference is three hours.

In UTC there is no time zone to guess and no daylight saving change. That is why the whole timeline goes in UTC.

## What has no time

Bash, the program that reads the commands in the terminal, keeps what was typed in `.bash_history`. By default it **doesn't keep the time** of each line, and it writes the file when the session closes. What is known:

- that the command is listed there;
- in what order those from the same session ended up.

It isn't known when each one was typed, or which lines are from one session and which from another. The date of the file says when the history was saved, not when a command was typed.

Sometimes another source helps. If the history says `chmod +x informe.sh` and the metadata date of `informe.sh` is 18:04:10Z, it **could** have been that command. It is noted as a deduction.

## What each log doesn't say

- **Logins:** it says which account came in, not which person. If the account is shared, even less so.
- **Tasks:** it says that it was launched, not what it did or whether it went well.
- **Packages:** it says what was installed, not whether it was good or who asked for it.

And they are all on the same machine: whoever gets to control all of it can delete or change lines. Two different sources that agree are worth more than a single one.

## To complete

We are still at the ice cream shop, three hours behind UTC:

| Source | What it says | In UTC |
| --- | --- | --- |
| Logins | `2027-05-11T14:28:50-03:00`, `ventas` (sales) comes in | 2027-05-11T17:28:50Z |
| Content date | `2027-05-11T17:31:10Z`, `precios.txt` | 2027-05-11T17:31:10Z |
| Packages | `2027-05-11 14:32:00`, `impresora` (printer) is updated | … |

Complete the last time on your sheet. The answer is at the end of the practice solution.

> **Source:** which logs to look at, and that they usually make it possible to reconstruct a chronology, from §14.7.5 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.dealing-with-compromised-machine.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: paraphrase and our own examples. **Link only:** when Bash writes the history, and that it keeps the time only if asked to with `HISTTIMEFORMAT`, from [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html); the format of each line in `dpkg.log`, with no time zone, from [dpkg(1)](https://manpages.debian.org/trixie/dpkg/dpkg.1.en.html), and that this time is the local one, from [dpkg's code](https://github.com/guillemj/dpkg/blob/1.22.21/lib/dpkg/log.c), in Debian 13's version.
