---
original: c7c0729d2d50
---
# The nephew’s explanation

Fictional case. After trying the label program, Marta’s nephew wrote for the server log an explanation of how a container works in the hardware store’s virtual machine, with Debian 13. The accounts and the tree are those of class 9: `marta` is 1000, `tomas` 1001 and `ferreteria` group 1003; `sueldos.txt` is `-rw------- marta ferreteria`. The virtual machine has 4 CPUs assigned, and all the containers in the explanation use the `alpine:3.22` image, as in the readings and the practice, with its `nproc`, which is BusyBox’s, and Docker’s usual configuration.

It’s orderly and sounds confident. **It has three wrong statements.**

1. If `uname -r` gives the same in an Alpine container and in the virtual machine, the container uses the virtual machine’s kernel, even though its `/etc/os-release` says Alpine.
2. If I run the same image with Docker Desktop on a Mac, `uname -r` inside will show the kernel of the Linux virtual machine that Docker Desktop manages, not macOS’s.
3. From the virtual machine, `ps` shows the container’s `sleep` with an ordinary PID; inside, that same process is PID 1.
4. With `--cpus 1`, `nproc` inside the container shows 1, just like in a virtual machine with a single CPU assigned: that’s how you check that the cap was applied.
5. With `--memory 64m`, `memory.max` inside says `67108864`, even though `free -m` shows the memory of the whole virtual machine: the cap is held by the control group.
6. A file that root creates from the container in a folder mounted with `-v` ends up in the virtual machine with owner `root`.
7. The container’s root can’t read `sueldos.txt` in a mounted folder: it’s root only inside the container, and for the virtual machine it’s an unprivileged account.
8. Mounting with `:ro` stops ordinary accounts, but not the container’s root: with `CAP_DAC_OVERRIDE` it bypasses the permissions and can write to the folder anyway.
9. With `--user 1001:1001`, the kernel compares 1001 with the owner of each file, even though the container’s `/etc/passwd` has no account with that number.

Before looking anything up, write down your verdict for each statement. Then look in the readings, in your outputs from the practice and in the documentation for what decides it. For each wrong statement, write which fact or which document refutes it and the statement you would sign; if you have your virtual machine at hand, also give the minimal test that shows it. For each correct statement, point out what backs it up. Save your ruling before opening the solution.
