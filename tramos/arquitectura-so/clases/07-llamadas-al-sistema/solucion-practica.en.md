---
original: 1fe8628a0533
---
# A reference solution

The numbers on your virtual machine will be different: the PIDs, how many bytes `cat` asks for and what your file has. What has to match is the order of the calls, the file descriptor your file gets, what each `read` returns and why.

## 1. The book

- **§6.2.** If a process in user mode tries an input and output operation, the CPU raises an exception and the operating system will probably end it (page 3). The trap table is built by the kernel **at boot**, still in kernel mode, with an instruction that is also privileged (pages 4 and 6). The program asks for a number and not an address because, if it could jump anywhere in the kernel, it could skip a permission check; the number is a level of indirection that protects (page 6). In the box “Tip: Be wary of user inputs in secure systems,” the kernel has to refuse an argument that points to its own memory: otherwise, a process could read the kernel’s memory and, with it, that of the others.
- **§39.3 and §39.4.** A file descriptor is an integer, specific to each process, used to read or write an open file; the system keeps it in a table of the process (page 4). The first `open` returns 3 because every process already has 0 (standard input), 1 (standard output) and 2 (standard error) open (page 6).
- **§39.5.** The first table opens a 300-byte file and reads it 100 bytes at a time: `open` returns 3 with offset 0; three `read` calls return 100 and leave the offset at 100, 200 and 300; the fourth `read` returns 0 and the offset stays at 300; `close` returns 0. It’s the same count as the formula: $\lceil 300/100 \rceil + 1 = 4$.
- **§39.7.** `write` tells the file system “save this at some point”: for performance, the system keeps it in memory for a while (the book gives 5 or 30 seconds as examples) before sending it to the device. `fsync` forces the pending data of that file to be written to the disk and returns only when it’s done.

## 2. Your file, your program

With `propio.txt` from the instructions, which has 23 bytes because each `í` takes 2, `cat` shows for your file:

```text
openat(AT_FDCWD, "propio.txt", O_RDONLY) = 3
read(3, "una l\303\255nea\notra l\303\255nea\n", 262144) = 23
write(1, "una l\303\255nea\notra l\303\255nea\n", 23una línea
otra línea
) = 23
read(3, "", 262144)                     = 0
close(3)                                = 0
```

- Before these come the loader’s lines (`ld.so.cache`, `libc.so.6`) and the language data’s. If you expected them for your file, no: they belong to any program.
- `strace` shows the `í` as `\303\255`, its two bytes in octal.
- The 262144 is from our test; on your virtual machine it may be another number. What doesn’t change is that the first `read` brings the whole file and the second returns 0.
- With `cat propio.txt > copia.txt`, in our test with GNU coreutils 9.7 there was no `read` or `write`: there were two `copy_file_range(3, NULL, 1, NULL, ...)`, the first returned 23 and the second, 0. According to its man page, `copy_file_range` copies data between two file descriptors inside the kernel, without passing it through the program’s memory. The rule of the 0 at the end still holds.

**The count with `leer`.** With $n = 23$ and $b = 4$, the formula gives $\lceil 23/4 \rceil + 1 = 6 + 1 = 7$, and our test gave:

```text
openat(AT_FDCWD, "propio.txt", O_RDONLY) = 3
read(3, "una ", 4)                      = 4
read(3, "l\303\255n", 4)                = 4
read(3, "ea\no", 4)                     = 4
read(3, "tra ", 4)                      = 4
read(3, "l\303\255n", 4)                = 4
read(3, "ea\n", 4)                      = 3
read(3, "", 4)                          = 0
close(3)                                = 0
```

A `read` can cut a letter in half, as in `l\303\255n`: `read` counts bytes, not letters. With 23 bytes, the only $b$ greater than 1 that divides $n$ is 23: with `./leer propio.txt 23`, the formula gives $1 + 1 = 2$, one `read` of 23 and one of 0. If you chose another file, the check is the same: when $b$ divides $n$, no `read` brings fewer than $b$ before the 0. Each `read` is the `while` condition; each `write`, its body; `openat` is `open(argv[1], O_RDONLY)` and `close` is `close(fd)`.

**Two errors.**

```text
openat(AT_FDCWD, "no-existe.txt", O_RDONLY) = -1 ENOENT (No such file or directory)
open: No such file or directory
```

```text
openat(AT_FDCWD, "cerrado.txt", O_RDONLY) = -1 EACCES (Permission denied)
open: Permission denied
```

`ENOENT` says the file isn’t there; `EACCES`, that it’s there but your account has no permission to read it. `leer`’s text comes from `perror`, which translates the number stored in `errno`. Both are decided by the kernel, when it handles `openat`: `leer` only finds out through the -1.

As root, the second case gives no error: `leer` shows the file. According to capabilities(7), a process with the `CAP_DAC_OVERRIDE` capability, which root has, bypasses the read, write and execute permission checks. What changes is what the kernel decides to allow that account, not the CPU mode: `leer` is still in user mode and still asks with `openat`. If you don’t use `sudo`, this point stays untested.

## 3. Waits and children

In our test, with 3 seconds instead of 20, `ps` showed `S` and the file’s first `read` ended with `= 6 <2.990280>`: it spent almost three seconds inside the call, waiting for the `echo` to write to the pipe. With 20, you’ll see a number close to 20 (minus however long you took to start it). `S` is the sleeping state from class 4: blocked, waiting for an event, not using the CPU. Before it come the loader’s `read` calls, with very small times.

The child’s trace, from a test of our own:

```text
execve("/usr/bin/bash", ["bash", "-c", "./leer propio.txt 100 > /dev/nul"...], 0x7ffebcce7b38 /* 71 vars */) = 0
clone(child_stack=NULL, flags=CLONE_CHILD_CLEARTID|CLONE_CHILD_SETTID|SIGCHLDstrace: Process 3714761 attached
, child_tidptr=0x7b9c1f823a10) = 3714761
[pid 3714760] wait4(-1 <unfinished ...>
[pid 3714761] execve("./leer", ["./leer", "propio.txt", "100"], 0x64243841cd00 /* 71 vars */) = 0
[pid 3714761] +++ exited with 0 +++
<... wait4 resumed>, [{WIFEXITED(s) && WEXITSTATUS(s) == 0}], 0, NULL) = 3714761
fin
+++ exited with 0 +++
```

(We cut two lines before `fin`: the `SIGCHLD` signal that notifies the parent and a `wait4` that returns `ECHILD`, because there are no children left.)

- The first line is `strace` itself launching `bash` with `execve`.
- `clone(... SIGCHLD ...) = 3714761` is the `fork` from class 6: it creates the child and returns its PID to the parent. `clone` shows up because, according to fork(2), the C library’s `fork` function doesn’t use the `fork` system call but `clone`, with options that give the same effect. In another version `clone3` might show up.
- `[pid 3714761] execve("./leer", ...) = 0` is the `exec`: the child changes program and keeps its PID, 3714761, which is `leer`’s.
- `wait4` is the parent, 3714760, waiting: it stays `<unfinished ...>` while the child runs and comes back (`resumed`) with the PID of the child that ended. Then `bash` writes `fin`.

## 4. Rocío’s report

- **“The second read returned 0: it failed.” I wouldn’t sign it.** According to read(2), 0 indicates the end of the file; an error would be -1, with its name in the trace. It’s the same as what you saw with your `read` calls in part 2. What I would sign: “The first read brought 1200 bytes and the second returned 0: the whole file was read.” I can’t check from my virtual machine that `ventas.txt` has 1200 bytes: it would take `wc -c` on Rocío’s computer.
- **“No call to ask for the time appears: the date is written in the program.” I wouldn’t sign it.** According to vdso(7), the calls the vDSO handles don’t appear in the trace, and the ones that ask for the time are among them. The minimal test: `strace -e trace=clock_gettime,gettimeofday,time date` shows the date and none of those calls; in our test only `+++ exited with 0 +++` appeared. Besides, Rocío didn’t include those calls in her filter: with `-e trace=openat,read,write,close` they wouldn’t appear even if they were made. What I would sign: “The trace doesn’t say where the date comes from.” To know, you have to look at `respaldo`’s code or change the time on a test machine and see whether the name changes.
- **“`write` returned 1200 and `close` gave 0: the copy was saved on the USB stick.” I wouldn’t sign it.** `write` = 1200 says the kernel accepted the 1200 bytes; according to §39.7 of the book, the system can keep them in memory for a while before sending them to the device, and close(2) warns in “Caveats” that a successful `close` doesn’t guarantee the data is on the disk. There’s no `fsync` in the trace. What I would sign: “The kernel accepted the whole copy. To make sure it’s on the USB stick before removing it, `respaldo` would have to call `fsync` on file descriptor 4, or the writing has to be forced with `sync` before removing it.” From my virtual machine I can’t check whether the data reached Rocío’s USB stick.

All three have the same underlying mistake: reading more into the trace than it says. A trace shows what the program asked for and what the kernel answered; it doesn’t show what it didn’t ask for, what it handled without entering the kernel nor what the kernel does afterwards.

> **Sources.** The book’s pages are those of the PDFs of [§6.2](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf) and of [chapter 39](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf) of *Operating Systems: Three Easy Pieces*, version 1.10, which we only link to (it has no open license) and summarize. What `read` returns, from [read(2)](https://man7.org/linux/man-pages/man2/read.2.html), “Return value” section; the copy inside the kernel, from [copy_file_range(2)](https://man7.org/linux/man-pages/man2/copy_file_range.2.html), “Description” section; `CAP_DAC_OVERRIDE`, from [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html), “Capabilities list” section; that `fork` uses `clone`, from [fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html), “C library/kernel differences” subsection; the vDSO, from [vdso(7)](https://man7.org/linux/man-pages/man7/vdso.7.html); that `close` doesn’t guarantee writing to the disk, from [close(2)](https://man7.org/linux/man-pages/man2/close.2.html), “Caveats” section; what `sync` does, from [sync(2)](https://man7.org/linux/man-pages/man2/sync.2.html), “Description” section. We only link to the man pages and summarize them in our own words. The traces are from tests of our own, on Linux with GNU coreutils 9.7, the version in Debian 13; Rocío’s case is our own.
