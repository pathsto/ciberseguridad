---
original: a15164ae2bf1
---
# The three wrong ones: 3, 5 and 8

All three start from an output that was copied properly. The mistake is in what Bruno deduces. The tests below weren’t run on Debian: they say what’s expected, and why.

## 3: the page shows it because nginx is root

- **What refutes it.** `ps` shows two processes. The one that starts is root’s; the one that serves the requests and opens the files is the worker, and it runs as `www-data`. `ls -l` shows `-rw-r-----` and the group `www-data`: the worker reads through the **group’s `r`**. Nobody skipped anything.
- **Smallest test.** On a virtual machine of your own, `sudo chmod g-r` on the file and request the page. If Bruno were right, it would still show. A 403 is expected. Afterwards, `sudo chmod g+r`. Without a virtual machine, the two lines above are enough.
- **Why it matters.** Whoever believes 3 will think that permissions protect nothing from nginx.

## 5: `reservas` is two processes with two counts

- **What refutes it.** Both rows have the same PID, 640. What changes is the LWP, and `NLWP` says 2: it’s **one process with two threads**. Threads share memory, so there’s no reason to assume one count per thread.
- **Smallest test.** `ps -C reservas -o pid,nlwp`, without `-L`: a single row is expected, with a 2. If they were two processes, there’d be two PIDs.
- **What it could be, then.** The “sometimes” fits a race condition: both threads read the same free pitch before one of them marks it. It’s a hypothesis: to confirm it you have to see the code.

## 8: from the container you can see all the processes

- **What refutes it.** `docker exec mapa ps -e` shows two: `mapa`, with PID 1, and `ps` itself. There’s no `reservas`, and no nginx. Sharing the kernel isn’t sharing the view: each container has its own PID **namespace**, its own list of processes.
- **Smallest test.** It’s that very line. The other way round it does happen: `ps -e` on the virtual machine also shows the `mapa` process, with another PID.
- **When it would be true.** If the container had been created with `--pid=host`. The output shows it wasn’t.

## The correct ones

- **1.** `line 6` proves that Bash was executing the script. It remains to be seen whether the missing permission is the file’s or the folder’s: the notes don’t claim either.
- **2.** `df` shows two different file systems. Within the same one, `mv` only changes where the name is. The fact that `/` went down straight away also shows that no process had that log open.
- **4.** `cmp` with no output and with 0 says that the contents are the same. Bruno marks the limit well: the same isn’t up to date.
- **6.** The message names the cause and `df` confirms it. A permission would give `Permission denied`.
- **7.** The two `uname -r` lines match. The image brings files, not a kernel.
- **9.** `enabled` is a saved request, not a result. It says what’s going to be tried and what’s left to look at.

**If you marked 6 or 9,** reread what they claim: both stay within what the output shows. **If you marked 2** because Bruno didn’t check that the log was closed, your care is good: it’s the right question when `df` **doesn’t** go down. Here it did.

> **Source:** that nginx’s workers serve the requests, from the [Beginner’s Guide](https://nginx.org/en/docs/beginners_guide.html); `ps`’s columns, from [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html); each namespace’s view of processes, from [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html). They’re linked to. The case and the outputs are our own.
