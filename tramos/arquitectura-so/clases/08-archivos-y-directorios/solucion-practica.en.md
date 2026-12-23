---
original: 7be7c4148c24
---
# A reference solution

The numbers on your virtual machine will be different: every inode, and how many links `/` has. What has to match are the relationships: which number repeats in which entry, how many links each name has and why. The outputs below come from our own test on ext4, with GNU coreutils 9.7, the same package as in Debian 13.

## 1. The book

- **§39.1 (pages 1 and 2).** A file’s low-level name is its inode number. A directory also has an inode number, and its content is a list of (user-readable name, low-level name) pairs. The tree starts at the root, `/`, and an absolute path names each directory from the root, separated by `/`. In figure 39.1, the two files called `bar.txt` are `/foo/bar.txt` and `/bar/foo/bar.txt`: the same name in two different directories.
- **§39.10 and §39.14 (pages 15 to 20).** Creating a file means doing two things: building the inode and linking a name to that inode in a directory. `rm` uses `unlink` because what it does is remove that link and subtract 1 from the inode’s reference count; only when the count reaches 0 does the file system free the inode and its blocks. The book doesn’t discuss open files in this section: unlink(2) adds that.
- **§39.11 (page 16).** An empty directory has two entries: `.`, which refers to itself, and `..`, which refers to its parent.
- **§39.15 (pages 20 to 22).** `file2` takes 4 bytes because a symbolic link stores as data the path of the file it points to, and `file` has 4 letters. If `file` is removed, the link points to a path that no longer exists: a dangling reference.
- **§40.6, “Reading A File From Disk” (page 11).** Every traversal starts at the root, and to read an inode you have to know its number, which is found in the parent directory. The root has no parent, so its number has to be known when the file system is mounted: in most Unix file systems it’s 2.

## 2. Names and inodes on your machine

```text
$ ls -ai
4254836 .
4254835 ..
4254838 pedidos
4254837 precios
4254839 stock.txt
$ ls -ai pedidos
4254838 .
4254836 ..
$ ls -ai precios
4254837 .
4254836 ..
4254840 lista.txt
```

- The `.` of `pedidos` (4254838) is the number `pedidos` has in the list of `ferreteria`; the `.` of `precios` (4254837), that of `precios`. Both `..` (4254836) are the `.` of `ferreteria`. Each number that repeats is an inode named by two entries in different directories.
- The `..` of `ferreteria` (4254835) is your home folder: you can check it with `ls -id ~`.

```text
$ stat -c '%i %h %F %n' / . precios pedidos stock.txt
2 21 directory /
4254836 4 directory .
4254837 2 directory precios
4254838 2 directory pedidos
4254839 1 regular file stock.txt
```

- `/` is inode 2, as §40.6 says. Its links depend on how many directories your machine’s root has: with the formula, 21 is $2 + 19$; count them with `find / -maxdepth 1 -mindepth 1 -type d | wc -l`, which doesn’t count symbolic links to directories that may be in `/`. In our own test it gave 19.
- `ferreteria` has $2 + 2 = 4$; `precios` and `pedidos`, $2 + 0 = 2$, because files don’t add anything; `stock.txt`, 1.

**The path by hand**, with `precios/../pedidos/../stock.txt`: it starts at the current directory, 4254836; `precios` leads to 4254837; `..` goes back to 4254836; `pedidos` leads to 4254838; `..` goes back to 4254836; `stock.txt` is 4254839, a regular file. The trace shows a single call, `openat(AT_FDCWD, "precios/../pedidos/../stock.txt", O_RDONLY) = 3`: the kernel does the steps inside it.

**The errors.**

```text
openat(AT_FDCWD, "facturas/enero.txt", O_RDONLY) = -1 ENOENT (No such file or directory)
openat(AT_FDCWD, "stock.txt/enero", O_RDONLY) = -1 ENOTDIR (Not a directory)
openat(AT_FDCWD, "precios", O_RDONLY)   = 3
read(3, 0x72be45292000, 262144)         = -1 EISDIR (Is a directory)
```

`facturas` isn’t in `ferreteria`: `ENOENT` at the first component. `stock.txt` is there, but it’s a file and the path goes on: `ENOTDIR`. With `precios`, `openat` works, because a directory can be opened, but `read` fails with `EISDIR`: a directory isn’t read like a file, because its format belongs to the file system (§39.11). `ls` reads it with another call:

```text
openat(AT_FDCWD, "precios", O_RDONLY|O_NONBLOCK|O_CLOEXEC|O_DIRECTORY) = 3
getdents64(3, 0x5e3589d73d90 /* 3 entries */, 32768) = 80
getdents64(3, 0x5e3589d73d90 /* 0 entries */, 32768) = 0
```

According to getdents(2), the call reads several entries from the directory open on the descriptor: here it brought three (`.`, `..` and `lista.txt`) and the second one returned 0, the end, like `read` in class 7.

## 3. Links and removal

```text
$ ln stock.txt respaldo.txt
$ stat -c '%i %h %s %n' stock.txt respaldo.txt
4254839 2 24 stock.txt
4254839 2 24 respaldo.txt
$ echo 'clavos 70' >> stock.txt
$ cat respaldo.txt
tornillos 40
tuercas 25
clavos 70
$ strace -e trace=unlinkat rm stock.txt
unlinkat(AT_FDCWD, "stock.txt", 0)      = 0
$ stat -c '%i %h %s %n' respaldo.txt
4254839 1 34 respaldo.txt
```

`respaldo.txt` isn’t a copy: it’s another name for the same inode. That’s why it shows the new line, and that’s why it survives the `rm` with 34 bytes (24 plus the 10 of `clavos 70` and its newline): `rm` removed one name and the count went from 2 to 1. If the owner wanted to be able to go back, she needed `cp`, which creates another inode with other bytes. After `mv respaldo.txt stock.txt`, the inode is still 4254839: within a single file system, `mv` uses `renameat2`, which changes the entry and doesn’t touch the inode:

```text
renameat2(AT_FDCWD, "stock.txt", AT_FDCWD, "stock2.txt", RENAME_NOREPLACE) = 0
```

**The dangling link.**

```text
$ stat -c '%i %h %F %s %N' pedidos/atajo
4254841 1 symbolic link 12 'pedidos/atajo' -> '../stock.txt'
$ mv stock.txt stock-dic.txt
$ cat pedidos/atajo
cat: pedidos/atajo: No such file or directory
$ ln pedidos pedidos2
ln: pedidos: hard link not allowed for directory
```

12 bytes, the 12 characters of `../stock.txt`. The path is resolved from `pedidos`, where the link is: `..` leads to `ferreteria`. When `stock.txt` is renamed, that path no longer leads anywhere and opening the link gives `ENOENT`. `ln` rejects the hard link to a directory: the `linkat` call returns `EPERM`.

**A directory’s links.** With `enero`, `febrero` and `marzo`, `pedidos` has $2 + 3 = 5$; `ferreteria` stays at $2 + 2 = 4$, because its subdirectories are still `precios` and `pedidos`. `atajo` is a symbolic link, not a directory: it adds nothing.

**The removed file that is still open.** In our own test, with a 200 MB file:

```text
$ df -m --output=used ~
  Used
394540
$ rm ventas-viejas.log
$ df -m --output=used ~
  Used
394540
lr-x------ 1 ana ana 64 Dec 19 02:28 3 -> /home/ana/prueba/ventas-viejas.log (deleted)
$ stat -L -c '%i %h %s' /proc/3900298/fd/3
10812049 0 209715200
$ kill 3900298
$ df -m --output=used ~
  Used
394340
```

After the `rm`, `df` didn’t change: the inode has no names (0 links) but `tail` has it open on descriptor 3, and unlink(2) says the file keeps existing until the last descriptor is closed. When `tail` ended, the kernel closed its descriptors and `df` dropped by 200 MB. With your 100 MB file, the jump is about 100. What it doesn’t prove: that the space was freed at the exact moment of the `kill` and not a little later, or that there are no other files in the same situation.

## 4. Tomás’s report

With the test program from the instructions, in our own test:

```text
$ ( i=0; while [ $i -lt 6 ]; do i=$((i+1)); echo "venta $i"; sleep 1; done ) >> ventas.log &
$ stat -c '%i %n' ventas.log
10812049 ventas.log
$ mv ventas.log ventas.log.1
$ ls -l /proc/<PID>/fd/1
... 1 -> /home/ana/prueba/ventas.log.1
$ ls
ventas.log.1
$ cat ventas.log.1
venta 1
...
venta 6
$ stat -c '%i %n' ventas.log.1
10812049 ventas.log.1
```

1. **Wrong.** `caja` never tried to create a new `caja.log`: it opened it at startup and writes through its descriptor, which points to the inode, not to the name. According to rename(2), descriptors open on the old name aren’t affected. The test shows it: the program kept writing and everything ended up in `ventas.log.1`, with no permission error. Giving write permission on `/var/log` changes nothing and opens the folder to whoever shouldn’t have it. In the real `caja`, `strace -p <PID>` would show `write` on the same descriptor and no `openat`.
2. **Wrong.** `mv` within the same file system copies nothing: it uses `renameat2`, which changes a directory entry. Today’s sales are in `caja.log.1` because `caja` keeps writing them to that inode, which is now called that.
3. **Right.** It’s the same inode with another name: the test shows 10812049 before and after the `mv`.
4. **Wrong, and worse.** With `cp` and `rm`, `caja.log.1` is another inode with a copy of what was there, and the `rm` takes away the only name of the inode `caja` has open. `caja` keeps writing there, to a nameless file: the new sales don’t show up in any file that can be opened by its path and the space isn’t freed, as in the case from block 3. A new `caja.log` doesn’t appear either, for the same reason as in statement 1.

**What I’d do instead of the script:** after the `mv`, make `caja` close and reopen its log, by restarting it at a time with no sales or with the signal or option it has for that, if its manual documents one. If `caja` can’t reopen the log, use logrotate with `copytruncate`, which copies the file and leaves the original at 0 bytes without renaming it: its man page says it exists precisely for programs that can’t close their log and would keep writing to the old one, and warns that some lines may be lost between the copy and the truncation. Afterwards, check that `caja.log` grows again and `caja.log.1` doesn’t.

**What can’t be checked from the virtual machine:** how the real `caja` opens its log (whether it opens it with `O_APPEND`, whether it reopens it on some signal) and whether it can be restarted without cutting a sale: that comes from its manual or from a trace on the hardware store’s machine.

> **Source:** the book *Operating Systems: Three Easy Pieces* is only linked (no open license); the pages and sections are cited in each point. That the open file keeps existing, from [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), section “Description”; that open descriptors aren’t affected by a rename, from [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html), section “Description”; what `getdents64` does, from [getdents(2)](https://man7.org/linux/man-pages/man2/getdents.2.html); `EISDIR`, from [read(2)](https://man7.org/linux/man-pages/man2/read.2.html), section “Errors”; `copytruncate`, from [logrotate(8)](https://man7.org/linux/man-pages/man8/logrotate.8.html). The man pages are only linked and summarized in our own words. The outputs come from our own tests, with the account name and the folders changed.
