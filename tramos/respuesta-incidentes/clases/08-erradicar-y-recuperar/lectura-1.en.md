---
original: 046896ceb3a1
---
# What was left behind, and how they got in (8 min)

Someone got into a machine. It is already isolated, its disk has been copied and the credentials that could be read there have been changed. What's left is to **eradicate**: remove what the intruder left and close the way they got in. They are two different tasks, and the second is forgotten more often.

## Four ways back in

Whoever gets in usually leaves something for coming back even if the door is closed. That is called **persistence**. On a Linux machine you look for it in places like these:

| Place | What it is | What changes if someone touches it |
| --- | --- | --- |
| `~/.ssh/authorized_keys` | The SSH keys an account accepts, one per line | One more line is one more door |
| `/etc/cron.d/` | Scheduled tasks: when, with which account and which program | Something runs by itself, every so often |
| `/etc/sudoers.d/` | `sudo` rules: what an account can do with another one's permissions | An ordinary account becomes able to do everything |
| A script of your own, like the backup one | Commands that already run every day | A new line runs along with the rest |

The last one adds no file. That is why it is harder to see.

## Compare with something kept elsewhere

Looking at a machine and asking “is this strange?” isn't enough: a foreign file can have a very normal name. You compare it with a **reference**: a copy of its configuration, from before the incident and kept somewhere else.

`diff` compares two folders. `-r` goes into the ones inside; `-q` says only which files differ; `-u` shows the lines, and `-N` also shows those of a file that is on one side only.

**Fictional case.** At a print shop, Ramiro compares the reference for `mostrador` with what was on its disk:

```text
$ LC_ALL=C diff -rq referencia sospechoso
Only in referencia/etc/cron.d: limpiar
Files referencia/home/nadia/.ssh/authorized_keys and sospechoso/home/nadia/.ssh/authorized_keys differ
Files referencia/usr/local/bin/imprimir.sh and sospechoso/usr/local/bin/imprimir.sh differ
```

`referencia` is the reference and `sospechoso`, the suspicious one. `LC_ALL=C` asks for the messages in English, the same on every machine. `Only in` means it is on one side only, and `differ`, that they are different. With `-ruN` Ramiro sees the lines: `-` is what was there before, `+` what is there now and, with no sign, what stays the same.

```text
@@ -1 +1,2 @@
 ssh-ed25519 EJEMPLO-CLAVE-3C5D nadia@casa
+ssh-ed25519 EJEMPLO-CLAVE-J8RT nadia@casa
@@ -1,2 +1,2 @@
 #!/bin/sh
-lp /srv/cola/hoy.pdf
+lp -n 2 /srv/cola/hoy.pdf
```

Then Ramiro opens the print shop's list of jobs, where every change someone asked for is written down:

| Job | What |
| --- | --- |
| 14 | Print two copies of the day's sheet |
| 15 | Delete the `limpiar` (clean) task |

- **The missing task** is explained by 15.
- **`imprimir.sh`** (print) is explained by 14: it asks for two copies, and the line changed in that and nothing else.
- **The new key** is explained by nobody. It says `nadia@casa`, but that text at the end is a comment: anyone can write it. What counts is the key, and it ends differently from Nadia's.

A job explains **a change, not a file**. If 14 were about `authorized_keys`, you would still have to look at every line.

## The date isn't enough

Looking for “what has changed since Saturday” seems quicker. But a file's content date can be set by hand, and an intruder can set it back. Comparing the content doesn't depend on the date. If you have the dates from the disk, look at the metadata one too: `touch` doesn't set it back.

## What the comparison doesn't show

Ramiro removes the `J8RT` key. Finished? In the logs, the first foreign login was with another one: a key a supplier stopped using a year ago. **It was in the reference and is still on the machine**, so `diff` doesn't flag it. The reference says how the machine was before, not that it was right.

So there are two lists:

1. **What was left behind:** it comes from comparing.
2. **The entry point:** it comes from the timeline and the list of exposed credentials.

If only the first is closed, they come back through the second.

Before the check, cover the text and say why `diff` didn't show the supplier's key.

> **Source:** that eradicating may include removing persistence mechanisms and entry points, from RS.MI-02 in [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), by NIST, public domain in the United States. Changes: paraphrase. The `authorized_keys` format is in [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html); `/etc/cron.d`, in [cron(8)](https://manpages.debian.org/trixie/cron/cron.8.en.html); the `sudo` rules, in [sudoers(5)](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html), and the `diff` options, in [diff(1)](https://manpages.debian.org/trixie/diffutils/diff.1.en.html): link only. The print shop is our own. The outputs are from `diff` on two test folders; the file names and the deleted task were trimmed from the second one.
