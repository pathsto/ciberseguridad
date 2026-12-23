---
original: 0bf18ee8647d
---
# Two names, one file

If the name is in the directory and not in the inode, nothing prevents two entries from pointing to the same inode. This block shows what happens then, what `rm` really does, and a case to complete.

## A hard link

The hardware store’s price list, `precios/lista.txt`, is 45 bytes long. The owner wants to see it from `pedidos` too. `ln`, without options, creates a **hard link**: a new entry, in another directory or in the same one, that points to the inode that already existed. `stat -c '%i %h %s %n'` shows the inode number, the link count, the size and the name. In our own test:

```text
$ strace -e trace=linkat ln precios/lista.txt pedidos/lista.txt
linkat(AT_FDCWD, "precios/lista.txt", AT_FDCWD, "pedidos/lista.txt", 0) = 0
$ stat -c '%i %h %s %n' precios/lista.txt pedidos/lista.txt
10812067 2 45 precios/lista.txt
10812067 2 45 pedidos/lista.txt
```

1. **A single inode.** Both names show 10812067. Not a single byte was copied: `ln` asked the kernel, with the `linkat` call, for a new entry in `pedidos` that points to that inode.
2. **Two links.** The inode counts how many names point to it: the **link count**. It’s now 2, and it’s the same number seen from either name, because it lives in the inode.
3. **There’s no original.** For the file system, both names are worth the same. If a line is added through one of them, it shows through the other:

```text
$ echo 'serrucho 7100' >> pedidos/lista.txt
$ cat precios/lista.txt
martillo 9800
pinza 4500
destornillador 3200
serrucho 7100
```

## What `rm` does

And if a name is removed? `rm` doesn’t use a “delete file” call: it uses `unlinkat`, which **removes an entry** from a directory and subtracts 1 from the inode’s link count.

```text
$ strace -e trace=unlinkat rm precios/lista.txt
unlinkat(AT_FDCWD, "precios/lista.txt", 0) = 0
$ stat -c '%i %h %s %n' pedidos/lista.txt
10812067 1 59 pedidos/lista.txt
```

The file is still there, with its 59 bytes (the 45 from before plus the 14 of `serrucho 7100` and its newline), and now with a single link. The kernel frees the inode and its bytes only when **two** conditions hold: the link count reaches 0 **and** no process has the file open. As long as a process has it open, the file keeps existing even though it no longer has a name, and the space stays in use until the last descriptor using it is closed.

## A directory’s links

A directory also has a link count, and the count follows from what you saw in the previous block. It’s named by its entry in the directory above and by its own `.`, and each subdirectory adds one, with its `..`. On ext4, with $s$ subdirectories:

$$
\text{links} = 2 + s
$$

In our own test, after creating `pedidos/enero`:

```text
$ stat -c '%i %h %n' . precios pedidos pedidos/enero
10812063 4 .
10812065 2 precios
10812066 3 pedidos
10812069 2 pedidos/enero
```

`ferreteria` has 4, because it has two subdirectories, `precios` and `pedidos`: $2 + 2$. `pedidos` has 3, because of `enero`. Files don’t add anything: a file has no `..`. That’s why `ln` won’t create a hard link to a directory (it rejects it with `EPERM`): a cycle could be built in the tree.

## A symbolic link

There’s another kind of link, the **symbolic link**, created with `ln -s`. It isn’t another entry for the same inode: it’s a new file, of another type, whose content is **a path**. When it’s opened, the kernel reads that path and resolves it. If the path is relative, it’s resolved from the directory where the link is:

```text
$ ln -s ../pedidos/lista.txt precios/atajo
$ stat -c '%i %h %F %s %N' precios/atajo
10812068 1 symbolic link 20 'precios/atajo' -> '../pedidos/lista.txt'
```

Another inode, 10812068, of type *symbolic link*, with 20 bytes: the 20 characters of `../pedidos/lista.txt`. The link count of `lista.txt` didn’t change, because the symbolic link points to a name, not to an inode. If that name disappears or moves, the link is left **dangling**: it still exists, but opening it gives `ENOENT`. In exchange, a symbolic link can point to a directory and to another file system, something a hard link can’t do, because inode numbers are only unique within a single file system.

## Now you complete it

On paper, without reading on. Start from the numbers in the last output: `ferreteria` with 4 links, `pedidos` with 3 and `precios` with 2. The owner creates `pedidos/febrero` and `pedidos/marzo`, and then removes the whole `precios` folder, with the `atajo` link inside. How many links do `ferreteria` and `pedidos` have now? Does anything change for `pedidos/lista.txt`? It goes to the check.

> **Source:** the hard link, `ln`, the `link` call, `rm` using `unlink`, the link count going down with each `unlink`, and the symbolic link with its content, its type, its size and the dangling reference were summarized from §39.10, “Removing Files,” §39.14, “Hard Links,” and §39.15, “Symbolic Links,” in chapter 39 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), which is only linked (no open license). That the file keeps existing while some process has it open, from [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), section “Description”; that a hard link can’t point to a directory or to another file system, from [symlink(7)](https://man7.org/linux/man-pages/man7/symlink.7.html), section “Description,” and the `EPERM`, from [link(2)](https://man7.org/linux/man-pages/man2/link.2.html), section “Errors”; what the link count counts, from [inode(7)](https://man7.org/linux/man-pages/man7/inode.7.html); that a relative path inside a link is resolved from the directory where the link is, from [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), “Step 2.” The man pages are only linked and summarized in our own words. The case, the outputs (from our own test on ext4) and the formula are our own.
