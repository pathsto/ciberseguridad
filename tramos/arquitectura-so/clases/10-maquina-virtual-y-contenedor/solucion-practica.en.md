---
original: 130fdb78e4fc
---
# A reference solution

The outputs are from our own tests with Docker 29.1 on a computer with Ubuntu 26.04, with no virtual machine in between, and the hardware store’s tree set up with the reading’s numbers (1000 for Marta, 1001 for Tomás, 1003 for `ferreteria`). In your virtual machine, with Debian 13’s `docker.io`, the kernel will be Debian’s, from the 6.12 series, and the PIDs, account numbers and sizes may differ. What has to match is what stays the same and what changes, what works, what fails and why.

## 1. What the texts say

- **Docker** (section “What a container is”): a container is an ordinary process of the computer that runs isolated, and it gets three things: its own file system, its own view of the system (its processes, its network interfaces, its hostname) and memory and CPU caps that can be set.
- **Docker** (“Containers versus virtual machines”): each virtual machine boots its complete system, with its kernel; the containers on a machine share its kernel. What separates containers is that kernel; what separates virtual machines is the hardware boundary the hypervisor creates, which is the stronger separation.
- **Microsoft**, row “Isolation”: the virtual machine isolates completely from the host and from the others; the container gives lightweight isolation, which isn’t as strong a security boundary. Row “Operating system”: the virtual machine runs a complete system, with the kernel; the container runs the part of the system that works in user mode. Row “Guest compatibility”: almost any system runs in the virtual machine; the container runs on the same version of the system as the host. That last point is what it adds: on Windows, with process isolation, the image generally has to have the same build number as the host. Microsoft documents exceptions, such as Windows Server 2022 images on Windows 11 (and on Windows Server 2025), and with Hyper-V isolation, which puts the container in a lightweight virtual machine with its own kernel, images of versions older than the host’s can run. On Linux, the test in part 2 shows what they share: the kernel, not the distribution.

## 2. Docker in your virtual machine

In our own test, the computer and the two containers showed the same kernel and different files:

```text
$ uname -r
7.0.0-48-generic
$ head -2 /etc/os-release
PRETTY_NAME="Ubuntu 26.04.1 LTS"
NAME="Ubuntu"
$ docker run --rm --network none alpine:3.22 sh -c 'uname -r; head -2 /etc/os-release'
7.0.0-48-generic
NAME="Alpine Linux"
ID=alpine
$ docker run --rm --network none debian:trixie sh -c 'uname -r; head -2 /etc/os-release'
7.0.0-48-generic
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
NAME="Debian GNU/Linux"
```

In your virtual machine:

| Where | `uname -r` | First line of `/etc/os-release` |
| --- | --- | --- |
| Your computer | Its system’s: on Windows, `ver` shows the Windows version; on macOS, Darwin’s; on Linux, its kernel’s | On Linux, your distribution’s; on Windows and on macOS that file doesn’t exist (on macOS, `sw_vers` shows the version) |
| The virtual machine | One from the 6.12 series, Debian’s | Debian 13 |
| The Alpine container | **The same** as the virtual machine | Alpine |
| The Debian container | **The same** as the virtual machine | Debian 13, the same as the virtual machine: it comes from the image |

The drawing has to show two kernels: your computer’s, at the bottom, and the virtual machine’s, which handles Debian’s programs and the two containers. The containers don’t have their own kernel: only the system files change. But the outputs alone aren’t enough to draw it, and it helps to separate what can be inferred from them and what is known from how each place is built. A different `uname -r` proves they’re different kernels; an equal one doesn’t prove it’s the same, because two different kernels can return the same string (for example, a computer with Debian 13 and the same kernel version as the virtual machine). And `/etc/os-release` shows the files each one sees, not who handles it: the virtual machine and the Debian container both show Debian 13; only the Alpine one shows another system. That the virtual machine boots its own kernel and that the containers use that one, without booting any, is known from the architecture, as in reading 1 and class 3; the outputs are consistent with that, and the one that says the most is the Alpine container’s: another system’s files with the same `uname -r` as the virtual machine.

**What it doesn’t prove:** that the image doesn’t carry any stored kernel file; it proves that, if it does, that isn’t the one running.

## 3. What it sees and what it can use

**The same process, two numbers.** In our own test:

```text
$ docker top prueba -o pid,ppid,user,args
PID                 PPID                USER                COMMAND
295233              295210              root                sleep 300
$ docker exec prueba ps
PID   USER     TIME  COMMAND
    1 root      0:00 sleep 300
    7 root      0:00 ps
```

`sleep` is PID 1 inside and another number outside, it shows up as `root` on the machine and its parent is `containerd-shim-runc-v2`. `hostname` inside shows the beginning of the container’s identifier; outside, the virtual machine’s name.

**The namespaces.** The `pid:[…]` of `/proc/1/ns/pid` seen from inside matches that of `/proc/<PID>/ns/pid` seen from the virtual machine: they’re the same process seen from two sides, and the number is that of its process namespace. Your shell’s in the virtual machine is a different one. In our own test, the first two gave `pid:[4026535269]` and the shell, `pid:[4026531836]`.

**The signal to PID 1.** `sudo kill <PID>` did nothing: `docker ps` kept showing the container. `docker stop` took 10.13 seconds. According to pid_namespaces(7), “The namespace init process,” the PID 1 of a process namespace only receives the signals for which it has set up a handler, even if they come from a namespace higher up, except `SIGKILL` and `SIGSTOP`; `sleep` doesn’t set one up for `SIGTERM`. `docker stop` sends `SIGTERM`, waits (10 seconds by default for a Linux container) and then sends `SIGKILL`. There’s no system to shut down: there’s a process that didn’t heed the first signal.

**The caps.**

```text
$ docker run --rm --network none --memory 64m alpine:3.22 sh -c 'cat /sys/fs/cgroup/memory.max; free -m | head -2'
67108864
              total        used        free      shared  buff/cache   available
Mem:          15394        4992        1053        3974        9349        6097
$ docker run --rm --network none --cpus 0.5 alpine:3.22 sh -c 'cat /sys/fs/cgroup/cpu.max; nproc'
50000 100000
16
$ docker run --rm --network none --cpuset-cpus 0 alpine:3.22 nproc
1
```

`free` and `nproc` show the whole machine because what answers is its kernel, which sees all the hardware; the caps are in the control group. `--cpuset-cpus` does change `nproc` because it doesn’t limit time: it changes which CPU the process can use, and the BusyBox `nproc` that Alpine 3.22 ships counts the CPUs available to the process, without looking at the quota.

**Going over the cap.** The command ended with `Killed` and `salida: 137`. According to the cgroup v2 documentation, when a group reaches `memory.max` and can’t free memory, the kernel invokes the OOM killer in that group: it terminates a process of the container. `Killed` is what the shell reports when a process ended by `SIGKILL`, and 137 is 128 + 9, the number of that signal, as in the “EXIT STATUS” section of [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html).

**What it doesn’t prove:** that the separate view prevents everything; it proves what is seen and what is counted, not that a kernel bug can’t cross from one container to another.

## 4. Root and the hardware store’s folder

| Way | Read `sueldos.txt` | Add to `stock.txt` | List `pedidos` | Create in `pedidos` |
| --- | --- | --- | --- | --- |
| Root | Yes | Yes | Yes | Yes, and it belongs to root |
| Tomás’s account (`--user 1001:1001`) | “Permission denied” | “Permission denied” | “Permission denied” | “Permission denied” |
| Root with `:ro` | Yes | “Read-only file system” | Yes | “Read-only file system” |

In our own test:

```text
$ docker run --rm --network none -v /srv/ferreteria:/datos debian:trixie sh -c 'id; cat /datos/sueldos.txt; touch /datos/pedidos/nota.txt; ls -ln /datos/pedidos'
uid=0(root) gid=0(root) groups=0(root)
marta 900000
tomas 750000
total 0
-rw-r--r-- 1 0 0 0 Dec 19 07:05 nota.txt
$ docker run --rm --network none --user 1001:1001 -v /srv/ferreteria:/datos debian:trixie sh -c 'id; cat /datos/sueldos.txt; ls /datos/pedidos'
uid=1001 gid=1001 groups=1001
cat: /datos/sueldos.txt: Permission denied
ls: cannot open directory '/datos/pedidos': Permission denied
$ docker run --rm --network none -v /srv/ferreteria:/datos:ro debian:trixie sh -c 'cat /datos/sueldos.txt; touch /datos/pedidos/otra.txt'
marta 900000
tomas 750000
touch: cannot touch '/datos/pedidos/otra.txt': Read-only file system
```

(The test folder was at another path on the computer; it’s shown with the virtual machine’s. The time inside is in UTC. In our own test the files were called `nota.txt`, `otra.txt` and `n3.txt`, not `prueba-…`; what shows who created each one is the owner it ended up with.)

With the group added, in our own test with Alpine and a file that didn’t exist:

```text
$ docker run --rm --network none --user 1001:1001 --group-add 1003 -v /srv/ferreteria:/datos alpine:3.22 sh -c 'id; ls /datos/pedidos; echo arandelas 90 >> /datos/stock.txt && echo agrego; cat /datos/sueldos.txt; touch /datos/pedidos/n3.txt && echo creo'
uid=1001 gid=1001 groups=1001,1003
nota.txt
agrego
cat: can't open '/datos/sueldos.txt': Permission denied
creo
```

Afterwards, `ls -ln` in `pedidos` showed `-rw-r--r-- 1 1001 1001 0 Dec 19 04:05 n3.txt`: owner 1001 shows that this container created it.

- **Root** is account 0 of the same kernel, with `CAP_DAC_OVERRIDE`: it bypasses the read and write permissions. What it creates ends up in the virtual machine with owner and group `root`.
- **With Tomás’s account**, the kernel applies class 9’s rule to the numbers. 1001 isn’t the owner (1000) nor, with `--user 1001:1001`, in group 1003: it gets the others’ class, `---` on `sueldos.txt`, `r--` on `stock.txt` (no `w`) and `---` on `pedidos`.
- **Tomás, inside and outside.** `sudo -u tomas ls /srv/ferreteria/pedidos` works because the process has the account’s groups, `ferreteria` included; the container with `--user 1001:1001` only has group 1001, because with the explicit `UID:GID` form Docker doesn’t look up supplementary groups. In Moby 26.1.5, the version of Debian 13’s `docker.io`, the code that resolves `--user` only adds them when an account is given without a group (`--user tomas` or `--user 1001`) and that account is in the image’s `/etc/passwd`; if the group is given, it uses that group and no other, even if the image had an account 1001 that was a member of other groups. Besides, Alpine has no account with that number, and the virtual machine’s groups don’t count: the container reads its image’s `/etc/group`. With `--group-add 1003`, `id` showed `groups=1001,1003`; listing `pedidos`, creating there a file that didn’t exist (`n3.txt`) and adding a line to `stock.txt` worked, with the group’s permissions (`rwx` on `pedidos`, `rw-` on `stock.txt`), and what was created belonged to 1001, group 1001. A `touch` on a file that already existed, such as `nota.txt`, root’s and 644, wouldn’t have measured the same thing: nothing is created, and changing the date of someone else’s file requires being able to write it. `sueldos.txt` still gave “Permission denied”: the group has `---`.
- **Two similar errors.** “Permission denied” is `EACCES`: a permission is missing, and it’s fixed with permissions. “Read-only file system” is `EROFS`: the mount doesn’t let anyone write, root included, and no `chmod` changes that. With our own test using `strace` inside the container: `openat(AT_FDCWD, "/datos/pedidos/otra.txt", O_WRONLY|O_CREAT|O_NOCTTY|O_NONBLOCK, 0666) = -1 EROFS (Read-only file system)`.
- **The `docker` group.** Whoever is in the group can run the first row of the table without `sudo`: a container as root, with any folder of the machine mounted. That’s why the documentation says the group grants root-level privileges.

**What it doesn’t prove:** that there’s no other way to reach `sueldos.txt`; it proves what each way of running the container can do with this folder mounted.

## 5. The nephew’s report

1. **Right fact, wrong conclusion.** The 6.12-series kernel is that of the virtual machine, which has Debian 13: the image didn’t bring it. The minimal test is running `uname -r` in the Alpine container on the same virtual machine: it gives the same kernel, even though Alpine isn’t Debian. In our own test, the Debian 13 container showed `7.0.0-48-generic`, Ubuntu’s, because the machine was Ubuntu.
2. **Wrong.** `nproc` isn’t the evidence of the cap: Alpine 3.22’s BusyBox one counts the CPUs available to the process, and the quota doesn’t take them away; GNU coreutils 9.8 or later does take it into account, so the result depends on the image. The cap is in `cpu.max`, which with `--cpus 0.5` shows `50000 100000`. To see that it slows things down, you can leave a loop keeping the CPU busy and look at `docker stats`: in our own test, `docker run -d --cpus 0.5 alpine:3.22 sh -c 'while :; do :; done'` stayed at 50% of one CPU.
3. **Wrong.** There’s no system to shut down. `docker stop` sends `SIGTERM` to the container’s PID 1, `sleep` has no handler for that signal and the kernel doesn’t deliver it; after 10 seconds, Docker sends `SIGKILL`.
4. **Wrong.** With all of `/srv/ferreteria` mounted and the program running as root, the kernel sees it as account 0 with `CAP_DAC_OVERRIDE`, and it can read `sueldos.txt` even though it’s 600. That the container “isn’t Marta” doesn’t matter: root doesn’t need to be.

**The `docker run` I would sign:**

```sh
sudo docker run -d --name etiquetas --user 1001:1001 -v /srv/ferreteria/precios:/datos:ro etiquetas:1.0
```

- `-v /srv/ferreteria/precios:/datos` mounts only the folder it needs: `sueldos.txt` isn’t in its tree.
- `:ro`, because it only has to read: not even root could write there.
- `--user` with an unprivileged account, Tomás’s or one created for the program, which reads `lista.txt` with the others’ `r`.
- If the program doesn’t need the network, `--network none`. And nobody in the `docker` group.

**What I can’t check from the virtual machine:** how the real image behaves, since it’s fictional; whether it needs to write somewhere, and whether a kernel bug would allow escaping the container: that separation is set by the kernel, and a separate virtual machine would be the stronger boundary.

> **Source:** the Docker material, from [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), sections “What a container is” and “Containers versus virtual machines”; the additional groups and the default capabilities, from “Additional groups” and “Runtime privilege and Linux capabilities” in [Running containers](https://docs.docker.com/engine/containers/run/), and why `UID:GID` adds no supplementary groups, from the code of [user.go in Moby v26.1.5](https://github.com/moby/moby/blob/v26.1.5/vendor/github.com/moby/sys/user/user.go#L345-L420), lines 345 to 420 (Apache 2.0, only linked); the signal and the 10-second wait, from [docker container stop](https://docs.docker.com/reference/cli/docker/container/stop/); the `docker` group, from [Linux post-installation steps for Docker Engine](https://docs.docker.com/engine/install/linux-postinstall/). Docker’s documentation is only linked (Apache 2.0). The rows of Microsoft’s table were summarized from [Containers vs. virtual machines](https://learn.microsoft.com/en-us/virtualization/windowscontainers/about/containers-vs-vm), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (changes: summary), which versions run with each isolation mode, from [Windows container version compatibility](https://learn.microsoft.com/en-us/virtualization/windowscontainers/deploy-containers/version-compatibility), by Microsoft, CC BY 4.0, and Hyper-V isolation, from [Isolation modes](https://learn.microsoft.com/en-us/virtualization/windowscontainers/manage-containers/hyperv-container), by Microsoft, CC BY 4.0. The signals to PID 1, from [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html), “The namespace init process”; `EACCES` and `EROFS`, from [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), “Errors”; BusyBox’s `nproc`, from [BusyBox’s `nproc` code](https://github.com/mirror/busybox/blob/master/coreutils/nproc.c), in a mirror of the BusyBox repository, identical to that of version 1.37.0, which [Alpine 3.22](https://pkgs.alpinelinux.org/package/v3.22/main/x86_64/busybox) ships (GPL 2, only linked), which counts the CPUs in the process’s affinity mask and doesn’t read the control groups; GNU coreutils’, from [nproc(1)](https://man7.org/linux/man-pages/man1/nproc.1.html) and the [coreutils NEWS](https://github.com/coreutils/coreutils/blob/master/NEWS), version 9.8; the OOM killer and `memory.max`, from [Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), “Memory Interface Files.” The man pages and the kernel documentation are only linked. The outputs are from our own tests and the solution is our own.
