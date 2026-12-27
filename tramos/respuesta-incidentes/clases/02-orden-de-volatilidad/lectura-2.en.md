---
original: 9c057b7aa949
---
# In what order (8 min)

There are two well-known guides for ordering what gets collected, and they don't say the same.

| | RFC 3227, §2.1 (2002) | NIST's SP 800-86, §5.2.1.3 (2006) |
| --- | --- | --- |
| 1 | CPU registers and cache | **Network connections** |
| 2 | Network tables, **process list**, kernel statistics and **memory** | Login sessions |
| 3 | Temporary files | **Contents of memory** |
| 4 | Disk | **Running processes** |
| 5 | Logs stored on another machine | Open files |
| 6 | How the network is set up | Network configuration |
| 7 | Archived copies | Time on the machine |

Both are old. The programs have changed, but not the idea.

## Why they don't match

**They order different things.** The RFC goes from the CPU to archived copies, and says that its list is an example. NIST orders only what is volatile: the disk comes later, separately.

**And they use a different criterion inside memory.** The RFC puts the process list and memory on the same line: both go when the machine is switched off. NIST separates the connections and puts them first. Its reason is that a connection may time out or be cut, and that who is connected changes from one moment to the next.

They are two different clocks:

- **What is lost if it is switched off.** Connections, processes and memory are tied.
- **What can go on its own while you look.** There they aren't tied. Memory is still there while the machine is on, even if it keeps changing. A connection can be closed by the other side at any second.

There is another, practical reason: copying the whole memory takes much longer than listing the connections. If you start with the long one, the short one may no longer be there.

## A rule that works for both

1. First, **what can go on its own**: connections, processes and what depends on them. A deleted program depends on its process: if it ends, `/proc/PID/exe` is no longer there.
2. Then, **everything else that is lost on a restart**: a `/tmp` that doesn't survive, or a log that is in memory.
3. Last, **what survives**: the disk and the stored logs.

Inside each group, your question decides. If you want to know who the machine is talking to, you start with the connections. That is why two people can use different orders and both be right, if each one says why.

The list doesn't replace looking at the case. If you know that a process ends on its own within a minute and that the connection has been open for three days, the process goes first.

## Collecting little is a decision too

NIST says that what is worth collecting depends on what you need to know and that, when in doubt, it is worth collecting as much volatile data as you can. But each command takes time and touches the machine. In the practice you will have a maximum of six.

And what if the damage goes on while you collect? Sometimes you have to cut first, knowing what is lost. NIST recommends having the criteria for the decision written in advance, because it has to be made fast.

## To complete

**Fictional case.** In a chess club there is a suspicious machine, switched on.

| Trace | Place | Why |
| --- | --- | --- |
| The list of connections, with an address nobody knows | 1st | The other side can close it whenever it wants |
| A deleted program that is still running | 2nd | It can be read while the process lives |
| The login log, which is also copied to another computer straight away | 3rd | … |

Complete the last reason on your sheet, in one sentence. The answer is at the end of the practice solution.

> **Source:** connections first and the reason for it, that what gets collected depends on the need, and deciding with criteria written in advance, from §§5.2.1 and 5.2.1.3 of NIST's [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), public domain in the United States. Changes: translation and paraphrase. **Link only:** the order in the second column, from §2.1 of [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), by Brezinski and Killalea. The two clocks, the three-step rule and the club are our own.
