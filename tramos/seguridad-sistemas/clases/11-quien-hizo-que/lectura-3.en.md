---
original: 90e25318bf63
---
# What a log doesn’t prove (9 min)

A log is useful when you say how far it reaches. For each line it helps to write two sentences: what it shows and what it doesn’t.

## Opening isn’t changing

The foundry’s rule asks for writes to be recorded (`perm=wa`: *write*, and *attribute*, changing permissions or owner). The manual explains how it does that: recording every write would flood the log, so it looks at **which permission the file was opened with**.

In the test run, maia ran `sudo tee -a` on the sheet twice. The first time, a line was sent to it. The second time, nothing:

```text
...:47) : syscall=openat success=yes a2=O_WRONLY|O_CREAT|O_APPEND auid=maia uid=root ses=1 comm=tee
...:60) : syscall=openat success=yes a2=O_WRONLY|O_CREAT|O_APPEND auid=maia uid=root ses=1 comm=tee
```

Both events say the same, and only one changed the content. To tell them apart you need another source. `stat` shows the file’s last modification: it matched event 47 and was earlier than event 60. It isn’t perfect proof either: it keeps only the last one, and root can set a different date.

The event’s time is when the file was opened. A program can keep the file open and write later: here `tee` ended right away.

The event doesn’t say **what** was written either. For that you need the file from before and the one from after.

## Silence

A search that brings nothing can mean four things: it didn’t happen, nobody was watching, the log no longer keeps it, or the search was wrong. To be able to say “it didn’t happen” you have to show that the rule was in place at that moment and that the log reaches back that far. A rule added with `auditctl` is lost on reboot.

## Times

Inside one machine, the order comes from a single clock. Between two machines, it doesn’t. NIST’s guide on logs gives an example: the timestamps say A happened 45 seconds before B, when it actually happened two minutes after. Without knowing how far apart the clocks are, the order between machines isn’t proven.

## If whoever acted had root

With root you can delete that machine’s logs, change them or stop the program that writes them. A **copy on another machine**, sent at the time, changes one part:

- **What already left** is out of reach for whoever has root here, if that permission doesn’t also get them into the other machine.
- **What leaves afterwards** is sent by a machine that person controls. It may stop leaving, or leave made up.

The copy protects what it already received. It doesn’t make what it receives true.

There’s one more limit. A `sudo` rule that only allows adding lines to a sheet doesn’t give full root. Before discarding a log, look at what the rule allowed.

## Logs expose people too

NIST and OWASP, an organization that publishes security guides, warn that a log can gather personal data and even passwords. When someone types their password where the name goes, for example, the failed attempt may store it. That’s why who can read them is limited, and only the minimum is published.

## The same questions, on Windows

Windows keeps sign-ins in its security log: event **4624** is a successful logon and **4625**, a failed one. The names change, the questions don’t:

| Question | In the lab | On Windows |
| --- | --- | --- |
| Which account got in? | `auid` | *New Logon* |
| Which account was tried? | `acct` | *Account For Which Logon Failed* |
| What ties a session’s events together? | `ses` | *Logon ID* |
| Who recorded the report? | `exe` | *Subject* |

The most common mistake is reading *Subject* as the person who signed in. It’s the account that reported the logon, often the system itself.

## Decide it yourself

On a machine, `ausearch -k contratos` brings nothing from yesterday. The rule was added today at 9. Someone concludes: “nobody opened the contracts yesterday”. On paper: what can be stated, and which other source would you look at?

## To take away

- The auid says which account the session started with, and it’s still there after `sudo`. It says the account, not the person.
- In the journal, the fields with an underscore are added by the system. The message and the name are chosen by whoever writes.
- A write event shows that the file was opened for writing. It doesn’t show what changed, or whether anything did.
- A copy elsewhere keeps what already arrived, not the truth of what arrives later.

> **Source:** clocks and passwords in logs, adapted from §§2.3.1 and 2.3.2 of [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), by NIST, public domain; what not to store and how to protect it, from the [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary. Only linked: [auditctl(8)](https://manpages.debian.org/trixie/auditd/auditctl.8.en.html), for `perm`, and Microsoft’s pages on events [4624](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624) and [4625](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625). The reasoning about the copy is our own.
