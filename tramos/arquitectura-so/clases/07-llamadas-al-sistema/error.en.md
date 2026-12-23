---
original: b31a943986ec
---
# The explanation of `leer`’s trace

Fictional case. For the server log, someone saved two traces of `leer`, the program from the second reading, without the loader’s lines. So you don’t have to go back, one with `stock.txt`, of 24 bytes, and 10 bytes per read:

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

And another with a misspelled name:

```text
$ strace -e trace=openat,read,write ./leer stok.txt 10
openat(AT_FDCWD, "stok.txt", O_RDONLY)  = -1 ENOENT (No such file or directory)
write(2, "open: No such file or directory\n", 32open: No such file or directory
) = 32
+++ exited with 1 +++
```

They asked for an explanation and got this one, orderly and confident. **It has three wrong statements.**

1. `openat` returns 3 because the process already had 0, 1 and 2 open, and the kernel gives the lowest-numbered free file descriptor.
2. The third `read` returns 4 because only 4 bytes were left: it isn’t an error, and after that read the offset is at 24.
3. The fourth `read` returns 0 because the kernel couldn’t read any more: if it had reached the end of the file, it would have returned -1 with `ENOENT`.
4. Each `write(1, ...)` writes to standard output, which the process already had open when it started, the bytes the previous `read` brought.
5. Each line of the trace that has an `=` is a system call: the CPU switches to kernel mode, the kernel handles the request and the CPU goes back to user mode with the result.
6. Whoever wrote `leer` didn’t put in any trap instruction: `open`, `read`, `write` and `close` are C library functions, and they are the ones that run it.
7. With `stok.txt`, the kernel reports the error `ENOENT`, `open` returns -1, and the text `open: No such file or directory` is written by `leer` with `perror`, from the error stored in `errno`.
8. With `stok.txt`, `leer` goes on with file descriptor -1, and the next `read` fails because of an invalid file descriptor; that’s why the program ends with an error.
9. With 5 bytes per read, `stock.txt` would need 5 calls to `read`: 24 divided by 5, rounded up, gives 5, and the last one brings the 4 bytes that are left.

Before looking anything up, write down your verdict for each statement. Then look in the traces, in `leer`’s code and in the man pages for what decides it. For each wrong statement, write which line or which document refutes it and the statement you would sign; if you have your virtual machine at hand, also say the minimal test that shows it. For each correct statement, point out what backs it. Save your verdict before opening the solution.
