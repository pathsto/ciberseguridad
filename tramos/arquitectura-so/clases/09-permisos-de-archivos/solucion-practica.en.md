---
original: ea7fc8211b94
---
# A reference solution

The outputs come from our own test on Debian 13 (13.8), with GNU coreutils 9.7, done from a regular account with `sudo`. Your account numbers, times and sizes may differ; what has to match is what works, what fails and why.

## 1. The book

- **The ten characters** (§39.16, p. 22): the first is the type (`-` regular file, `d` directory, `l` symbolic link); the next nine are three groups, for the owner, for the group and for anyone else. In `-rw-r--r--`, the owner reads and writes, the group and the others only read.
- **`chmod 600`** (pp. 22 and 23): the book says it sets the owner’s read bit (4) and write bit (2), and that combining them with an “or” gives 6; the group and the others stay at 0. Result: `rw-------`.
- **`./hello.csh` after `chmod 600`** (p. 23): “Permission denied,” because without the execute bit a regular file can’t be run.
- **The `x` on a directory** (p. 23): it lets you enter with `cd` and, together with `w`, create files inside. The book recommends trying it on your own.
- **The superuser** (box on p. 23): root can access every file regardless of the permissions; the authors say it’s a risk because whoever manages to pass as root can read all the information on the system.
- **Access control lists** (pp. 23 and 24): they let you say exactly who can and who can’t, account by account, instead of the three classes.
- **The Debian handbook** adds what the book leaves for you to try: being able to cross a directory without being able to read it lets you reach what’s inside if you know the exact name, but not discover which names are there.

## 2. Three accounts on your machine

In our own test, our own account already had number 1000, so the new ones got the next ones:

```text
uid=1001(marta) gid=1001(marta) groups=1001(marta),100(users),1004(ferreteria)
uid=1002(tomas) gid=1002(tomas) groups=1002(tomas),100(users),1004(ferreteria)
uid=1003(lucia) gid=1003(lucia) groups=1003(lucia),100(users)
```

**Your own account can’t list the folder.** It isn’t the owner and isn’t in `ferreteria`: it gets the others’ class, `--x`.

```text
$ ls -l /srv/ferreteria
ls: cannot open directory '/srv/ferreteria': Permission denied
$ ls -ld /srv/ferreteria
drwxr-x--x 4 marta ferreteria 4096 Dec 19 06:17 /srv/ferreteria
```

**The table.** What our own test gave, in the order of the instructions:

| Operation | marta | tomas | lucia |
| --- | --- | --- | --- |
| Read `stock.txt` | yes | yes | yes |
| Add a line to it | yes | yes | `Permission denied` |
| Remove it | (not tested) | `Permission denied` | `Permission denied` |
| Read `sueldos.txt` | yes | `Permission denied` | `Permission denied` |
| List `/srv/ferreteria` | yes | yes | `Permission denied` |
| Read `precios/lista.txt` | yes | yes | yes |
| Create a file in `pedidos` | yes | yes | `Permission denied` |

Each cell comes from a single class. Marta always uses the owner’s. Tomás, the group’s: `rw-` on `stock.txt`, `---` on `sueldos.txt`, `r-x` on `/srv/ferreteria` (he lists, but doesn’t remove) and `rwx` on `pedidos`. Lucía, the others’: `r--` on `stock.txt`, `--x` on `/srv/ferreteria` (she goes through, but doesn’t list) and `---` on `pedidos`.

**Two traces and where they were decided:**

```text
$ sudo -u lucia strace -e trace=openat cat /srv/ferreteria/sueldos.txt
openat(AT_FDCWD, "/srv/ferreteria/sueldos.txt", O_RDONLY) = -1 EACCES (Permission denied)
$ sudo -u tomas strace -e trace=unlinkat rm -f /srv/ferreteria/stock.txt
unlinkat(AT_FDCWD, "/srv/ferreteria/stock.txt", 0) = -1 EACCES (Permission denied)
$ namei -l /srv/ferreteria/sueldos.txt
f: /srv/ferreteria/sueldos.txt
drwxr-xr-x root  root       /
drwxr-xr-x root  root       srv
drwxr-x--x marta ferreteria ferreteria
-rw------- marta ferreteria sueldos.txt
```

In the first, Lucía goes through the three folders with her `x` and stops at the last component: `sueldos.txt` gives her `---`. In the second, the file doesn’t matter: Tomás has `r-x` on `ferreteria`, without the `w` that removing an entry requires.

**What it doesn’t prove:** that a real hardware store’s accounts should be set up this way, or anything about what root can do, which doesn’t appear in the table.

## 3. Changing permissions

1. **A single class.** With `-r--rw-r--`, Marta gets `bash: line 1: /srv/ferreteria/stock.txt: Permission denied` and Tomás adds the line. Marta is the owner: the kernel uses `r--` and doesn’t look at the group, even though she’s also in `ferreteria`. `chmod u+w` works because changing the permissions doesn’t require `w` on the file, it requires being the owner.
2. **Reading without going through and going through without reading.**

   | `precios` | `ls` | `ls -l` | `cat lista.txt` |
   | --- | --- | --- | --- |
   | 754 (`r--` for Lucía) | `lista.txt` | `-????????? ? ? ? ?            ? lista.txt` and “cannot access” | `Permission denied` |
   | 751 (`--x` for Lucía) | `Permission denied` | with the exact name, `ls -l precios/lista.txt` shows the whole line | the content |

   The `r` alone lets you see the names; the `x` alone lets you use a known name.
3. **Removing without being able to write.** `proveedor.txt` is born with the group `marta`, its creator’s primary group, not `ferreteria`: for Tomás the others’ class counts, `---`. Adding a line to it gives `Permission denied`, but `unlinkat(AT_FDCWD, "/srv/ferreteria/pedidos/proveedor.txt", 0) = 0`: removing is decided by the group’s `rwx` on `pedidos`.
4. **The `t`.** `/tmp` is `drwxrwxrwt`. Lucía gets `unlinkat(AT_FDCWD, "/tmp/notas-tomas.txt", 0) = -1 EPERM (Operation not permitted)`, even though the folder gives her `w`. unlink(2) explains it in “Errors”: the folder has the sticky bit and Lucía isn’t the owner of the file or of the folder, and has no privileges. Tomás, the owner, removes it without any problem.
5. **Owner and mask.** `chown: changing ownership of '/srv/ferreteria/stock.txt': Operation not permitted`: only root changes the owner. Tomás’s file was born `-rw-rw-r--` and the folder `drwxrwxr-x`: `umask` gave `0002`. According to umask(2), the permissions requested by whoever creates the file (666 for a regular file, 777 for a folder, according to the Debian handbook) lose the bits the mask has set: $666 - 002 = 664$ and $777 - 002 = 775$ (the subtraction works in this case because the bits being removed were set; the rule is to clear them). If your mask is `0022`, you’ll see 644 and 755.

**What it doesn’t prove:** that these results hold on a file system without Unix permissions, such as a FAT USB stick, or with access control lists added (`ls -l` would show a `+` at the end of the permissions).

## 4. The nephew’s plan

- **1. I wouldn’t sign it.** The folders on the path count: the kernel looks up each component with its folder’s `x`. Lucía already reads the list today, because `ferreteria` gives her `--x` and `precios` `r-x`, and the file already has `r` for the others: nothing needs to change. The minimal test: with `precios` at 750, `sudo -u lucia cat /srv/ferreteria/precios/lista.txt` gave “Permission denied” with the file untouched. What I would sign: “Lucía can already read the list because she has `x` on every folder on the path and `r` on the file; nothing needs to be touched.”
- **2. I wouldn’t sign it.** `chown lucia contable`, as Marta, gave `chown: changing ownership of '/srv/ferreteria/contable': Operation not permitted`: according to chown(2), only a privileged process changes the owner. Owning the folder above doesn’t change that. What I would sign: `sudo mkdir /srv/ferreteria/contable`, `sudo chown lucia: /srv/ferreteria/contable` and `sudo chmod 700 /srv/ferreteria/contable`.
- **3. I would sign it.** With `drwx------ lucia`, Tomás is one of the others (the folder’s group is `marta` or Lucía’s, not `ferreteria`): `ls` and `rm -f contable/balance.txt` gave “Permission denied,” and so did `rm -rf contable`, because he can’t empty it and `rmdir` only removes an empty folder. Having `w` on `pedidos` gives him nothing in another folder. Not even Marta can remove it while it has something inside.
- **4. I wouldn’t sign it, for two reasons.** One: the session Lucía already had open doesn’t find out about the new group. In our own test, after `adduser lucia ferreteria`, `id` in the old session still didn’t have `ferreteria` in the list of groups and `ls /srv/ferreteria/pedidos` still gave “Permission denied”; in a new session, she got in. Two: the group doesn’t give her only `pedidos`. With `ferreteria`, Lucía gets `rw-` on `stock.txt` and can list `/srv/ferreteria`. If she has to see `pedidos` and nothing else, another way is needed: for example, a group of its own for `pedidos`, or an access control list, like those in §39.16.

**What I can’t check from the virtual machine:** who is going to launch each program on a real machine, whether there are other programs that create or rotate those files, and which accounts exist besides the three test ones.

> **Source:** the pages are those of the PDF of [chapter 39](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf) of *Operating Systems: Three Easy Pieces*, version 1.10, which is only linked (no open license) and summarized. What comes from the Debian handbook was summarized from §9.3.1 of [The Debian Administrator’s Handbook](https://debian-handbook.info/browse/stable/sect.rights-management.html), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The sticky bit, from [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), “Errors”; who changes the owner, from [chown(2)](https://man7.org/linux/man-pages/man2/chown.2.html), “Description”; the mask, from [umask(2)](https://man7.org/linux/man-pages/man2/umask.2.html), “Description”; that `rmdir` only removes an empty directory, from [rmdir(2)](https://man7.org/linux/man-pages/man2/rmdir.2.html); the permissions a file (666) and a folder (777) ask to be born with, from §9.3.1 of the Debian handbook, and the `+` of access control lists, from §9.3.2. The man pages are only linked and summarized in our own words. The outputs are from our own tests and the solution is our own.
