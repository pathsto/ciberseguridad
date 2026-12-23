---
original: 33aa0cae10f8
---
# File descriptors, bytes and errors

In `cat`’s trace, each call returned a number, and `cat` went on according to that number. This block gives you the rules for reading those numbers and a case to complete.

## The number `openat` returns

The 3 that `openat` returned is a **file descriptor**: an integer, specific to each process, that is the position of an entry in its table of open files. It’s what you saw in `/proc/<PID>/fd` in class 6, and it’s similar to a Windows handle: the process doesn’t handle the file, it handles a number the kernel gave it.

Every process starts with three file descriptors open: 0, **standard input**; 1, **standard output**; and 2, **standard error**. When a process opens a file, the kernel gives it **the lowest-numbered free file descriptor**. That’s why the first file a program opens almost always gets 3.

## What `read` returns

`read(fd, buf, b)` asks for up to `b` bytes from file descriptor `fd` and leaves them in the process’s memory, in `buf`. It returns:

- how many bytes it read, which can be **fewer** than `b` without it being an error: for example, if fewer were left before the end of the file, or if it reads from a terminal or a pipe that doesn’t have more yet;
- **0**, if it was already at the end of the file;
- **-1**, if there was an error.

For each open file, the kernel remembers where the reading is: the **offset**. It starts at 0 when the file is opened and each `read` moves it forward as many bytes as it read. That’s why a program can call `read` again and again with the same arguments and get the next piece each time.

## When something goes wrong

If a call fails, the kernel returns an error number, and the library function stores it in the `errno` variable and returns -1 to the program. `strace` shows the -1 with the error’s name and its description:

```text
openat(AT_FDCWD, "stok.txt", O_RDONLY)  = -1 ENOENT (No such file or directory)
```

Two errors you’ll see often:

| Name | Number | What it says |
| --- | --- | --- |
| `ENOENT` | 2 | That file or directory doesn’t exist |
| `EACCES` | 13 | There’s no permission for the access that was requested |

## When `read` has to wait

Reading from a terminal or a pipe can take a while: the data hasn’t arrived yet. Meanwhile, the process is **blocked**, as in class 4: it doesn’t use the CPU and another process can use it. With the `-T` option, `strace` shows between `< >` how many seconds the process spent inside each call. In this test of our own, `leer`, the program in the case below, was reading from a pipe through which `hola` arrived only after two seconds:

```text
read(3, "hola\n", 64)                   = 5 <2.002351>
read(3, "", 64)                         = 0 <0.000798>
```

## A worked case, with a program of our own

`leer` is a program made for this class, under thirty lines of C. It takes a file and how many bytes to ask for in each `read`, and copies the file to standard output:

```c
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    char buf[4096];
    if (argc != 3) {
        fprintf(stderr, "usage: %s file bytes\n", argv[0]);
        return 1;
    }
    int b = atoi(argv[2]);
    if (b < 1 || b > 4096) {
        fprintf(stderr, "bytes: from 1 to 4096\n");
        return 1;
    }
    int fd = open(argv[1], O_RDONLY);
    if (fd < 0) {
        perror("open");
        return 1;
    }
    ssize_t n;
    while ((n = read(fd, buf, b)) > 0)
        write(1, buf, n);
    close(fd);
    return 0;
}
```

With `stock.txt`, of 24 bytes, and 10 bytes per read, our test gave this trace (without the loader’s lines, which are the same as in `cat`):

```text
$ strace -e trace=openat,read,write,close ./leer stock.txt 10
openat(AT_FDCWD, "stock.txt", O_RDONLY) = 3
read(3, "tornillos ", 10)               = 10
write(1, "tornillos ", 10tornillos )              = 10
read(3, "40\ntuercas", 10)              = 10
write(1, "40\ntuercas", 1040
tuercas)             = 10
read(3, " 25\n", 10)                    = 4
write(1, " 25\n", 4 25
)                    = 4
read(3, "", 10)                         = 0
close(3)                                = 0
```

Read it like this:

1. The program’s `open(argv[1], O_RDONLY)` is the `openat` line: the file descriptor is 3, the lowest free one.
2. Each turn of the `while` is a `read` followed by a `write` with what was read. The offset goes 0, 10, 20 and 24.
3. The third `read` returns 4: there were 4 bytes left. It isn’t an error.
4. The fourth returns 0: the `while` ends and the program closes the file.

If each `read` returns everything it asks for except near the end, as with a regular file on the disk, a file of $n$ bytes read $b$ bytes at a time needs

$$
\text{reads} = \left\lceil \frac{n}{b} \right\rceil + 1
$$

calls to `read`: the ones that bring data, rounding up, plus the one that returns 0. For `stock.txt`: $\lceil 24/10 \rceil + 1 = 3 + 1 = 4$.

Now complete it yourself, on paper, without reading on. `precios.txt` has 45 bytes and you read it with `./leer precios.txt 16`. How many times does `read` appear in the trace? What does each one return and what is the offset after each one? Which file descriptor does `precios.txt` get? It’s in the check.

> **Sources.** The file descriptor as a position in the process’s table and the lowest free file descriptor, from [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), “Description” section; what `read` returns, the 0 at the end and the shorter reads, from [read(2)](https://man7.org/linux/man-pages/man2/read.2.html), “Description” and “Return value” sections; the error number that the function turns into -1 and `errno`, from [intro(2)](https://man7.org/linux/man-pages/man2/intro.2.html), “Return value” section; the numbers and texts of `ENOENT` and `EACCES`, from [errno(3)](https://man7.org/linux/man-pages/man3/errno.3.html); the `-T` option, from [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html). We only link to the man pages and summarize them in our own words. File descriptors 0, 1 and 2 and the offset that moves forward with each read are summarized from §39.4, “Reading And Writing Files,” and §39.5, “Reading And Writing, But Not Sequentially,” and the blocked state, from §4.4, “Process States,” of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/), which we only link to (it has no open license). The `leer` program, the traces (from tests of our own) and the formula are our own.
