---
original: 51f15f97b1a5
---
# When a rule hands over more than it says

## sudo looks at the request, not at what happens next

`sudo` decides once, before starting the program. It compares the request with the rules and, if it passes, lets it run. From then on the program does what it knows how to do, with the account it was lent. That's why a short rule can hand over a lot, and to review it, it helps to ask three questions:

1. **What other requests match** what's written?
2. **What else can** the program **do**, once it's open?
3. **Who can change** what's going to be run?

## First question, worked out: the wildcard

A wildcard is a character that stands for others. In a rule's arguments, `*` matches any text, including spaces and slashes. Look at this example rule, for someone to read the week's orders:

```text
rocio ALL=(root) /usr/bin/cat /srv/pedidos/semana*
```

Whoever wrote it was thinking of `semana-32.txt` and `semana-33.txt`. But `cat` accepts several files, one after another. The `*` also matches a space and the name of a second file, which can be in any folder. The rule says “the week's orders” and hands over reading of the whole machine.

How is it fixed? By writing the exact name. Or without `sudo`: if Rocío only has to read one folder, read permission for her group is enough. Sometimes the best sudo rule is none.

## Negation doesn't subtract

Another form that looks cautious is giving everything and taking out what's dangerous. The `!` sign negates:

```text
rocio ALL=(root) ALL, !/usr/bin/bash
```

The negation names **one path**. The same program, copied under another name, no longer matches it and does match `ALL`. Besides, many other programs can open a shell. The `sudoers` manual says that subtracting commands from `ALL` generally doesn't work, and ANSSI asks for no negations (R42). It's fixed the other way round: instead of a list of what's forbidden, a list of what's allowed.

## Second question, for you to complete: the editor

A text editor opens the file it's asked to, and after that it can open others, save under another name or run a command. If `sudo` started it as root, it does all of that as root.

That's what `sudoedit` is for. It works in three steps:

1. It makes a temporary copy of the file, in the person's name.
2. It opens the editor **with the person's account**, on that copy.
3. When the editor closes, it writes the result to the original file, with the target account.

In a rule it's written without a path, because it's a feature of `sudo` itself:

```text
rocio ALL=(root) sudoedit /etc/pedidos.conf
```

**Your turn.** If from that editor Rocío tries to open a file only root can read, what happens? Which account is the editor running with? Write it down before going on: in the practice you'll see which account it runs with.

`sudoedit` also refuses to edit a file that sits in a folder where the person can write. The third question explains why: whoever can write in a folder can change which file is behind a name.

## Rules add up

`sudo` reads all the rules on the machine, and if several match a request, **the last one counts**. An exact file of yours isn't enough if the person is also in the `sudo` group: that other rule already gives them everything. That's why you look at the whole set, with `sudo -l`, which lists what an account can ask for. To look at someone else, whoever administers uses `sudo -l -U teo`.

The list shows the rules. To know whether they do what you wanted, you test **both sides**, with the person's account: a request that has to go through and several that don't.

> **Source:** wildcards, the order of the rules, the limits of `!` and programs that open others, from [sudoers(5)](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html); the steps of `sudoedit` and `-l`, from [sudo(8)](https://manpages.debian.org/trixie/sudo/sudo.8.en.html). They're only linked. R42 and the reason for `sudoedit` (R44), from §6.3.1 of [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), by ANSSI, [Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); changes: summary. The examples are our own.
