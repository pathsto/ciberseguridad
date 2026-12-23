---
original: 5c13f6b7f2dc
---
# A trace to find the failure

In the practice you’ll use `strace` to understand what a program does. This block gives you four options you’ll need, what `strace` can’t see and a case for you to decide.

## Four `strace` options

| Option | What it does |
| --- | --- |
| `-e trace=openat,read,write,close` | Shows only those calls. Without the option, it shows them all |
| `-o traza.txt` | Saves the trace to a file instead of mixing it with the program’s output |
| `-f` | Also follows child processes; each line from a child starts with `[pid N]` |
| `-T` | Shows between `< >` how long the process spent inside each call |

## What `strace` doesn’t see

`strace` watches a single boundary: that of system calls. What happens inside the program, such as its functions, its variables or its decisions, doesn’t appear in the trace. Nor do some calls that Linux lets a program make without entering the kernel, through a piece of code the kernel places in every process, the **vDSO**: for example, the ones that ask for the time. A trace says what the program asked the kernel for and what the kernel answered; to know what the program did with that answer you have to look at what it did afterwards.

## A case to decide

Fictional case. Sofía runs a medical office that uses `agenda`, a program for booking appointments. She wrote her configuration in her home directory: the office opens at 9 and each appointment lasts 20 minutes. But `agenda` keeps starting at 8, with 30-minute appointments. The person who looks after the computer runs the program with `strace`:

```text
$ strace -e trace=openat,read,write,close ./agenda
openat(AT_FDCWD, "/etc/ld.so.cache", O_RDONLY|O_CLOEXEC) = 3
close(3)                                = 0
openat(AT_FDCWD, "/lib/x86_64-linux-gnu/libc.so.6", O_RDONLY|O_CLOEXEC) = 3
read(3, "\177ELF\2\1\1\3\0\0\0\0\0\0\0\0\3\0>\0\1\0\0\0"..., 832) = 832
close(3)                                = 0
openat(AT_FDCWD, "/home/sofia/.agenda.conf", O_RDONLY) = -1 ENOENT (No such file or directory)
openat(AT_FDCWD, "/etc/agenda.conf", O_RDONLY) = 3
read(3, "inicio=08:00\nturno=30\n", 4096) = 22
read(3, "", 4096)                       = 0
close(3)                                = 0
openat(AT_FDCWD, "/var/log/agenda.log", O_WRONLY|O_CREAT|O_APPEND, 0644) = -1 EACCES (Permission denied)
openat(AT_FDCWD, "turnos.txt", O_RDONLY) = 3
read(3, "lunes 08:00 Perez\nlunes 08:30 Gomez\n", 4096) = 36
read(3, "", 4096)                       = 0
close(3)                                = 0
```

(`inicio` means start, `turno` means appointment, `turnos.txt` is the list of appointments and `lunes` is Monday.)

On paper, without reading on, write down:

- which line explains why `agenda` starts at 8 with 30-minute appointments, and which file those values come from;
- what the line with `EACCES` says, what `agenda` couldn’t do and whether that has anything to do with Sofía’s complaint;
- what you would fix and what you would have to look at before touching anything;
- what this trace can’t prove, even if you read it whole.

Decide it on your own, without help: the check asks about these points.

## To take away

- A program in user mode can’t do input and output on its own: it asks the kernel with a system call, which switches the CPU to kernel mode and jumps to a place the kernel set at boot. Windows separates the same two modes.
- The call almost always goes through a C library function, which may have another name (`open` ends in `openat`) or do a lot of work first (`printf` ends in `write`).
- In a trace, each line says what was asked for and what the kernel returned: a file descriptor (the lowest free one), a number of bytes (0 at the end of the file) or -1 with the error’s name.
- `strace` shows the boundary between the program and the kernel, not what the program does inside nor the calls the vDSO handles.

> **Sources.** The `-e trace`, `-o`, `-f` and `-T` options are summarized from [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html), “Options” section, and that vDSO calls don’t appear in a trace, from [vdso(7)](https://man7.org/linux/man-pages/man7/vdso.7.html), “Description” and “strace(1), seccomp(2), and the vDSO” sections; we only link to both and summarize them in our own words. Sofía’s case and its trace are our own.
