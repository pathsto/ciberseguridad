---
original: fde429c6a58a
---
# Each option opens or closes one thing

## A tool that doesn't decide for you

**bubblewrap** is a Linux program that builds a sandbox and runs another program inside it. You can use it without being an administrator, and its command is `bwrap`. It starts from an empty file system, and you put things in with options:

```text
bwrap OPTIONS program
```

Its README warns that it isn't a ready-made sandbox. The level of protection depends entirely on the options it receives. With `--bind / /`, which puts the whole disk inside, the program sees the same files as before, even though the command starts with `bwrap`.

## Today's options

| Option | What it does | What it doesn't do |
| --- | --- | --- |
| `--ro-bind SOURCE DEST` | Puts a folder inside, read-only | It doesn't prevent reading it |
| `--bind SOURCE DEST` | Puts it in and allows writing to it | What's written really stays outside |
| `--clearenv` | Empties the environment variables, except `PWD`, which says which folder you're in | It doesn't touch keys kept in files |
| `--unshare-net` | Gives it a network of its own, empty, with nobody else on it | It doesn't cover files or folders |
| `--symlink A B` | Creates in B a link that leads to A | It doesn't add anything that isn't there |

`DEST` is the path as seen from inside. Today we use the same one on both sides, and it's easier to read.

**Read-only isn't secret.** A key in a folder with `--ro-bind` can't be changed, and it can be read and copied. If the program doesn't need it, the folder doesn't go in.

**Order counts.** The options about files are applied in the order you write them. If a big folder comes after another one that is inside it, it covers it.

## The empty network also cuts what's at home

When people talk about removing the network, they think of the internet. Your machine also talks to itself: the address `127.0.0.1` leads to the programs listening there, such as a test database or a printer's panel. Many don't ask for a key, because they assume whoever calls is trusted. A generated program running on that machine can call them. With `--unshare-net`, its `127.0.0.1` is a different one, and there's nobody there.

## A case to complete

Back to the cooperative, a fictional case. The task is to add up the kilos. Everything is in `/home/rufina`: the keys in `claves`, the honey in `miel` and the results in `resultado`:

```text
claves/    miel/kilos.csv    miel/sumar.py    resultado/
```

This is the enclosure, without what Python needs to start:

```text
--ro-bind /home/rufina/miel /home/rufina/miel
--bind /home/rufina/resultado /home/rufina/resultado
--unshare-net
```

The email key is in an environment variable. On your sheet, complete the missing reason and the missing line:

1. `miel` goes in read-only, and not with `--bind`, because ______
2. The line ______ is missing, because ______

You'll compare it at the start of the next reading.

> **Sources:** what each option does and that the ones about files are applied in order, from the [bwrap manual](https://manpages.debian.org/trixie/bubblewrap/bwrap.1.en.html) in Debian 13. That it isn't a ready-made sandbox and that protection depends on the options, from “Sandbox security”, in the [bubblewrap README](https://github.com/containers/bubblewrap/blob/main/README.md). Both in English, link only: here they're summarized in our own words. The case and the table are our own.
