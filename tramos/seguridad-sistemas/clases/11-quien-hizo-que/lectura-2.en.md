---
original: 0ab480247010
---
# Anyone can write a line (8 min)

The **journal** is the general log of a Linux system with systemd: it gathers what programs, services and the kernel say. You read it with `journalctl`. A line looks like this:

```text
Dec 23 21:00:17 fundicion sshd-session[501]: Accepted password for maia from 127.0.0.1 port 38784 ssh2
```

Time, machine, program with its process number, and message. `sshd-session` is the part of the SSH server that handles each connection.

It looks as if the system vouches for all of that. It doesn’t: the message and the program’s name were written by whoever sent it. The guide from France’s cybersecurity agency (ANSSI) says so about the classic logging service, *syslog*: any service or component can ask it to record a message, **without authenticating**. The journal receives messages along that same path.

## Two kinds of fields

Behind each line there’s a card with more fields. `journalctl -o json-pretty` shows all of it.

| Chosen by whoever sends the message | Added by the journal |
| --- | --- |
| `MESSAGE`: the text | `_PID`: the number of the process that sent it |
| `SYSLOG_IDENTIFIER`: the name it claims to have | `_UID`: the account it was acting as |
| `PRIORITY`: how serious it says it is | `_COMM` and `_EXE`: the process name and the program’s file |
| | `_AUDIT_LOGINUID` and `_AUDIT_SESSION`: the auid and the ses |

The mark is the **underscore** at the beginning. The manual calls those fields *trusted*: the journal adds them, and the program that writes can’t change them.

## A worked case: two similar searches

- `journalctl -t sshd-session` brings what **claims** to be from `sshd-session`. `-t` compares with `SYSLOG_IDENTIFIER`.
- `journalctl _COMM=sshd-session` brings what was sent by a **process** with that name.

If both give the same, the names match. If the first brings an extra line, someone wrote under a name that isn’t theirs. It may be a deception or a badly configured program: the field shows the difference, not the intention.

## Trusted doesn’t mean true

The journal guarantees which process the message came from. It doesn’t check what the message says. And whoever runs a program chooses which one: they can copy one to their folder and call it `sudo`. Then `_COMM` rightly says `sudo`, because that is the process’s name. That’s why it helps to look at several fields together:

- `_EXE`, the full path. `/home/maia/sudo` is not `/usr/bin/sudo`.
- `_UID` and `_AUDIT_LOGINUID`, the account and the session.

A field can also be **missing**. In our tests, the messages from a very short program, `logger`, always arrived with `_PID` and `_UID` and without `_EXE`; in one of the two runs `_AUDIT_LOGINUID` was missing too. One possible explanation is that the process had already ended when the journal went to look. A missing field proves nothing bad: it makes you look at the others.

## Complete it yourself

Fictional case, written for the class. On a kite club’s server, two cards cut down:

```text
A  SYSLOG_IDENTIFIER=respaldo  _COMM=respaldo  _EXE=/usr/local/bin/respaldo  _UID=0     MESSAGE=copia terminada
B  SYSLOG_IDENTIFIER=respaldo  _COMM=python3   _EXE=/usr/bin/python3         _UID=1004  MESSAGE=copia terminada
```

The club’s backup program is `/usr/local/bin/respaldo` and it runs as root. The message says “backup finished”.

- The search `journalctl -t respaldo` brings ______.
- The search `journalctl _COMM=respaldo` brings ______.
- The one the club’s program didn’t send is ______, and the fields that show it are ______.
- About the other card I still don’t know whether ______.

It goes into the check.

> **Source:** that anyone can write without authenticating, adapted from §7.2.3 of [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), by ANSSI, [Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); changes: summary. The fields and their mark, from [systemd.journal-fields(7)](https://manpages.debian.org/trixie/systemd/systemd.journal-fields.7.en.html), and the searches, from [journalctl(1)](https://manpages.debian.org/trixie/systemd/journalctl.1.en.html), which are only linked. The line comes from the lab and the club’s case is our own.
