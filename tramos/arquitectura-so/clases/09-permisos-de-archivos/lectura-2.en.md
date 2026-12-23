---
original: 8dacb72a7a84
---
# A folder’s permissions

A directory has the same ten characters, but what gets read, written or “executed” is something else. This block builds it from what you already know from class 8, shows the case that surprises people most and leaves you one to complete.

## What each letter protects

In class 8 you saw that a directory is a list of (name, inode number) pairs. The three letters are about that list:

| Letter | In a directory it allows | Command that needs it |
| --- | --- | --- |
| `r` | Reading the list: knowing which names are there | `ls` |
| `w` | Changing the list: creating, removing or renaming entries (together with `x`) | `touch`, `rm`, `mv` |
| `x` | Looking up a name in the list and going on to what it names: it’s also called the **search** permission | `cd` and any path that goes through there |

When resolving a path, the kernel looks up each component in the directory it’s standing in. To search there, it needs that directory’s `x`, with whatever class the account gets. If it’s missing, the walk stops with `EACCES`, even if the file at the end has every permission. It’s the third reason a path can stop, after `ENOENT` and `ENOTDIR`.

## A worked case: going through without looking

`/srv/ferreteria` is `drwxr-x--x`: it gives the others only `x`. Lucía can’t read the list:

```text
$ sudo -u lucia ls /srv/ferreteria
ls: cannot open directory '/srv/ferreteria': Permission denied
```

But she can open the price list, because she knows its name. `namei -l` shows each component of the path with its permissions, its owner and its group:

```text
$ namei -l /srv/ferreteria/precios/lista.txt
f: /srv/ferreteria/precios/lista.txt
drwxr-xr-x root  root       /
drwxr-xr-x root  root       srv
drwxr-x--x marta ferreteria ferreteria
drwxr-xr-x marta ferreteria precios
-rw-r--r-- marta ferreteria lista.txt
$ sudo -u lucia cat /srv/ferreteria/precios/lista.txt
martillo 9800
pinza 4500
destornillador 3200
```

1. **`/` and `srv`.** Lucía is one of the others: `r-x`. She has `x`, she goes through.
2. **`ferreteria`.** She’s one of the others: `--x`. She can’t list it, but she has `x`: she looks up `precios` in the list and goes through.
3. **`precios`.** `r-x` for the others: she goes through.
4. **`lista.txt`.** `r--` for the others: she can open it for reading.

With `pedidos`, on the other hand, which is `drwxrwx---`, Lucía has nothing: she can’t list it or go through it. `ls pedidos` gives her “Permission denied,” and so does any path that goes through `pedidos`.

## Removing is changing the folder

In class 8 you saw that `rm` uses `unlinkat`, which removes an entry from a directory. So which permission does removing need? The directory’s, not the file’s. Look at two cases with Tomás, who is in the `ferreteria` group:

```text
$ sudo -u tomas strace -e trace=unlinkat rm -f /srv/ferreteria/stock.txt
unlinkat(AT_FDCWD, "/srv/ferreteria/stock.txt", 0) = -1 EACCES (Permission denied)
rm: cannot remove '/srv/ferreteria/stock.txt': Permission denied
```

Tomás can write to `stock.txt`, which is `-rw-rw-r--`, but he can’t remove it: in `/srv/ferreteria` he gets the group’s permissions, `r-x`, without `w`. Now, in `pedidos`, Marta left a file Tomás can’t even modify:

```text
$ ls -l /srv/ferreteria/pedidos
total 4
-r--r----- 1 marta marta 13 Dec 19 06:05 proveedor.txt
$ sudo -u tomas bash -c "echo extra >> /srv/ferreteria/pedidos/proveedor.txt"
bash: line 1: /srv/ferreteria/pedidos/proveedor.txt: Permission denied
$ sudo -u tomas strace -e trace=unlinkat rm -f /srv/ferreteria/pedidos/proveedor.txt
unlinkat(AT_FDCWD, "/srv/ferreteria/pedidos/proveedor.txt", 0) = 0
```

The file’s group is `marta`, so for Tomás the others’ permissions count: `---`. He can’t read it or write it. But `pedidos` gives him `rwx` through the group, and removing changes `pedidos`, not `proveedor.txt`. (Without `-f`, and if it’s run from a terminal, `rm` asks before removing a file without write permission; that’s a question from `rm`, not a kernel check.)

That’s why the `t` on `/tmp` exists, which is `drwxrwxrwt`: every account can create files there, but that last letter, the **sticky bit**, makes it so that a file in that folder can only be removed or renamed by its owner, the folder’s owner or root.

## Now you complete it

On paper, without reading on. Marta changes `precios` to `drwxr-x---` (750). Lucía tries `cat /srv/ferreteria/precios/lista.txt`; Tomás tries `cat` on the same list and then `rm -f /srv/ferreteria/precios/lista.txt`. Walk each one’s path, component by component, and write down what works and what doesn’t, and because of which letter. It goes to the check.

> **Source:** what `r`, `w` and `x` allow on a directory and the `t` on `/tmp` were adapted from §9.3.1, “Owners and Permissions,” of [The Debian Administrator’s Handbook](https://debian-handbook.info/browse/stable/sect.rights-management.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/); changes: summary in our own words, our own table and examples. That a directory’s `x` lets you enter it with `cd` and, together with `w`, create files inside it, from §39.16 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), which is only linked (no open license). The lookup in each directory of the path and the `EACCES`, from [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), “Step 2” and “Permissions”; that removing requires writing to the directory that contains the file and what the sticky bit does, from [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), section “Errors,” and from [inode(7)](https://man7.org/linux/man-pages/man7/inode.7.html), section “The file type and mode”; the output of `namei -l`, from [namei(1)](https://man7.org/linux/man-pages/man1/namei.1.html), and when `rm` asks, from [rm(1)](https://man7.org/linux/man-pages/man1/rm.1.html), section “Description.” The manual pages are only linked and summarized in our own words. The case and the outputs (from our own tests on Debian 13) are our own.
