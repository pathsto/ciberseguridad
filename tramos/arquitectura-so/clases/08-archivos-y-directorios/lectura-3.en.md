---
original: c46678b54abf
---
# The disk that won’t empty

In the opening, removing the big file was enough for `df` to drop from 100 % to 10 %. This block gives you four tools to look at a full disk and a case where removing wasn’t enough, for you to decide.

## Four tools

| Command | What it shows |
| --- | --- |
| `df -h /` | How much space is used and free on the file system where `/` is, according to the file system itself |
| `du -sh /var/log` | How much the files it finds add up to when it walks `/var/log` and its subdirectories |
| `ls -l /proc/<PID>/fd` | Each open descriptor of the process, as a symbolic link to the path the file had when it was opened (class 6) |
| `stat -L /proc/<PID>/fd/<N>` | With `-L`, `stat` follows that link and shows the inode of the open file: its number, its size and its links |

In our own test, a process had a file open whose only name was later removed with `rm`. This is how its descriptor looked in `/proc`:

```text
lr-x------ 1 ana ana 64 Dec 19 02:28 3 -> /home/ana/prueba/ventas-viejas.log (deleted)
```

Linux shows the path the file had and appends ` (deleted)`.

## A case to decide

Fictional case. The hardware store’s machine runs `caja`, the point-of-sale program, which writes each sale to `/var/log/caja.log`. One day “No space left on device” shows up. The owner’s nephew does the same as in the video and removes the big file, but the disk is still full. Whoever maintains the machine gathers this (outputs built for the case, in the format of those from our own test):

```text
$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        20G   20G     0 100% /
$ sudo rm /var/log/caja.log
$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        20G   20G     0 100% /
$ sudo du -sh /var/log
41M     /var/log
$ pgrep caja
812
$ sudo ls -l /proc/812/fd
lr-x------ 1 root root 64 Dec 19 09:10 0 -> /dev/null
l-wx------ 1 root root 64 Dec 19 09:10 1 -> /dev/null
l-wx------ 1 root root 64 Dec 19 09:10 2 -> /dev/null
l-wx------ 1 root root 64 Dec 19 09:10 3 -> /var/log/caja.log (deleted)
$ sudo stat -L -c '%i %h %s' /proc/812/fd/3
131090 0 18253611008
```

On paper, without reading on, write down:

- why `df` didn’t drop after the `rm`, and what the three numbers on the last line say;
- why `du` doesn’t see the missing gigabytes;
- what you’d do to get the space back, what you’d check before doing it and what happens to the sales `caja` keeps writing;
- what these outputs don’t prove, even if you read them in full.

Decide on your own, without help: the check asks about these points.

## Takeaways

- For Linux, a name is an entry in a directory that points to an inode number. The inode stores everything else: size, owner, timestamps, where the bytes are and how many names it has.
- A path is resolved one component at a time, from the root or from the current directory; if a component is missing, the kernel gives `ENOENT`, and if it isn’t a directory and the path goes on, `ENOTDIR`.
- `ln` adds a name to the same inode and `rm` removes one. The file disappears only when it has no names and no open descriptors left. A symbolic link stores a path and can be left dangling.
- The calls that `ln`, `rm` and `mv` use (`linkat`, `unlinkat` and `renameat2`) change directory entries and link counts: none of them copies a file’s bytes.

> **Source:** what `df` shows, from [df(1)](https://man7.org/linux/man-pages/man1/df.1.html), section “Description”; what `du` adds up, from [du(1)](https://man7.org/linux/man-pages/man1/du.1.html), section “Description”; the links in `/proc/<PID>/fd`, from [proc_pid_fd(5)](https://man7.org/linux/man-pages/man5/proc_pid_fd.5.html); the `-L` option of `stat`, from [stat(1)](https://man7.org/linux/man-pages/man1/stat.1.html). The man pages are only linked and summarized in our own words. That Linux appends ` (deleted)` comes from our own test, with the account name and the folder changed. The hardware store case and its outputs are our own.
