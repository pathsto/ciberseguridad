---
original: 67b4cbe94e5f
---
# A key that's good for one thing only

## The sign on the dock

Fictional case, still at the lock. On the dock there's a sign showing the water level. Every minute it gets into the cabin's computer over SSH, asks for the level and leaves. Nobody is there to type a passphrase, so its private key sits in the sign unencrypted. The sign is outdoors and anyone can open it.

A key without a passphrase in a place like that can be lost. What you decide is **what whoever steals it takes away**. With a plain line in `authorized_keys`, they take a full terminal in the cabin.

## The limits go on the server

Each line of `authorized_keys` can start with **options**, before the key:

```text
restrict,command="bash /srv/esclusa/nivel.sh",expiry-time="20270122" ecdsa-sha2-nistp384 AAAA… cartel
```

They're separated by commas and have no spaces, except inside the quotes. At the end is the **comment**, `cartel` (sign). Anyone can write it and the server doesn't use it: it helps a person find their way.

| Option | What it limits | What it doesn't limit |
| --- | --- | --- |
| `command="…"` | What gets run. It's always that command, whatever the client asks for | Port forwarding |
| `restrict` | Forwarding, the terminal and the `~/.ssh/rc` file | Which commands get run |
| `expiry-time="…"` | Until when the key can be used to get in | What can be done in the meantime |

**Port forwarding** uses the SSH connection as a corridor: the client asks to reach, through the server, another program that may only listen on the inside. That takes no command at all, and that's why `command` doesn't stop it.

`restrict` has another advantage. If a future version adds something else that can be limited, it covers that too.

## A worked case

The sign's line says only `restrict`, without `command`. Someone opens the sign and copies the key.

1. **Can they ask for a terminal?** No: `restrict` denies it.
2. **Can they use the cabin to reach other programs?** Not with forwarding.
3. **Can they run `cat notas.txt`, or delete a file?** Yes. A single command doesn't need a terminal, and nothing on the line says which one is allowed. **`command` is missing.**

The name is misleading: “restrict” sounds as if everything were already closed.

## Choosing the command well

The fixed command runs with the account's permissions. It should do one thing only, be written with its full path, and neither open other programs nor take data from the client. What the client had asked for is left in the variable `SSH_ORIGINAL_COMMAND`. If your script runs it, the limit disappears.

You also have to watch who can write to `authorized_keys`. Whoever can change that file can lift their own limits.

## Complete it

The first row is solved. Complete the others with a reason:

| The sign's line | What's attempted | Is it possible? Why? |
| --- | --- | --- |
| `command="…nivel.sh"` | Reading `notas.txt` | No: `nivel.sh` runs, and the request is ignored |
| `command="…nivel.sh"` | Forwarding a port | … |
| `restrict,command="…nivel.sh"` | Forwarding a port | … |
| `restrict,command="…nivel.sh",expiry-time="20270122"` | Seeing the level on 25 January 2027 | … |

> **Source:** the format of the line and what each option does, from “AUTHORIZED_KEYS FILE FORMAT” in [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html). Only linked. The case, the advice about the command and the tables are our own.
