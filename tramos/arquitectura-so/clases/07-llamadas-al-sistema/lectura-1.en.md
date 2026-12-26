---
original: 0bbdbb75f765
---
# What the program can’t do on its own

## A file on the screen

Fictional case. In the Debian virtual machine, the hardware store’s owner has a 24-byte file with the stock:

```text
$ cat stock.txt
tornillos 40
tuercas 25
```

`cat` is a process like the ones in class 4: its instructions run on the CPU, one after another. But the file is on the disk, and to read a disk you have to give orders to a device. Do `cat`’s instructions do that?

## Two CPU modes

If any program could give orders to the disk, it could read it whole, other people’s files too, and no permission would be of any use. That’s why the CPU has at least two modes of operation:

- In **user mode** the programs run. What they can do is limited: if an instruction tries, for example, to send an I/O command to a device, the CPU raises an exception and the operating system will probably end the process.
- In **kernel mode** the operating system runs: the **kernel**. There anything goes: giving orders to devices and running the restricted instructions.

Windows works the same way. Its documentation says that applications run in user mode and the core components of the system, in kernel mode; that each application gets its own virtual address space and its own handle table, the numbers it uses to name what it has open; and that a process in user mode can’t use the virtual addresses reserved for the operating system.

## The system call

So how does `cat` read the file? It asks the kernel to do it. That request is a **system call**: the way a program uses what the kernel offers, such as opening and reading files, creating processes or asking for memory.

A system call is made with a special instruction, the **trap instruction**. On your virtual machine’s CPU, an x86-64, it’s called `syscall`. That instruction does two things at once: it jumps into the kernel and raises the CPU to kernel mode. The kernel does the work, if it’s allowed, and comes back with another instruction, the **return-from-trap**, which drops back to user mode and continues the program right after the trap.

Which address does it jump to? The program doesn’t choose it. When the machine boots, still in kernel mode, the operating system tells the CPU what code to run on each event: a key, a disk that finished, a system call. That list is the **trap table**, and the instruction that sets it up can only be run in kernel mode. The program only chooses **what** it asks for: it puts a call number in a register, its arguments in others and runs the trap. The kernel looks at the number, checks that it’s valid and runs the code that goes with it. If a program could jump anywhere in the kernel, it could land right after a permission check.

The kernel also distrusts the arguments. If a program asks it to write what’s at an address that belongs to the kernel, it has to refuse: otherwise any process could read the kernel’s memory, and with it that of the other processes.

## The library in between

A program almost never writes the trap instruction. It calls a C library function, which **wraps** the system call: it copies the arguments into the right registers, runs the trap and, on the way back, arranges the result. Often the function has the same name as the system call, but not always: the `open` function in Linux’s C library uses the `openat` system call. And a function like `printf` does a lot of work of its own, such as building the text with its formats, before ending in a `write` call.

```mermaid
sequenceDiagram
  accTitle: A system call, there and back
  accDescr: The cat program calls the C library’s read function. The library puts the call number and its arguments in registers and runs the syscall instruction. The CPU switches to kernel mode and jumps to the address in the trap table. The kernel checks the request, reads the file and returns the number of bytes. The CPU goes back to user mode and the library hands the result to cat.
  participant P as cat (user mode)
  participant B as C library
  participant N as Kernel (kernel mode)
  P->>B: read(3, buf, 262144)
  B->>N: read's number in a register, syscall
  Note over N: Checks the request and reads the file
  N-->>B: 24, with return-from-trap
  B-->>P: returns 24
```

## A worked case: `cat`’s trace

The `strace` tool shows a program’s system calls while it runs: each line has the call’s name, its arguments in parentheses and, after the `=`, what it returned. With `-e trace=` you choose which calls to show. This is the output of a test of our own, with the same `cat` that comes with Debian 13 (GNU coreutils 9.7):

```text
$ strace -e trace=openat,read,write,close cat stock.txt
openat(AT_FDCWD, "/etc/ld.so.cache", O_RDONLY|O_CLOEXEC) = 3
close(3)                                = 0
openat(AT_FDCWD, "/usr/lib/x86_64-linux-gnu/libc.so.6", O_RDONLY|O_CLOEXEC) = 3
read(3, "\177ELF\2\1\1\3\0\0\0\0\0\0\0\0\3\0>\0\1\0\0\0 \250\2\0\0\0\0\0"..., 832) = 832
close(3)                                = 0
openat(AT_FDCWD, "/usr/lib/locale/locale-archive", O_RDONLY|O_CLOEXEC) = 3
close(3)                                = 0
openat(AT_FDCWD, "stock.txt", O_RDONLY) = 3
read(3, "tornillos 40\ntuercas 25\n", 262144) = 24
write(1, "tornillos 40\ntuercas 25\n", 24tornillos 40
tuercas 25
) = 24
read(3, "", 262144)                     = 0
close(3)                                = 0
close(1)                                = 0
close(2)                                = 0
+++ exited with 0 +++
```

1. **The first seven lines aren’t `cat`’s.** Before `main` starts, Linux’s program loader (`ld.so`) looks in `/etc/ld.so.cache` for where the C library is, opens it (`libc.so.6`) and reads its header; then `cat` opens the language data (`locale-archive`). They’re system calls like any other.
2. **`openat(AT_FDCWD, "stock.txt", O_RDONLY) = 3`.** `cat` asks the kernel to open `stock.txt` for reading only. `AT_FDCWD` says the path is looked up from the current directory. The kernel returns a number, 3: from now on `cat` will refer to the file by that number.
3. **`read(3, "tornillos 40\ntuercas 25\n", 262144) = 24`.** “From file 3, read up to 262144 bytes.” The kernel returns 24, the bytes it read, and `strace` shows in quotes what ended up in `cat`’s memory, with `\n` at each end of line. How many bytes `cat` asks for depends on the system: on your virtual machine it may be another number.
4. **`write(1, ..., 24) = 24`.** `cat` asks the kernel to write those 24 bytes to 1, which is standard output: the screen. The text of `stock.txt` appears mixed with the trace because `strace` writes its lines to the same terminal.
5. **`read(3, "", 262144) = 0`.** `cat` reads again, and the kernel returns 0: there was nothing left. That’s how a program knows it reached the end of the file.
6. **`close(3) = 0`.** `cat` tells the kernel it’s done with the file. The 0 says it went well.

In those five calls, `cat` didn’t touch the disk: it asked the kernel, waited for its answer and went on according to the number it got.

> **Sources.** The two modes, the trap and return-from-trap instructions, the trap table, the call number and the checking of arguments are summarized from §6.2, “Problem #1: Restricted Operations,” in chapter 6 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf), by Remzi and Andrea Arpaci-Dusseau, which we only link to (it has no open license). The Windows part is adapted from [User mode and kernel mode](https://learn.microsoft.com/en-us/windows-hardware/drivers/gettingstarted/user-mode-and-kernel-mode), by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: trimming. That the system call is the interface between a program and the kernel, and what the wrapper function does, comes from [syscalls(2)](https://man7.org/linux/man-pages/man2/syscalls.2.html), “Description” section; that on x86-64 the instruction is `syscall`, from [syscall(2)](https://man7.org/linux/man-pages/man2/syscall.2.html), “Architecture calling conventions” section; that the `open` function uses the `openat` call, from [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), “C library/kernel differences” subsection; that the program loader looks for libraries in `/etc/ld.so.cache` and loads them before running the program, from [ld.so(8)](https://man7.org/linux/man-pages/man8/ld.so.8.html), “Description” section; how to read a line of the trace, from [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html), “Description” section. We only link to the man pages and summarize them in our own words. The case, the trace (from a test of our own) and the diagram are our own.
