---
original: 2b522cd78988
---
# Narrowing what it reaches and testing both sides

## What the account doesn't solve

With an account of its own, `turnos` can still read any file that's open to every account and write in shared folders. Those files' permissions belong to other people, and they may be set wrong.

The unit file can narrow **what the service sees**, without touching those files. systemd builds it its own view of the folder tree, like the one a container has. Nothing changes for the rest of the machine.

| Directive | What changes for the service | What it leaves the same |
| --- | --- | --- |
| `ProtectSystem=strict` | The whole tree becomes read-only, except `/dev`, `/proc` and `/sys` | **Reading** |
| `PrivateTmp=yes` | It has its own `/tmp` and its own `/var/tmp`, where it can write | Everyone else's `/tmp` |
| `InaccessiblePaths=/path` | It can't get into that path, not even to read | Every other path |
| `ProtectHome=yes` | The same as the previous one, for `/home`, `/root` and `/run/user` | Personal data kept somewhere else |

The `StateDirectory=` folder is left out of the read-only part, so `turnos` goes on noting requests down. If a service writes in another folder, you make an exception for it with `ReadWritePaths=`.

The first row is the one most often misunderstood. **Read-only stops changing, not looking.** With `ProtectSystem=strict`, a service reads `/etc/passwd` and any other file its account can open. What it has no business reading is hidden separately, and you have to name it.

## One at a time, and both sides

If you add six lines and the service stops answering, you don't know which one it was. You add one, restart, and test two things: that it still does its job and that it can no longer do what that line was meant to stop. The second is the one people forget, because nobody complains if it's missing.

How do you test what a program can't do, if the program never tries? With a **probe**: another program that does try, run with the same unit file. The lab comes with one. It shows what the unit file allows, not what `turnos.py` does, and it only answers for what it tests.

The refusal message says who stopped it:

- `Permission denied`: the file's permissions aren't enough, a capability is missing or the path is hidden.
- `Read-only file system`: the read-only part stopped it. It doesn't say whether the account, without that, could write there.
- `No such file or directory`: from the service, that can't be seen.

## Three traps

- **`restart` may not tell you.** With the most common type of service, `systemctl restart` returns as soon as it launches the program. If it fails a moment later, it says nothing. Look at `systemctl status`.
- **A misspelled path.** If the path in `InaccessiblePaths=` doesn't exist, the service doesn't start, and you find out. With a hyphen in front, `-/path`, systemd skips it if it doesn't exist: the service starts and hid nothing.
- **One permission that undoes another.** A process with many privileges can take this view apart from the inside. That's why these lines go together with the account of its own and the ceiling on capabilities.

## A score isn't a test

`systemd-analyze security turnos` goes through the unit and shows, line by line, which restrictions it doesn't have. At the end it gives a number from 0 to 10: higher means more exposed. It's good for finding what's missing. It doesn't open any file or know what your service needs. Its manual makes it clear: a high number doesn't mean the service can be attacked.

## For you to decide without help

Fictional case. At a planetarium, a service reads the show calendar, `/srv/planetario/funciones`, and saves bookings in `/var/lib/reservas`. It has an account of its own, `StateDirectory=reservas` and `ProtectSystem=strict`. On the same machine is `/srv/planetario/escuelas`, with the phone numbers of the schools that visit. Any account can read it. Someone says: “It's already read-only: the phone numbers aren't leaving there”. Before the check, write down what you'd answer, which line you'd add and which two tests would show it. The reading doesn't resolve it.

## To take with you

- The safest service is the one that doesn't need to be on. Stopping and disabling are two things.
- First you write down what it needs. The rest is extra.
- An account of its own, one capability if needed and a ceiling. Giving and limiting are different directives.
- Read-only doesn't hide: what it has no business reading gets named.
- Each line is tested on both sides. The score says where to look.

> **Source:** `ProtectSystem`, `PrivateTmp`, `InaccessiblePaths`, `ProtectHome` and `ReadWritePaths`, and that a privileged process can undo them, from [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html); when it considers a service started, from `Type=` in [systemd.service(5)](https://manpages.debian.org/trixie/systemd/systemd.service.5.en.html); what the score measures, from `security` in [systemd-analyze(1)](https://manpages.debian.org/trixie/systemd/systemd-analyze.1.en.html). The man pages are only linked. The error messages and the two misspelled paths come from our own tests on Debian 13. The cases are our own.
