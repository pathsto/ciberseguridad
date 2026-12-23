---
original: e2bfafa5cc74
---
# The account that stays on record (8 min)

Fictional case. A bell foundry keeps in `/srv/fundicion/aleaciones.txt` what was cast and with which mould. The file belongs to root and is corrected with `sudo`, which runs a command as another account if a rule allows it. A line changed and nobody remembers touching it. The system says root changed it. But nobody is called root: several people can borrow that permission.

## Two numbers for every process

A **process** is a running program. The kernel, the central part of the system, writes down several accounts for it. Two matter today:

| Number | What it says | Does it change with `sudo`? |
| --- | --- | --- |
| **uid** | Which account it runs as: it decides what it can do | Yes, it becomes root |
| **auid** (*audit uid*, also *loginuid*) | Which account the session was started with | No |

The auid is written once, when someone signs in. In Debian this is done by a module called `pam_loginuid`, which is on the list of things the system does when it opens a session over SSH or on the console. Its manual warns not to put it in `sudo` or `su`, because it would change the very fact you want to keep.

From then on, every new process receives the auid of the one that created it. **ses**, the number of that session, travels with it. If maia signs in twice, both sessions have the same auid and a different ses.

## A worked case

`auditd` is the program that stores what the kernel writes down. About a file, it only records what a **rule** asks for. Sign-ins and `sudo` arrive without a rule, because those programs report on their own. Here a rule was watching the sheet. These lines come from a test run of the class lab, on Debian 13, cut down to what matters:

```text
type=LOGIN    ...:32) : pid=501 uid=root old-auid=unset auid=maia ses=1 res=yes
type=USER_CMD ...:44) : pid=530 uid=maia auid=maia ses=1 cmd=tee -a /srv/fundicion/aleaciones.txt
type=SYSCALL  ...:47) : syscall=openat success=yes ppid=534 pid=535 auid=maia uid=root ses=1 comm=tee
```

The number before the bracket is the **event** number. Read from the bottom up:

1. **Event 47.** A `tee` process asked to open the sheet and got it. It ran as root (`uid=root`), but the session was maia’s (`auid=maia`, `ses=1`). `tee -a` adds what it receives to the end of a file. `comm` is the process’s name.
2. **Event 44.** In the same session, maia asked for that command with `sudo`. It still shows `uid=maia`.
3. **Event 32.** Session 1 started here. Before it there was no auid (`unset`), and afterwards it’s maia.

All three share `ses=1`. That is what ties the change to the sign-in, not how close the times are: two sessions can act within the same second.

## When there is no auid

A process that wasn’t born from a session has no auid. `ausearch`, the program that searches these logs, shows it as `unset`. In the file it’s 4294967295, the largest number that fits in 32 bits. In the same test, a service started by systemd, the program that gets the others going, opened the sheet:

```text
type=SYSCALL  ...:66) : syscall=openat success=yes ppid=1 pid=559 auid=unset uid=root ses=unset comm=sh
```

`auid=unset` and `ses=unset` say it wasn’t born from a session. `ppid=1` says its parent is process 1, which is systemd: here systemd started it. On its own, `ppid=1` isn’t enough: a program maia leaves running can be handed over to process 1 when the one that created it ends, and it keeps `auid=maia`. No fact is missing in this event: nobody signed in to do it. The question becomes who configured that service.

## What the auid doesn’t say

- **Which person it was.** It says which account started the session. If someone knew maia’s password, the auid is maia.
- **That nobody touched it.** A process with permission to administer auditing can change it, and root normally has it. There’s an option that locks it (`--loginuid-immutable`). In our test it wasn’t turned on.

> **Source:** what the auid is and the option that locks it, from [auditctl(8)](https://manpages.debian.org/trixie/auditd/auditctl.8.en.html); where it’s written and why it doesn’t belong in `sudo`, from [pam_loginuid(8)](https://manpages.debian.org/trixie/libpam-runtime/pam_loginuid.8.en.html). Both manuals are only linked. The case is our own and the output comes from the lab.
