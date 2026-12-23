---
original: dec70ac7df78
---
# The three wrong statements

The wrong ones are 3, 8 and 9.

**3. “The fourth `read` returns 0 because the kernel couldn’t read any more; at the end it would have returned -1 with `ENOENT`.”** It’s the other way around. According to read(2), 0 indicates the end of the file, and -1 indicates an error, with its name in the trace. And `ENOENT` is “that file doesn’t exist”: it’s an error from `openat`, not from a read on a file that’s already open. To notice, you had to look at `leer`’s `while`: it ends when `read` returns 0 or less, and then the program closes the file and exits with 0; if there had been an error, the trace would show `= -1` and a name. **What I would sign:** “The fourth `read` returns 0: `leer` reached the end of the file.” Minimal test: `strace -P stock.txt ./leer stock.txt 24` shows one `read` of 24 and another of 0, none of -1.

Number 2, its pair, is correct: returning less than was asked for isn’t an error if fewer bytes were left. With both together you see the whole rule: a positive number is the bytes read, 0 is the end and -1 is an error.

**8. “With `stok.txt`, `leer` goes on with file descriptor -1 and the next `read` fails.”** In the trace there’s no `read` after the failed `openat`: there’s a single `write`, the message’s, and the program ends with 1. The code explains it: `if (fd < 0) { perror("open"); return 1; }`. `leer` looks at the -1 and leaves before reading. To notice, it was enough to read the trace line by line instead of imagining what might happen. **What I would sign:** “With `stok.txt`, `openat` returns -1 with `ENOENT`; `leer` writes the message to standard error and ends with 1, without trying to read.” Minimal test: `strace -e trace=read ./leer stok.txt 10` shows no `read` of the file, only the loader’s.

Number 7, its pair, is correct: the kernel returns the error, the library leaves it in `errno` and `perror` translates it into the text you see, with a `write` to file descriptor 2.

**9. “With 5 bytes per read, `stock.txt` would need 5 calls to `read`.”** The count of the reads that bring data is right, $\lceil 24/5 \rceil = 5$, but the one that returns 0 is missing: without it, `leer` doesn’t know it’s done. It’s $5 + 1 = 6$, with reads of 5, 5, 5, 5, 4 and 0. To notice, you had to look at the trace with 10 bytes per read: three reads with data and a fourth that returns 0. **What I would sign:** “With 5 bytes per read, `stock.txt` needs 6 calls to `read`: five with data and one that returns 0.” Minimal test: `strace -P stock.txt ./leer stock.txt 5 > /dev/null` and count the `read` lines.

**The correct ones that look like mistakes.**
- Numbers 1 and 4 talk about file descriptors and both are right. The file got 3, the lowest free one; the 1 in the `write` calls is standard output, which the process had open since it started, not a file `leer` opened. Whoever marks 4 thinks 1 is “the first file”: that’s why the text appears on the screen, mixed with the trace.
- Numbers 5 and 6 talk about the trap and both are right: 5 says what happens on each line (kernel mode and back) and 6, who runs the instruction (the C library, not the code written by whoever made `leer`). Whoever marks them as contradictory confuses who writes the instruction with what the CPU does.

> **Sources.** What `read` returns, from [read(2)](https://man7.org/linux/man-pages/man2/read.2.html), “Return value” section; the lowest free file descriptor, from [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), “Description” section; the error the library stores in `errno` and the function that wraps it, from [intro(2)](https://man7.org/linux/man-pages/man2/intro.2.html), “Return value” section; `ENOENT`, from [errno(3)](https://man7.org/linux/man-pages/man3/errno.3.html). We only link to the man pages and summarize them in our own words. The traces are from tests of our own and the explanation is our own.
