---
original: c9ad0202850d
---
# The log that doesn’t get created

In class 7, the trace of `agenda`, the appointment program at Sofía’s medical office, included an `EACCES`, when opening its log, that was left pending. This block gives you four tools and three facts so you can decide for yourself what happened and how to fix it.

## Four tools

| Command | What it shows |
| --- | --- |
| `id` | Without arguments, the account and the groups the shell runs with; with an account, the ones that account has according to the system |
| `ls -ld <folder>` | The permissions of the folder itself, not of what’s inside it |
| `namei -l <path>` | Each component of the path, from `/`, with its permissions, its owner and its group; if a component doesn’t exist, it says so |
| `stat -c '%A %a %U %G %n' <path>` | The permissions in letters and in octal, the owner and the group |

## Three facts that change the picture

- **A new group counts from the next session on.** A process inherits its groups from whoever launched it. If root adds an account to a group, the shell that account already had open doesn’t find out. In our own test, after `adduser lucia ferreteria`, `id lucia` already showed `1003(ferreteria)`, but in a session Lucía had opened earlier, `id` still showed `groups=1002(lucia),100(users)` and `ls /srv/ferreteria/pedidos` still gave “Permission denied.” In a new session, she got in.
- **Root skips the read and write permissions.** A root process reads and writes any file. To execute, however, one of the three classes has to have `x`: in our own test, root ran `./cierre.sh`, a script in `-rw-r-----`, and got “Permission denied.”
- **Only root changes a file’s owner.** The owner can change the permissions and hand the file to another of her groups, but not to another account.

## A case to decide

Fictional case, the one from class 7. Sofía runs `agenda` with her account. The line that was left pending is this one:

```text
openat(AT_FDCWD, "/var/log/agenda.log", O_WRONLY|O_CREAT|O_APPEND, 0644) = -1 EACCES (Permission denied)
```

Whoever maintains the computer gathers this (outputs from our own test on Debian 13, with the account number changed):

```text
$ id
uid=1000(sofia) gid=1000(sofia) groups=1000(sofia),100(users)
$ namei -l /var/log/agenda.log
f: /var/log/agenda.log
drwxr-xr-x root root /
drwxr-xr-x root root var
drwxr-xr-x root root log
                      agenda.log - No such file or directory
```

And considers three fixes:

1. `sudo chmod 777 /var/log`
2. Always run `agenda` with `sudo`.
3. Create the file beforehand, empty, with Sofía as the owner: `sudo install -o sofia -g sofia -m 640 /dev/null /var/log/agenda.log`.

On paper, without reading on, write down:

- why the kernel answered `EACCES` and not `ENOENT`, if the file doesn’t exist, and which letter of which component decides it;
- which of the three fixes you choose and what each one does to the other accounts and the other programs on the machine;
- how you would check that your fix worked;
- what these outputs don’t prove.

Decide it on your own, without help: the check asks about these points.

## To take away

- `ls -l` shows the type and three groups of three permissions: owner, group and others. Each group is a number from 0 to 7: read 4, write 2, execute 1.
- The kernel applies **just one** class to each account: the owner’s if it’s the owner, the group’s if it’s in the file’s group, and otherwise the others’. The classes don’t add up.
- In a directory, `r` reads the list of names, `w` changes it and `x` lets you look up a name and go through. Each folder in a path needs its `x`; if it’s missing, `EACCES`.
- What changes a file’s bytes is decided by the file; what changes the list of names is decided by the folder, and the `t` adds that you have to be the owner.

> **Source:** that `id` without arguments shows the process’s identity and with an account that account’s, from [id(1)](https://man7.org/linux/man-pages/man1/id.1.html), section “Description”; the output of `namei -l`, from [namei(1)](https://man7.org/linux/man-pages/man1/namei.1.html); the `%A`, `%a`, `%U` and `%G` formats, from [stat(1)](https://man7.org/linux/man-pages/man1/stat.1.html); that groups are inherited through `fork` and kept across `execve`, from [credentials(7)](https://man7.org/linux/man-pages/man7/credentials.7.html), section “User and group identifiers”; that root skips the read and write checks but needs at least one `x` to execute, from [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), section “Bypassing permission checks: superuser and capabilities”; who can change owner and group, from [chown(2)](https://man7.org/linux/man-pages/man2/chown.2.html), section “Description”; the `-o`, `-g` and `-m` options of `install`, from [install(1)](https://man7.org/linux/man-pages/man1/install.1.html). The manual pages are only linked and summarized in our own words. Sofía’s case comes from class 7 and is our own; the outputs are from our own tests.
