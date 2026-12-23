---
original: 532cfce085ef
---
# What kind of problem is it?

## Today nobody tells you the topic

In every class of the stage you knew what the case was about before reading it. If it was the one on permissions, you looked for permissions. A real failure comes without a title: it says “it doesn’t work,” and the first thing is to decide **where to look**.

That’s what grouping what you’ve seen into four units is for, according to who answers:

| Unit | Classes | Who answers | Typical questions |
| --- | --- | --- | --- |
| **The machine** | 1 to 3 | CPU, cache, memory, hypervisor | Is everything slow or just one thing? Is the host, the real computer, slow too? |
| **Processes** | 4 to 7 | The kernel (the core of the operating system), when a program runs or asks it for something | Is it running or waiting? One process or several? What did it ask for and what did it get back? |
| **Files and scripts** | 8 to 12 | The file system, permissions, the exit code | Which path? With which account? Who wrote that message? |
| **The server** | 13 to 15 | A service and its configuration | Is it written, loaded, enabled? Is it mine that’s answering? |

They’re a help to get started, not closed boxes: a single problem can cross two.

## The same symptom, two units

A symptom hardly ever points to a single cause. What tells causes apart is a test:

| What you see | It could be | Or it could be | What separates them |
| --- | --- | --- | --- |
| `Permission denied` | The file is missing a permission | A folder can’t be passed through | Who says it, which path it names, `namei -l` |
| `No such file or directory` | It isn’t there | It is, and it’s a link that leads elsewhere | `ls -l` |
| A repeated number | Two threads on the same variable | Two processes, each with its own | `ps -L`, and repeating it: does it happen always or sometimes? |
| The page shows something old | The change is written and not loaded | The new file ended up in another folder | Comparing the file it publishes with the response |

Look at the last column: none of the tests **fixes** anything. They only look.

## A worked case

Fictional case. Inés helps out at an animal shelter. She runs a script that copies photos to the page:

```text
$ ./copiar-fotos.sh; echo "salida: $?"
cp: cannot stat '/srv/refugio/fotos/luna.jpg': Permission denied
salida: 1
```

“The photo is missing its `r`,” someone says, and suggests `chmod 777 luna.jpg`. Before touching anything:

1. **Who’s speaking?** The line starts with `cp`, not with `bash`. The script started and got as far as `cp`: it isn’t the script’s `x`.
2. **What was it trying to do?** `cannot stat`: `cp` couldn’t even ask for the file’s data. That doesn’t take the photo’s `r` but the `x` of every folder along the path. If it had got through the folders and lacked the `r`, it would say `cannot open … for reading`.
3. **Which unit does it belong to?** Files and scripts. Neither the machine nor the server: nobody got as far as requesting the page.
4. **Which test separates “the file” from “a folder”?** Looking at the path, with the account that failed:

```text
$ id
uid=1004(ines) gid=1004(ines) groups=1004(ines),100(users)
$ namei -l /srv/refugio/fotos/luna.jpg
f: /srv/refugio/fotos/luna.jpg
drwxr-xr-x root root    /
drwxr-xr-x root root    srv
drwxr-xr-x ana  refugio refugio
drwxr-x--- ana  refugio fotos
                        luna.jpg - Permission denied
```

(Outputs prepared for the case.) Inés isn’t Ana and isn’t in the `refugio` group: on `fotos` she gets the class for everyone else, `---`. That’s where it stops. The suggested `chmod` changes nothing, because nobody gets as far as the photo. The repair is another decision, and it isn’t a technical one: does Inés have to see that folder? If the answer is yes, she’s added to the group and opens a new session.

The four questions take a minute. What they save is an afternoon of fixes in the wrong place.

> **Source:** the `x` of every folder to resolve a path, from [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html); `cp`’s two messages, from [copy.c](https://github.com/coreutils/coreutils/blob/v9.7/src/copy.c), from GNU coreutils 9.7, Debian 13’s version. Both are only linked to. On macOS, `cp` writes another text. The case, the tables and the outputs are our own.
