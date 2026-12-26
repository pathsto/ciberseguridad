---
original: ae9a6e8ea882
---
# Your file in the `strace` trace

**Help allowed: documentation** in parts 1 to 3: the book and the Linux man pages (`man 2 read`, `man strace` or man7.org). In part 4, **no help**: what you gathered in the earlier parts and what you saw in the class. Everything is free and needs no account: the book is open on the web and everything else runs in your virtual machine.

**Before checking**, write down what you expect: which calls `strace` will show, in what order and what each one will return. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t. What you do in part 2 adds to the stage’s server log: save it.

## 1. The book (25 min)

1. **Before opening anything**, write in your own words why a program can’t read the disk on its own, what number you think the first file it opens gets and what `read` returns when there’s nothing left to read.
2. Open chapter 6 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf), “Mechanism: Limited Direct Execution,” and read §6.2, “Problem #1: Restricted Operations.” Write down, with the page: what happens if a process in user mode tries an I/O operation; who builds the trap table and when; why the program asks for a call number and not an address; what the kernel does with an argument that points to its own memory (the box “Tip: Be wary of user inputs in secure systems”).
3. Open chapter 39, “[Interlude: Files and Directories](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf).” In §39.3 and §39.4, find what a file descriptor is and why the first `open` returns 3. In §39.5, copy the first table of calls, with their return values and the offset. In §39.7, copy what `write` promises a program and what `fsync` adds.
4. Compare with your answer to step 1: mark what held up, what changed and with which sentence from the book.

**To pick up again:** keep together your earlier answer, the notes with their section and page, and the table from §39.5.

## 2. Your file, your program (55 min)

Start the Debian virtual machine from class 3 and log in with **your user, not as root**: in step 6 you’ll see why it matters.

1. Check whether you have `strace` with `strace -V`. If not, install it with `sudo apt install strace` (or with `su -` and `apt install strace`, if you don’t use `sudo`).
2. Create a file of your own, with whatever you like, and measure it:

   ```sh
   printf 'una línea\notra línea\n' > propio.txt
   wc -c propio.txt
   ```

   Write down how many bytes it has: we call it $n$. An accented letter takes 2 bytes.
3. **Before running it**, write down which lines you expect to see for `propio.txt` in this trace, with what each one will return. Then:

   ```sh
   strace -e trace=openat,read,write,close cat propio.txt
   ```

   Mark each expected line as **same**, **different** or **didn’t expect it**. How many bytes did `cat` ask for in each `read`? If you try `cat propio.txt > copia.txt`, you may see `copy_file_range` instead of `read` and `write`: look it up in its man page and write down what it does.
4. Write the `leer` program from the second reading with `nano leer.c` and compile it with `gcc -Wall -o leer leer.c`. If you don’t have `gcc`, install it with `sudo apt install gcc libc6-dev`.
5. **The count.** Choose two read sizes $b$: one that divides $n$ and one that doesn’t. For each one, **before running it**, work out with the formula from the reading how many `read` calls you expect and what each one will return. Then:

   ```sh
   strace -o traza-b.txt -P propio.txt ./leer propio.txt <b> > /dev/null
   cat traza-b.txt
   grep -c '^read(' traza-b.txt
   ```

   With `-P propio.txt`, `strace` shows only the calls that touch that file: that way the loader’s reads, which also use file descriptor 3, aren’t counted. The `grep` counts the reads. Compare with your count and relate each line of the trace to a line of `leer.c`.
6. **Two errors.** Before each command, write down which error you expect `strace` to show and what `leer` will write:

   ```sh
   strace -e trace=openat ./leer no-existe.txt 10
   cp propio.txt cerrado.txt
   chmod 000 cerrado.txt
   strace -e trace=openat ./leer cerrado.txt 10
   ```

   Explain what difference there is between the two errors. If you run the second one as root, what happens? Try it with `sudo ./leer cerrado.txt 10` only if you use `sudo`, and explain the result with what you saw in check 1 about root and kernel mode. At the end, delete `cerrado.txt`.

**To pick up again:** save your predictions, `traza-b.txt` for both sizes and the outputs of the errors, with your explanations.

## 3. Waits and children (35 min)

1. **A `read` that waits.** Before running it, write down how many seconds you think `leer` will spend inside the first `read` and what state `ps` will show meanwhile. Then launch it in the background and, while it waits, look at its state:

   ```sh
   (sleep 20; echo listo) | strace -T -e trace=read ./leer /dev/stdin 64 &
   ps -o pid,stat,cmd -C leer
   ```

   After twenty seconds the rest of the trace appears; press Enter to see the shell prompt again. Explain the number between `< >` and the `STAT` column with what you saw in class 4.
2. **A child.** Before running it, write down which calls you think `bash` makes to run `leer` and what PID `leer` will have. Then:

   ```sh
   strace -f -e trace=clone,clone3,execve,wait4 bash -c './leer propio.txt 100 > /dev/null; echo fin'
   ```

   Mark which line creates the child process, which one changes its program and which one waits for it to end. Relate it to `fork`, which creates the child, and `exec`, which changes its program: why does `clone` show up and not `fork`? Look it up in the “C library/kernel differences” subsection of [fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html).

**To pick up again:** save both outputs, the `ps` one and your explanations.

## 4. Rocío’s report (40 min)

Fictional case. Rocío made a program, `respaldo`, that copies the day’s sales, `ventas.txt`, to a USB stick, with the date in the name. She ran it with `strace` and wrote a report. This is the trace, without the loader’s lines:

```text
$ strace -e trace=openat,read,write,close ./respaldo
openat(AT_FDCWD, "ventas.txt", O_RDONLY) = 3
openat(AT_FDCWD, "/media/usb/ventas-2026-12-19.txt", O_WRONLY|O_CREAT|O_TRUNC, 0644) = 4
read(3, "fecha,producto,cantidad,importe\n"..., 4096) = 1200
write(4, "fecha,producto,cantidad,importe\n"..., 1200) = 1200
read(3, "", 4096)                       = 0
close(3)                                = 0
close(4)                                = 0
+++ exited with 0 +++
```

(`respaldo` means backup; `ventas.txt` holds the sales, with columns date, product, quantity and amount.)

And this is her report:

“The copy works, but I found two odd things. First, the second read returned 0: it failed halfway through the file, although luckily the first one had already brought everything; the disk needs checking. Second, no call to ask for the time appears in the trace, so the date in the name doesn’t come from the system clock: someone left it written in the program. The good news is that `write` returned the 1200 bytes and `close` gave 0: the copy was saved on the USB stick and it can be removed as soon as `respaldo` ends.”

Decide what you would sign in the report. **Before looking for evidence**, write down your prediction for each of the three statements. Then gather what supports or contradicts it with what you did in parts 2 and 3, with the man pages and with a minimal test in your virtual machine. Hand in your verdict on each statement, the version you would sign and which part of the case you can’t check from your virtual machine.

**To pick up again:** save your prediction, the evidence and the verdict before opening the solution.

> **Sources.** The book *Operating Systems: Three Easy Pieces*, by Remzi and Andrea Arpaci-Dusseau, we only link to (it has no open license). We only link to the man pages. The `leer` program, Rocío’s case and its trace are our own.
