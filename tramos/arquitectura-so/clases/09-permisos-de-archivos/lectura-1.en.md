---
original: 2a5cded89d82
---
# Ten characters and a single rule

## Three accounts on the hardware store’s machine

Fictional case. The hardware store from class 8 now has three accounts on its virtual machine: `marta`, the owner; `tomas`, the employee; and `lucia`, the accountant, who logs in once a month. Marta and Tomás share a group, `ferreteria`. `id` shows the number and the groups each account gets. The outputs in this class come from our own tests on Debian 13, with GNU coreutils 9.7:

```text
$ id marta
uid=1000(marta) gid=1000(marta) groups=1000(marta),100(users),1003(ferreteria)
$ id tomas
uid=1001(tomas) gid=1001(tomas) groups=1001(tomas),100(users),1003(ferreteria)
$ id lucia
uid=1002(lucia) gid=1002(lucia) groups=1002(lucia),100(users)
```

The hardware store’s files are now in `/srv/ferreteria`, a folder for what the machine shares:

```text
$ ls -l /srv/ferreteria
total 16
drwxrwx--- 2 marta ferreteria 4096 Dec 19 06:04 pedidos
drwxr-xr-x 2 marta ferreteria 4096 Dec 19 06:04 precios
-rw-rw-r-- 1 marta ferreteria   24 Dec 19 06:04 stock.txt
-rw------- 1 marta ferreteria   26 Dec 19 06:04 sueldos.txt
```

Who can read `sueldos.txt` (the payroll)? And who can add a line to `stock.txt`? The answer is in the ten characters at the start and in two columns: the third, `marta`, is the file’s **owner** account; the fourth, `ferreteria`, is its **group**. Both are stored in the inode, together with the permissions.

## The ten characters

The first character is the type: `-` for a regular file, `d` for a directory, `l` for a symbolic link. The nine that follow are three groups of three, always in this order:

| Characters | For whom | In `stock.txt` |
| --- | --- | --- |
| 2 to 4 | The owner account | `rw-` |
| 5 to 7 | The accounts in the file’s group | `rw-` |
| 8 to 10 | Everyone else (*others*) | `r--` |

In a regular file, `r` allows reading the content, `w` modifying it and `x` executing it as a program. A dash says that permission is missing.

Each group of three can also be written as a number from 0 to 7: read is worth 4, write 2 and execute 1, and you add up the ones that are there. For `stock.txt`:

$$
\texttt{rw-} \to 4 + 2 + 0 = 6 \qquad \texttt{rw-} \to 6 \qquad \texttt{r--} \to 4 + 0 + 0 = 4
$$

The permissions of `stock.txt` are 664, and those of `sueldos.txt`, `rw-------`, are 600. This is the **octal notation** that `chmod` uses: `chmod 600 sueldos.txt` sets them that way. `chmod` also accepts letters: `u` is the owner, `g` the group, `o` the others, and `+`, `-` or `=` add, remove or set permissions. `chmod g+w,o-r informe.txt` adds write for the group and removes read for the others, without touching anything else.

## The kernel’s rule

When a process asks to open a file, the kernel looks at the account the process runs as, the one it inherited from the shell that launched it, and picks **just one** of the three classes:

```mermaid
flowchart TD
  accTitle: Which class of permissions the kernel uses
  accDescr: First it asks whether the process’s account is the file’s owner; if so, it uses the owner’s permissions. If not, it asks whether one of the process’s groups is the file’s group; if so, it uses the group’s permissions. If not, it uses the others’ permissions. In all three cases, it then checks whether the requested letter is there.
  A{"Is the process’s account the owner?"} -->|yes| D["Uses the owner’s permissions"]
  A -->|no| B{"Is one of its groups the file’s group?"}
  B -->|yes| G["Uses the group’s permissions"]
  B -->|no| O["Uses the others’ permissions"]
  D --> L{"Is the letter the operation asks for there?"}
  G --> L
  O --> L
```

## A worked case

Follow the rule with the three accounts and the two files:

1. **Marta** owns both: she gets the owner’s permissions. She can read and write `stock.txt` (`rw-`) and `sueldos.txt` (`rw-`).
2. **Tomás** isn’t the owner, but `ferreteria` is among his groups: he gets the group’s permissions. On `stock.txt`, `rw-`: he can read and write. On `sueldos.txt`, `---`: nothing.
3. **Lucía** isn’t the owner and isn’t in the group: she gets the others’ permissions. On `stock.txt`, `r--`: she can read, not write. On `sueldos.txt`, `---`.

Our own test confirms it. `sudo -u` runs a command as another account:

```text
$ sudo -u tomas strace -e trace=openat cat /srv/ferreteria/sueldos.txt
openat(AT_FDCWD, "/srv/ferreteria/sueldos.txt", O_RDONLY) = -1 EACCES (Permission denied)
cat: /srv/ferreteria/sueldos.txt: Permission denied
$ sudo -u lucia bash -c "echo x >> /srv/ferreteria/stock.txt"
bash: line 1: /srv/ferreteria/stock.txt: Permission denied
$ sudo -u lucia cat /srv/ferreteria/stock.txt
tornillos 40
tuercas 25
```

(The lines that open libraries were removed from the traces.) The `EACCES` from class 7 shows up here with its cause: the class Tomás got doesn’t have the `r`.

## A single class, even if another one is better

Marta wants to protect herself from her own mistakes and removes her write permission on `stock.txt`. Then she and Tomás try to add a line:

```text
$ sudo -u marta chmod u-w /srv/ferreteria/stock.txt
$ ls -l /srv/ferreteria/stock.txt
-r--rw-r-- 1 marta ferreteria 24 Dec 19 06:22 /srv/ferreteria/stock.txt
$ sudo -u marta bash -c "echo 'arandelas 90' >> /srv/ferreteria/stock.txt"
bash: line 1: /srv/ferreteria/stock.txt: Permission denied
$ sudo -u tomas bash -c "echo 'arandelas 90' >> /srv/ferreteria/stock.txt"
$ cat /srv/ferreteria/stock.txt
tornillos 40
tuercas 25
arandelas 90
```

Marta is also in the `ferreteria` group, which has `rw-`. It doesn’t matter: she’s the owner, so the kernel looks only at the owner’s permissions, `r--`, and stops searching. Tomás, on the other hand, added the line with the group’s permissions. The classes aren’t added up, and the best one isn’t picked: the first one that applies is picked.

What the owner does keep is the right to change the permissions: Marta puts it back as it was with `sudo -u marta chmod u+w /srv/ferreteria/stock.txt`, and it works even though she can’t write the file, because `chmod` only requires being the owner (or root). Changing the owner, however, only root can do: our own test gave `chown: changing ownership of '/srv/ferreteria/stock.txt': Operation not permitted` when Marta tried to give it to Tomás.

> **Source:** the ten characters, the three classes, `chmod 600` as the sum of the read (4) and write (2) bits, and the fact that the owner can change the permissions were summarized from §39.16, “Permission Bits And Access Control Lists,” in chapter 39 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), by Remzi and Andrea Arpaci-Dusseau, which is only linked (no open license). The letters `u`, `g`, `o` and the signs `+`, `-` and `=` of `chmod` were adapted from §9.3.1, “Owners and Permissions,” of [The Debian Administrator’s Handbook](https://debian-handbook.info/browse/stable/sect.rights-management.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/); changes: summary in our own words and our own example. That a single group of three bits is used depending on the process’s account and groups, from [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), section “Permissions”; that a process inherits its account and groups from its parent, from [credentials(7)](https://man7.org/linux/man-pages/man7/credentials.7.html), section “User and group identifiers”; that the inode stores the owner, the group and the permissions, from [inode(7)](https://man7.org/linux/man-pages/man7/inode.7.html), entries “User ID,” “Group ID” and “File type and mode” in the section “Description”; who can change permissions and owner, from [chmod(2)](https://man7.org/linux/man-pages/man2/chmod.2.html), section “Errors,” and from [chown(2)](https://man7.org/linux/man-pages/man2/chown.2.html), section “Description.” The manual pages are only linked and summarized in our own words. The case, the diagram and the outputs (from our own tests) are our own.
