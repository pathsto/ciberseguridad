---
original: a89ab5d832f1
---
# Whether what’s running is already the new one

## A name and a file

A **process** is a running program. When it starts, the system opens its file and holds on to it. It doesn’t look it up by name again.

In Linux, the name and the file are different things. The name is an entry in the folder that leads to the file. When you update, the new file takes the old one’s name:

| Moment | `/usr/bin/ejemplo` leads to | The process that was already running uses |
| --- | --- | --- |
| Before | The old file | The old file |
| After updating | The new file | **The old file**, now without a name |
| After restarting the process | The new file | The new file |

The old file doesn’t disappear while a process has it open. That’s why the program carries on without noticing, with the flaw inside. In the middle row, the package says “new version”, and that’s true. What’s running is the old one.

## Where you see it

`/proc` is a folder that the kernel, the core of the system, builds with data about each process. Each one has its own, named after its number (**PID**). Two files help here:

- `/proc/PID/exe` leads to the program that process is using.
- `/proc/PID/maps` lists the files it has in its memory. **Libraries** show up there too: shared code that many programs use, such as `libc` or the encryption one.

If the file no longer has a name, the kernel adds `(deleted)` at the end. Here, that’s the clue:

```text
/proc/4120/exe -> '/usr/bin/ejemplo (deleted)'
```

To see another account’s processes you need `sudo`.

## Libraries too

A web server doesn’t bring its own encryption code: it uses a library’s, which is another package. If the library is fixed, the server’s program hasn’t changed. Its `exe` will look fine and its `maps` will say `(deleted)`.

That’s why you have to look at both. In the practice you’ll see one in order and the other not.

## What to do

**Restart the process.** For a service, `sudo systemctl restart name`: it stops for a moment and starts with today’s files. `reload` asks the service to read its configuration again, and doesn’t guarantee that it changes program.

- `needrestart`, which is installed separately, looks for services still using old libraries. `sudo needrestart -r l` only lists them, without restarting anything.
- The **kernel** isn’t replaced while it’s running, in an ordinary installation: the new one is used after rebooting the machine.
- A program that starts and finishes, like `ls`, needs nothing: next time it already opens the new file.

These commands come from their manual pages: [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html) and [needrestart(1)](https://manpages.debian.org/trixie/needrestart/needrestart.1.en.html). We didn’t run them for this class. What was tested, on Debian 13, is replacing a program and a library, looking at `/proc` and starting the process again.

After restarting, you look again. “I restarted it” is what you did; the output of `/proc` is what happened.

## What this doesn’t say

- **Not seeing `(deleted)` doesn’t prove that everything is up to date.** It says that the process uses the file that has that name now. If that file is a version with the flaw, the answer to the second question is still “no”.
- **A program in Python or another interpreted language is misleading:** its `exe` leads to the interpreter, not to the `.py`. The interpreter being up to date doesn’t say which version of the `.py` it started with.

## You decide

Fictional case. It’s Monday. Tadeo updated the encryption library on Friday. The package shows the version that has the fix. The web server started two months ago, and its `/proc/PID/exe` leads to `/usr/sbin/nginx`, with nothing else. Tadeo writes in the report: “web server, covered”. What has he not looked at, and what might it show him? Think it over before the check.

## To take away

- There are three questions: where it comes from, whether it has the fix and whether it’s what’s running. Each one has its evidence.
- The signature is on the list; the hashes lead from the list to the package. That says where it comes from, not that it’s free of flaws.
- The original project’s number isn’t enough. You compare the source package’s version with the row for your Debian, and `dpkg` does the comparing.
- A new file on disk doesn’t change what’s already running. You look in `/proc`, at the program and the libraries, and you restart.

> **Source:** what `exe` and `maps` show and when they say `(deleted)`, from [proc_pid_exe(5)](https://manpages.debian.org/trixie/manpages/proc_pid_exe.5.en.html) and [proc_pid_maps(5)](https://manpages.debian.org/trixie/manpages/proc_pid_maps.5.en.html). That a file without a name still exists while a process has it open, from [unlink(2)](https://manpages.debian.org/trixie/manpages-dev/unlink.2.en.html). That a service may need restarting after an update, from [Debian’s security FAQ](https://www.debian.org/security/faq). The options of `needrestart`, from [its manual page](https://manpages.debian.org/trixie/needrestart/needrestart.1.en.html). All are only linked; the text and the cases are our own.
