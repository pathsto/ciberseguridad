---
original: 714253a5cc2d
---
# The code says it failed; the message, where

## A number for each ending

When a program finishes, it returns a number to whoever called it: its **exit code** or exit status. By convention, 0 means it finished well and anything else means something went wrong. In Bash it’s kept in `$?`, and it doesn’t last: the next command replaces it with its own.

A number is enough to know **whether** to go on. To know **where** it failed you have to put two things together: who returned it and what it said beforehand. With the server’s scripts, these are the cases:

| Code | Who sets it | What it means |
| --- | --- | --- |
| 0 | The script | It got to the end. It’s worth what **that** script checks, no more |
| 1 | The script | A requirement is missing or a step failed. The message says which |
| 2 | The script | It was called wrongly: it didn’t get to look at anything |
| 126 | Bash | It found the file and couldn’t execute it |
| 127 | Bash | It found no command with that name |

The 1 and the 2 were chosen by whoever wrote the scripts. The 126 and the 127 belong to Bash. When what it couldn’t execute or find is the script you called, **none of its lines ran**: it neither checked nor changed anything. If the message says `line` and a number, the script had already started, and what failed is something it called from there.

That’s a typical stumble on a new machine: depending on how they’re copied, the scripts arrive without the `x` permission. The output, from our own test:

```text
$ ./2-sitio.sh /tmp/otra 8080; echo "salida: $?"
bash: ./2-sitio.sh: Permission denied
salida: 126
```

`Permission denied` is about the script, not about `/etc/nginx`. It’s fixed with `chmod u+x`, and that’s one more step for the sheet.

## Codes hide one another

There are three places where the number you see isn’t the one you were looking for:

1. **Inside a script.** If the `nginx` program is missing, `nginx -t` gives 127, but the line says `nginx -t || exit 1`: the script exits with 1. The cause stays in the message, `nginx: command not found`.
2. **With `sudo` in front.** `sudo` returns the code of the program it ran. But if it couldn’t execute it, or if the password is wrong, it exits with 1. There, a 1 doesn’t prove that the script even started: look for a line that belongs to it. If the script is missing its `x`, with `sudo` you won’t see a 126 but `sudo: ./2-sitio.sh: command not found` and a 1, even though the file is there. Look at it with `ls -l`.
3. **Between several commands.** `a; b; c; echo $?` shows `c`’s code and nothing else, and it runs `b` even if `a` failed. With `a && b && c`, each one runs only if the previous one exited with 0: the chain breaks at the first one that fails, and `$?` is that one’s.

That’s why it’s better to run the scripts one at a time, each with its `echo "salida: $?"` right behind it, and to write down both pieces of data: the code and the last message.

## To complete: 1 without a network

Fictional case. On the second machine, the virtual network cable was left disconnected. The nephew runs 1. **Sample listing**, put together from the source code of apt 3.0.4, Debian 13’s version; it isn’t a machine’s output:

```text
$ sudo ./1-paquetes.sh; echo "salida: $?"
(shortened)
W: Some index files failed to download. They have been ignored, or old ones used instead.
(shortened)
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?
salida: 1
```

The script has two steps, each with its own stop:

```bash
apt-get update || exit 1
apt-get install -y --no-upgrade nginx curl || exit 1
```

The `W` is a warning and the `E`, an error. A passing network problem in `update` leaves a warning, and the command exits with 0. `install` exits with 100, and the `|| exit 1` turns it into 1.

The nephew concludes: “The installation failed, so nginx isn’t in the repositories.” Complete it: the step that stopped is …, the cause could already be seen in …, and what has to be fixed is … . The check asks you about it.

On the first machine this step always exited with 0, because the packages were already there. That 0 said nothing about the network.

> **Source:** what an exit status is, what `exit` returns, and how `&&` and `||` work, adapted from [Bash Shell Scripting/Exit Status](https://en.wikibooks.org/wiki/Bash_Shell_Scripting/Exit_Status), by the authors of Wikibooks, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); changes: translation, summary and our own examples. The 126 and the 127, from “EXIT STATUS” in [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html); `sudo`’s codes, from “EXIT VALUE” in [sudo(8)](https://manpages.debian.org/trixie/sudo/sudo.8.en.html), and its message when the `x` is missing, which wasn’t run, from [goodpath.c](https://github.com/sudo-project/sudo/blob/v1.9.16p2/plugins/sudoers/goodpath.c) and [sudoers.c](https://github.com/sudo-project/sudo/blob/v1.9.16p2/plugins/sudoers/sudoers.c), in Debian 13’s version; the 100 and `--error-on=any`, which makes `update` fail on passing problems too, from [apt-get(8)](https://manpages.debian.org/trixie/apt/apt-get.8.en.html); the two messages, from [update.cc](https://sources.debian.org/src/apt/3.0.4/apt-pkg/update.cc/) and [private-install.cc](https://sources.debian.org/src/apt/3.0.4/apt-private/private-install.cc/). All of that is only linked. The case and the table are our own.
