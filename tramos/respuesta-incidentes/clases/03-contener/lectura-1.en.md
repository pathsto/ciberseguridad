---
original: 4faaee0a18a3
---
# Six ways to stop it (8 min)

**Containing** is keeping an incident from growing. It doesn't fix it: the foreign program, the stolen account or the mistake are still there. It stops the damage while you find out what happened.

There are many ways. We'll work with six, from the one that touches least to the one that touches most:

| Measure | What is done |
| --- | --- |
| **Pause the agent** | An agent is a program that uses an AI model to choose steps and carries them out. Paused, it takes no more of them |
| **Suspend an account** | Nobody can log in with it, and the sessions it had open are closed |
| **Cut outbound traffic** | The machine can't connect to the internet, and whatever it had connected is cut off. What comes in from outside and the inside network go on |
| **Isolate the whole machine** | It is disconnected from every network. It stays on |
| **Shut it down cleanly** | The system closes each program, saves what is pending and switches off |
| **Pull the power** | It switches off at once, without closing anything |

The names are a little misleading. In some systems, blocking an account's login doesn't close what was already open, and pausing an agent may wipe its memory. You check that beforehand, on a quiet day.

## What they cost in traces

A **trace** is something left over from what happened. These five don't last equally long:

| Trace | Where it lives | Does it survive a normal restart? |
| --- | --- | --- |
| An open connection | Memory | No. It can also close on its own |
| A process, which is a program running | Memory | No |
| A deleted program that is still running | Disk, with no name in any folder | No |
| A file in `/tmp` | Memory, on a new Debian 13 | No |
| The system log | Disk, if `/var/log/journal` exists | Yes |

With this table you already know what switching off takes away. But a measure can take a trace away **without switching anything off**: if it closes something, you can no longer see what was visible only while it was open. It isn't always immediate. In Linux, a connection that has been cut may stay on the list for some minutes: look at it right after cutting, without counting on it being there.

## Switching off isn't one single thing

NIST compares the two ways:

- **Cleanly**, the system closes files and deletes temporary ones. That looks after the data, but it can also give a harmful program the chance to delete its tracks as it closes.
- **Pulling the power**, none of that runs, and whatever temporary data was on the disk stays. In exchange, an open file may be damaged, and the last things noted in the log may not have reached the disk.

Both lose everything that lived in memory.

## A solved case

**Fictional case.** In a hardware shop, someone is using the account `ventas` (sales) to change prices. Olivia is thinking of suspending it, and answers six questions first:

| Question | Suspend `ventas` |
| --- | --- |
| What does it stop? | The changes made with that account |
| What goes on? | A program that account may have left running, and whatever other accounts do |
| What is lost? | The open session: it showed what address it was being used from |
| Who is left without work? | The two sales assistants, who share `ventas` |
| Who authorises it? | The owner. It was put in writing last month |
| How is it undone? | With a new password, and enabling the account |

Olivia looks at the third row and notes the address before suspending. Prices can be corrected later; the address can't.

Before the check, cover the table and say the six questions.

> **Source:** that containing is keeping the incident from growing, from RS.MI-01 in [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf); shutting down cleanly or pulling the power, from §5.2.2 of [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf). Both are by NIST, public domain in the United States. Changes: paraphrase. **Link only:** `/tmp` in memory, from §5.1.6 of the [Debian 13 release notes](https://www.debian.org/releases/trixie/release-notes/issues.en.html). The list of six measures, the six questions and the hardware shop are our own; the table of traces sums up class 2.
