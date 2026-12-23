---
original: b44437848bd4
---
# Solution: reconstructing a change

The numbers in this solution are the ones in the saved logs. On your machine they’re different; what has to match is where each one comes from.

## Part 1

- **Trusted fields:** the journal adds them, not the program that writes, and they start with an underscore. `_UID` is the account of the process that sent the message; `_EXE`, the path of its program; `_AUDIT_LOGINUID`, the account the session was started with.
- **`auid`** is the original sign-in account. **`perm`** looks at which permission the file was opened with, not at each write. **`--loginuid-immutable`** stops an auid from being changed once it’s set. Without that option, it takes a special kernel permission, which an ordinary account doesn’t have.

## Part 2

- **Your own auid:** the first three numbers are the same, your account’s. `sudo` changed the uid and left the auid. If you signed in some other way and the second was already 4294967295, so is the third. Process 1 has 4294967295: it wasn’t born from a sign-in.
- **Where each fact is recorded:**

| Name | Where? | auid |
| --- | --- | --- |
| `fallido` | In both | None: no session was opened |
| `ingreso` | In both | It appears here: it goes from `unset` to maia |
| `sudo` | In both | maia |
| `cambio` | Only in audit, because of the rule | maia, with uid root |
| `abrio` | Only in audit, because of the rule | maia, with uid root |
| `falso` | Only in the journal | maia, if the field arrived |

## Part 3

```text
fallido = journal 490
ingreso = journal 490
sudo    = journal 519
cambio  = audit 42
abrio   = audit 49
falso   = journal 529
sesion  = 1
auid    = maia
uid     = root
```

These also count: for `fallido`, `audit 22` and `audit 23`; for `ingreso`, `audit 27` and `audit 36`; for `sudo`, `audit 39`; for `falso`, `journal 531`. The failed sign-in and the successful one have the same process because they happened on the same connection.

- **Which one changed the sheet (step 3).** Audit alone isn’t enough: events 42 and 49 say the same, except for the time and the process numbers. The last modification is at 21:04:44.253. Event 42 is at .249 and event 49, at .673. Event 49 opened the file when it was already as it ended up.
- **The other `LOGIN` (step 6)** was asked for by `(systemd)`, which starts the account’s services when someone signs in. It’s session 2. The change says `ses=1`, the one from the `LOGIN` asked for by `sshd-session`.

**The timeline**

| Time | What happened | Source | auid / uid | What it doesn’t prove |
| --- | --- | --- | --- | --- |
| 21:04:36 | Wrong password for maia | journal 490, audit 23 | none / root (`sshd`) | Who typed it, or what it was |
| 21:04:40 | Session 1 opens | journal 490, audit 27 | maia / root (`sshd`) | That it was Maia: it shows someone had the password |
| 21:04:44.23 | Asks for `tee -a` with `sudo` | journal 519, audit 39 | maia / maia | Which line it was going to add |
| 21:04:44.25 | `tee` opens the sheet and it changes | audit 42 and `stat` | maia / root | What it said before: that takes another copy |
| 21:04:44.67 | Another `tee` opens it | audit 49 | maia / root | That anything changed: `stat` says it didn’t |
| 21:04:45 | Message that names Bruno | journal 529 | missing / maia (`_UID`) | That Bruno did anything |

## Part 4

The search `_COMM=sudo` doesn’t bring the two messages that name Bruno.

| Field | Real | Fake with `-t` | Fake with `--journald` | Did maia choose it? |
| --- | --- | --- | --- | --- |
| `MESSAGE` | `sudo`’s own | maia’s text | maia’s text | Yes, in the fake ones |
| `SYSLOG_IDENTIFIER` | `sudo` | `sudo` | `sudo` | Yes, in the fake ones |
| `_COMM` | `sudo` | `logger` | `logger` | Not as a field. They chose which program to run |
| `_EXE` | `/usr/bin/sudo` | missing | missing | No |
| `_UID` | 1000 | 1000 | 1000 | No |
| `_AUDIT_LOGINUID` | 1000 | missing, or 1000 | missing, or 1000 | No |

- **The three underscore fields in the file** didn’t get through: the journal put its own. `_UID=0` ended up as 1000 and `_COMM=sudo`, as `logger`.
- **Why `_UID` doesn’t tell them apart:** `sudo`’s messages arrive with the account of whoever ran it, also maia.
- **Which field to use:** `_COMM` is enough in this case, and `_EXE` is stricter. `_COMM` is fooled by a program of your own called `sudo`; its `_EXE` would show another path. For the action itself, audit is more useful: the `USER_CMD` and the `SYSCALL` don’t come from a text maia can send.
- **The copy, if maia gets full root after `ingreso`:**

| Facts | Local log | Copy on another machine |
| --- | --- | --- |
| `fallido`, `ingreso` | They could be changed or deleted | They had already left: worth the same as before |
| `sudo`, `cambio`, `abrio`, `falso` | They could be changed, deleted or never written | They may not have left, or left made up |

If something is missing from the copy, the gap is a fact too, but you only notice it if you know what should be there. With the case’s rule maia did **not** get that root: they can only add lines to the sheet.

## Part 5

1. The account `maia`, from the machine `BADAJO`, got in over remote desktop: type 10, *RemoteInteractive*. `BADAJO$` is in *Subject*: it’s the computer’s own account, which reported the logon.
2. `0xC000006A`: a misspelled or wrong password. Another code, `0xC0000064`, is about a misspelled account or one that doesn’t exist.
3. The *Logon ID* in *New Logon*, `0x5F2A1C`. It corresponds to `ses`. The 4625 doesn’t bring one for the account that failed because no session was opened, just as the failed sign-in had no auid.
4. **It supports:** both attempts arrived from the same address, 192.0.2.17. **It doesn’t support:** that the same person made them, or that the person is Maia. Behind one address there can be several machines and several people.

## Part 6

1. **False.** The message says `sudo` and names Noemí, but it was sent by `logger` from session 14, of Ulises’s account (fact D). It doesn’t show any `sudo` by Noemí, and the times being close doesn’t fix that. If you wrote “it isn’t enough” because Noemí could have had something to do with `sync.py`, that counts too: the question is still open, but the reason the report gives is false.
2. **False.** The reason it gives doesn’t work: a process started by systemd has no auid from the beginning, and `ppid=1` and fact G show that this is that case. If you wrote “it isn’t enough” because someone with root could have touched the logs, that counts too: that is still open, but a missing auid isn’t a sign that it happened.
3. **Not enough.** Event 812 shows it was opened for writing from Ulises’s session. It may have changed or not: `stat` keeps only the last modification, which is at 08:20:03.
4. **It holds.** `_UID=1002` and `_AUDIT_SESSION=14` show it, and `LOGIN` 801 opened that session. It speaks about the account, not the person.
5. **Not enough.** The same address isn’t the same person. The failed sign-in has no auid and no session to tie it to Ulises.

| Time | What happened | Source |
| --- | --- | --- |
| Yesterday, 18:10 | `sync.py` was modified. It isn’t known by whom | G |
| 07:51:02 | Wrong password for Noemí’s account | A |
| 07:51:30 | Session 14 opens, for Ulises’s account | A and B |
| 07:58:12 | That session opens the file for writing, as root | C |
| 08:19:40 | That session sends a message in Noemí’s name | D |
| 08:20:03 | The service opens the file; last modification | E, F and G |

**The last modification** was made by `vuelos-sync`: its event is from that second, and the 07:58 `tee` had already ended. Before accusing anyone, it’s worth asking who changed `sync.py` yesterday and what it’s for. That file belongs to Noemí’s account, and that says who can change it, not who did. With root, Ulises could too. Whoever uses Ulises’s account has to be asked about the message.

**What is missing:** what each one wrote, because there’s no copy of the earlier file; who modified `sync.py`; whether event 812 changed anything; who was using each account; whether someone with root touched the logs, since both accounts have `sudo` for everything.

**One change in what is logged:** also watch `/usr/local/lib/vuelos/sync.py` and the service’s unit, with the rules saved so that they come back after a reboot. Keeping a copy of the file at each change, or sending the logs to another machine, are good answers too.
