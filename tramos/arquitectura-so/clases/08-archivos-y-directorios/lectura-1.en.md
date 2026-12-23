---
original: 12ce9e745661
---
# Names and numbers

## A folder at the hardware store

Fictional case. In the virtual machine, the owner of the hardware store keeps everything in one folder, `ferreteria`: the file `stock.txt` from class 7, 24 bytes long, and two folders, `precios` and `pedidos`. With `ls -i`, each name shows up with a number in front; with `-a`, the names that start with a dot show up too. This is the output of our own test, with GNU coreutils 9.7, the same package that ships with Debian 13:

```text
$ cd ferreteria
$ ls -ai
10812063 .
10812058 ..
10812066 pedidos
10812065 precios
10812064 stock.txt
```

What are those numbers, and what are `.` and `..`, if nobody created them?

## The file and its number

For the file system, a **file** is a row of bytes that can be read and written. Besides the bytes, each file has an internal name, a number: the **inode number**. The **inode** is the structure where the file system keeps everything it knows about the file: its size, who owns it, when it was modified, where its bytes are on the disk and how many names it has. `stat` shows what the inode stores.

What the inode doesn’t store is the name. The name is somewhere else.

## The directory: a list of pairs

A **directory**, what the graphical interface calls a folder, also has its inode number, but its content is special: it’s a list of **(name, inode number)** pairs. In the output above, the directory `ferreteria` has the entry `(stock.txt, 10812064)`. The name `stock.txt` lives there, in the directory, and points to inode 10812064, where everything else is.

Every directory also has two entries that are created along with it:

- `.` points to the directory itself: in `ferreteria`, `.` is 10812063;
- `..` points to the directory above, the one that contains it: 10812058.

Look at `pedidos`, just created:

```text
$ ls -ai pedidos
10812066 .
10812063 ..
```

Its `.` is 10812066, the same number `pedidos` has in the list of `ferreteria`; its `..` is 10812063, that of `ferreteria`. There are no two copies of anything: they are two entries that point to inodes that already existed.

Since a directory can contain other directories, everything forms a **tree**, which starts at the **root directory**, written `/`. A program doesn’t write a directory the way it writes a file: the file system changes it when something inside is created, removed or renamed.

```mermaid
flowchart LR
  accTitle: The entries of the ferreteria directory
  accDescr: The directory ferreteria, inode 10812063, has five entries. The dot points to its own inode, 10812063. The two dots point to the directory above, 10812058. pedidos points to inode 10812066, precios to 10812065 and stock.txt to 10812064, which is a regular 24-byte file. Inside pedidos, the two dots point back to 10812063.
  F["ferreteria (10812063), which its own dot points to"] -->|".."| A["directory above (10812058)"]
  F -->|pedidos| P["pedidos (10812066)"]
  F -->|precios| R["precios (10812065)"]
  F -->|stock.txt| S["inode 10812064: 24-byte file"]
  P -->|".."| F
```

## A worked example: how a path is resolved

A **path** is a list of names separated by `/`. If it starts with `/`, it’s **absolute**: the lookup starts at the root. If not, it’s **relative**: it starts at the process’s **current working directory**, which each process inherits from its parent and changes with `cd`. That’s what the `AT_FDCWD` in the traces from class 7 meant: “look up from the current directory.”

To open a file, the kernel walks the path one component at a time. At each step it looks up the name in the directory where it stands and, if it’s a directory, goes on from there. Follow it with a convoluted path, from `ferreteria`:

```text
$ strace -e trace=openat cat pedidos/../stock.txt
openat(AT_FDCWD, "pedidos/../stock.txt", O_RDONLY) = 3
tornillos 40
tuercas 25
```

1. **Start.** The path doesn’t start with `/`: the kernel starts from the current directory, `ferreteria`, inode 10812063.
2. **`pedidos`.** It looks up `pedidos` in the list of 10812063: it finds 10812066, which is a directory. It moves on to look there.
3. **`..`.** It looks up `..` in the list of 10812066: it finds 10812063. It’s back in `ferreteria`.
4. **`stock.txt`.** It’s the last component. It looks it up in the list of 10812063: it’s inode 10812064, a regular file. The kernel checks that it can be opened for reading and gives `cat` descriptor 3, the lowest free one.

`cat` made a single system call: the kernel does the four steps inside `openat`. With an absolute path the same happens, but the first directory is the root. How does the kernel know where the root is, if it has no directory above that names it? Its number is fixed and known: in most Unix file systems, it’s 2. In our own test, `stat -c '%i %n' /` shows `2 /`.

## When the path fails

If at some step the name isn’t in the list, the kernel returns `ENOENT`, as in class 7. If the name is there but isn’t a directory, and there are still components left, it returns another error, `ENOTDIR` (“Not a directory”):

```text
$ strace -e trace=openat cat facturas/enero.txt
openat(AT_FDCWD, "facturas/enero.txt", O_RDONLY) = -1 ENOENT (No such file or directory)
$ strace -e trace=openat cat stock.txt/x
openat(AT_FDCWD, "stock.txt/x", O_RDONLY) = -1 ENOTDIR (Not a directory)
```

In `ferreteria` there’s no entry called `facturas`. On the other hand, `stock.txt` exists, but it’s a file: it has no list in which to look up `x`. The error tells you where the walk stopped.

> **Source:** the file as a row of bytes with an inode number, the directory as a list of (name, inode number) pairs, the tree, the root and the absolute path were summarized from §39.1, “Files And Directories,” in chapter 39 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), by Remzi and Andrea Arpaci-Dusseau; the `.` and `..` entries and the fact that a directory isn’t written directly, from §39.11, “Making Directories”; the inode as the structure holding the metadata, from §39.9, “Getting Information About Files”; that the lookup starts at the root and that its inode number is usually 2, from §40.6, “Access Paths: Reading and Writing,” subsection “Reading A File From Disk,” in [chapter 40](https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf). The book is only linked (no open license). The component-by-component walk, absolute and relative paths, the inherited current directory and the `ENOENT` and `ENOTDIR` errors were summarized from [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), sections “Step 1,” “Step 2,” “Step 3” and “. and ..”; the page is only linked and summarized in our own words. The case, the outputs (from our own test) and the diagram are our own.
