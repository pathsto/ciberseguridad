---
original: 7fcb6db7a517
---
# Looking changes things too (8 min)

You can't look at a machine that is on without touching it. NIST puts it like this: almost any action, by a person or by the system itself, changes some of the volatile data. That isn't a reason not to look. It is a reason to **write down what you added**.

## What you add

| What you do | What stays on the machine | How you recognise it |
| --- | --- | --- |
| Run a command | A process, which sometimes sees itself in the list | The command and the time |
| Log in over SSH, the encrypted connection for using another machine | One more connection and a login in the log | It is your address and your account |
| Read a file | Its **access date**, the date of the last read, may change | It matches your command |
| Type commands in a session | The history, a file with what was typed | They are yours |

The **access date** is misleading. If you read a file at 10:05, that may become its last read, and the one that was there before is lost. If it doesn't change, that doesn't say nobody read it either: on the disk, Linux comes with an option (`relatime`) that often doesn't update it. In Debian 13's in-memory `/tmp` it is updated on every read.

That is why RFC 3227 asks you not to run programs that read every file on the machine: they change thousands of dates at once.

## It is stored outside

What you collect doesn't go on the machine you are looking at:

- writing to its disk may overwrite something deleted that could still be recovered;
- whoever got in could read it or change it;
- if the machine doesn't start again, you are left with nothing.

For each thing you note the command, the time and the **hash**: a number calculated from the whole contents of a file, which changes if a single byte changes.

If today's hash is the one you noted, it shows that **your copy hasn't changed since then**. It doesn't show that the program is good or bad, or that the machine told you the truth.

## What you won't see

**The machine can lie.** `ps` and `ss`, the commands that list processes and connections, are programs on that same machine. Whoever controls it could change them, or change the system that answers them. The RFC asks you to bring your own programs, and warns that even then they may not show everything. In this practice we use the machine's own, because you set up the scene yourself. In a real case you write that doubt down.

**We don't copy the whole memory.** It needs special tools and huge files. Without it you miss, for example:

- keys or texts that a program had open;
- changes the program made to itself after starting;
- remains of processes that had already ended.

`/proc/PID/exe` returns **the file the process started from**, not what that process has in memory.

**“It isn't there” and “I couldn't look” aren't the same.** If a command answers that permission is missing, the right sentence is the second one.

## It goes in the log

The **incident log** (*bitácora* in this stage's files) is the list of what was known, decided and done, with its time. Each thing you collect is an **action** (`accion`), and its evidence is the file with its hash:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
7,2027-03-02T13:05:00Z,2027-03-02T13:06:00Z,nuria,accion,Saved the list of connections of the till,It is what can go on its own,"conexiones.txt, sha256 5e71c0a4…",
```

The columns are number, time it happened, time it was noted, who, type, what, reason, evidence and which entry it corrects. The times are in UTC, the reference time that is the same everywhere; that is why they end in `Z`. The last column is empty because this entry doesn't correct another.

## Takeaways

- For each trace, two questions: where it lives and whether it survives a restart.
- First what can go on its own, then everything else that is lost on a restart, and last what survives.
- Looking adds processes, connections and dates: write down yours so you don't mix them up later.
- A matching hash says your copy hasn't changed. It says nothing about what the machine didn't show.

> **Source:** that almost any action alters what is volatile and that a compromised system may return false data, from §§5.2.1 and 5.2.1.1 of NIST's [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), public domain in the United States. Changes: paraphrase. **Link only:** not changing the access dates of every file and not trusting the machine's programs, from §§2.2 and 5 of [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), by Brezinski and Killalea; `relatime` and `strictatime`, from [mount(8)](https://manpages.debian.org/trixie/mount/mount.8.en.html); what `/proc/PID/exe` returns, from [proc_pid_exe(5)](https://manpages.debian.org/trixie/manpages/proc_pid_exe.5.en.html). The table, the reasons for storing outside and the examples are our own.
