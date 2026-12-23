---
original: b432e2a4ce1a
---
# Two states, two commands

## The password is one way in, not the account

To get into a machine you have to pass two questions. The first is **who you are**: it's answered with a password, an SSH key or something else. The second is **whether this account may sign in today**. On Debian, the second is answered by PAM, the set of modules that sign-in programs use: it looks at the account's expiry date, whichever way the person came in.

There's a command for each question:

- `sudo passwd -l name` **locks the password**. It adds a `!` in front of what's stored in `/etc/shadow`, so no password matches. That's one answer fewer to the first question. The others remain.
- `sudo usermod -e 1 name` **expires the account**. The 1 is a date: one day after 1 January 1970. Since it has already passed, the second question is answered no, for everyone.

An **SSH key** is a pair of files: the private part stays on the person's computer and the public part, in `.ssh/authorized_keys`, inside their folder on the server. It doesn't use the account's password for anything. That's why locking the password doesn't touch it.

## Looking at each state

They're seen with different commands, and each one keeps quiet about what it doesn't know:

| What you want to know | Command | Where to look | What it doesn't say |
| --- | --- | --- | --- |
| Whether the password works | `sudo passwd -S name` | Second column: `P` usable, `L` locked, `NP` empty | Whether the account expired, or whether there's a key |
| Whether the account expired | `sudo chage -l name` | `Account expires` | Whether there's a password or a key |
| Whether there's an SSH key | `sudo ls -l ~name/.ssh/authorized_keys` | Whether the file exists and isn't empty | Whether the server will accept it |

In the output of `chage -l` there's another similar line, `Password expires`. It's about the password: it forces you to change it when the date comes. The one that closes the account is `Account expires`.

This is the practice's test account, with the password already locked. It's real output, from a Debian 13; `grep` keeps only the line it's asked for:

```text
$ sudo passwd -S prueba
prueba L 2026-12-23 0 99999 7 -1
$ sudo chage -l prueba | grep 'Account expires'
Account expires : never
```

The `L` is there, and the account never expires. With those two facts, can anyone get in? The third one is missing: this account has a key.

**You complete it.** If `sudo usermod -e 1 prueba` is run after that, which line of that output changes and which stays the same? Write it down before going on: you'll check it in the practice.

## The date is the first closed day

`chage -E 2026-06-01` doesn't mean “until 1 June”. The account stops working **that day**. For someone who works up to and including 31 May, the date is 1 June. Days are counted in UTC: in Argentina, the change happens at 9 p.m. the day before.

Setting the date on the day the account is created works for someone with a known end, like a seasonal helper: it closes by itself even if nobody remembers. `sudo chage -E -1 name` removes the expiry.

## What looks closed and isn't

Service accounts usually have `/usr/sbin/nologin` as their shell, which shows a message and ends. Using it is right: a service doesn't need a terminal. But the shell is what opens **after** getting in. In this class's test, the SSH server accepted the sign-in of an account with `nologin` and a key, and kept its connection open. It didn't give it a terminal or run a command for it, because both go through the shell. But SSH can do other things that don't use it, such as passing connections on to other machines.

> **Source:** what `passwd -l` locks and what expiring the account adds, adapted from §8.4.4 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.user-group-databases.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/); changes: summary and a table of our own. The letters of `passwd -S`, from [passwd(1)](https://manpages.debian.org/trixie/passwd/passwd.1.en.html); the `!` and the date, from [shadow(5)](https://manpages.debian.org/trixie/passwd/shadow.5.en.html) and [chage(1)](https://manpages.debian.org/trixie/passwd/chage.1.en.html); that PAM looks at the account for every way of signing in, from `UsePAM` in [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html), and that it looks at the expiry, from [pam_unix(8)](https://manpages.debian.org/trixie/libpam-runtime/pam_unix.8.en.html). The manual pages are only linked. The output is from our own tests.
