---
original: 303211559519
---
# When the permission is in the file

## A program that runs as its owner

Your password is stored in `/etc/shadow`, a file your account can neither read nor change. Even so, `passwd` lets you change it, and without any sudo rule. Look at its permissions (on your machine the size and date may differ):

```text
$ ls -l /usr/bin/passwd
-rwsr-xr-x 1 root root 118168 Apr  7  2025 /usr/bin/passwd
```

Where the owner's `x` would go there's an `s`. It's the **setuid** permission (*set user ID*): when someone runs that file, the program runs with the account **of the file's owner** and not with that of whoever called it. The owner is root, so `passwd` can write to `/etc/shadow`. There's also **setgid**, with the `s` in the group's place: the program runs with the file's group.

`sudo` itself works like this. It's a setuid root program that, before doing anything, looks up its rules.

## Two borrowed permissions

| | A sudo rule | A setuid program |
| --- | --- | --- |
| Where the permission is | In `/etc/sudoers` or `/etc/sudoers.d` | On the program's file |
| Who can use it | The accounts the rule names | Anyone who can run it |
| Who stops what shouldn't happen | The rule, and then the program | Only the program |
| How it's withdrawn | The rule is deleted | `sudo chmod u-s` on the file |

The third row is the one that matters. `passwd` has to check on its own that you're changing your password and not someone else's. If it has a bug, the bug runs as root for anyone who runs it. A program that wasn't written with that in mind shouldn't have setuid. ANSSI sums it up in R56: only trusted programs, from official repositories, and designed to be used this way.

## Finding them and justifying them

`find` looks for them by permissions. `4000` is setuid, `2000` is setgid, and `/6000` asks for either of the two:

```sh
sudo find / -xdev -type f -perm /6000 -printf '%M %u:%g %p\n'
```

`-xdev` stays on the same file system, so it doesn't go into `/proc`. If your machine has `/home` or another folder on a separate partition, you have to search there too. `%M` shows the permissions, `%u:%g` the owner and the group, and `%p` the path.

Then you ask each one where it came from. `dpkg -S` looks up which package brings that file, and `dpkg -V` compares the contents of a package's files with what was recorded when it was installed. If it shows nothing, it found no differences:

```text
$ dpkg -S /usr/bin/passwd
passwd: /usr/bin/passwd
$ dpkg -V passwd
$
```

A package name answers **where it came from**. The **what for** is missing: if nobody uses that feature on that machine, it can be withdrawn. And if no package brings it, someone put it there by hand: you have to know who and why before trusting it.

## What this search doesn't show

- That a program on the list is free of bugs. It says it has the permission, not that it uses it well.
- That the file is the original. The `dpkg` manual makes clear that `-V` isn't a security check: whoever could change the program as root could also change what was recorded.
- That the list will be the same tomorrow. ANSSI asks you to look at it again after each update, which can bring new programs with the permission or give it back to one you took it from.
- Other borrowed permissions. Linux lets you give a program a part of what root can do, *capabilities*, without any `s`. They're listed separately, with `getcap -r /`.

## Takeaways

- A sudo rule says who, where, as whom and what. If it names a command without arguments, it lets any of them through.
- `visudo -c` checks the writing; what the rule lets through is tested on both sides.
- Three questions for each rule: what else matches, what else the program can do and who can change it.
- A setuid program lends its owner to anyone who runs it. Each one needs an origin and a reason.

> **Source:** R56, the warning about updates (R57) and the search, from §6.4.3 of [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), by ANSSI, [Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); changes: summary and a different output for `find`. What the bit does, from [execve(2)](https://manpages.debian.org/trixie/manpages-dev/execve.2.en.html); `-S`, from [dpkg-query(1)](https://manpages.debian.org/trixie/dpkg/dpkg-query.1.en.html), and `-V`, from [dpkg(1)](https://manpages.debian.org/trixie/dpkg/dpkg.1.en.html); *capabilities*, from [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html). The manual pages are only linked. The table and the examples are our own.
