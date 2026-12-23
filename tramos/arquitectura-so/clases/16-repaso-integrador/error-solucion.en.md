---
original: e1810708a20a
---
# The three wrong ones: 3, 5 and 8

All three start from an output that was copied properly. The mistake is in what Bruno deduces. The tests below weren’t run on Debian: they say what’s expected, and why.

## 3: the worker can write to it too

- **What refutes it.** `ls -l` shows `-rw-r-----`: the `w` is the owner’s, root’s. The group gets `r--`. The worker, which runs as `www-data`, reads the file and can’t write to it.
- **Smallest test.** On a virtual machine of your own, `sudo -u www-data test -w /srv/camping/tarifas.txt; echo "salida: $?"`. A 1 is expected. With `-r` instead of `-w`, a 0. Without a virtual machine, the two lines above are enough.
- **Why it matters.** Belonging to the group gives you what the group’s three letters say, not what the owner has. Whoever believes 3 will think that a flaw in nginx is enough to change the rates.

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
- **4.** `cmp` with no output and with 0 says that the two files are the same. Bruno claims no more than that: not that they’re up to date, nor that they’re what the page delivers. For the latter you’d have to compare with what `curl` returns.
- **6.** The message names the cause and `df` confirms it. A permission would give `Permission denied`.
- **7.** The two `uname -r` lines match. The image brings files, not a kernel.
- **9.** `enabled` is a saved request, not a result. It says what’s going to be tried and what’s left to look at.

**If you marked 6 or 9,** reread what they claim: both stay within what the output shows. **If you marked 2** because Bruno didn’t check that the log was closed, your care is good: it’s the right question when `df` **doesn’t** go down. Here it did.

> **Source:** that a single class of permissions gets looked at, from [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html); that nginx’s workers serve the requests, from the [Beginner’s Guide](https://nginx.org/en/docs/beginners_guide.html); `ps`’s columns, from [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html); each namespace’s view of processes, from [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html). They’re linked to. The case and the outputs are our own.
