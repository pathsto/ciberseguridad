---
original: ba2b9c471a0f
---
# What it sees and what it can use

If a container is one more process of the machine, why does it look alone from inside? The kernel gives it two things: a separate view of some parts of the system and a limit on what it can spend. This block shows the first with a worked case and leaves the second for you to complete.

## A worked case: the same process, two numbers

The nephew leaves a container running for a while, with `sleep 300`, and looks at it from both sides. `-d` leaves it running in the background, `--name` gives it a name to refer to it later, `docker top` shows its processes as seen from the machine and `docker exec` runs one more command inside the container:

```text
$ docker run -d --rm --network none --name prueba alpine:3.22 sleep 300
$ docker top prueba -o pid,ppid,user,args
PID                 PPID                USER                COMMAND
295233              295210              root                sleep 300
$ ps -o pid,ppid,user,args -p 295233
    PID    PPID USER     COMMAND
 295233  295210 root     sleep 300
$ docker exec prueba ps
PID   USER     TIME  COMMAND
    1 root      0:00 sleep 300
    7 root      0:00 ps
```

(`docker run -d` also prints the container’s identifier: it was removed from the output.)

1. **From the machine**, `sleep 300` is one more process: it has PID 295233, runs as `root` and `ps` lists it, like any other. Its parent isn’t the nephew’s shell: `ps -o pid,args -p 295210` shows `/usr/bin/containerd-shim-runc-v2`, a program that was installed with Docker.
2. **From inside**, the same process has PID 1, and `ps` shows only two processes: `sleep` and `ps` itself. The hundreds of other processes of the machine don’t appear.
3. **They aren’t two processes.** It’s a single one, with two numbers: the kernel put it in a new **PID namespace**, where numbering starts at 1. From inside, only the processes of that namespace are visible; from outside, all of them are, including the ones inside.

Each process has in `/proc/<pid>/ns/` one entry for each namespace it belongs to, with a number: if two processes show the same number, they are in the same namespace. In our own test:

```text
$ readlink /proc/self/ns/pid /proc/self/ns/uts
pid:[4026531836]
uts:[4026531838]
$ docker exec prueba readlink /proc/1/ns/pid
pid:[4026535269]
$ docker exec prueba readlink /proc/1/ns/uts
uts:[4026535267]
$ docker exec prueba hostname
9a1241145f5c
```

The container has another PID namespace and another hostname namespace (*UTS*): that’s why `hostname` inside shows a name of its own, the beginning of the container’s identifier. Linux has eight kinds of namespaces; the ones you’ll see most in a container are these:

| Namespace | What the container sees separately |
| --- | --- |
| PID | Its processes, numbered from 1 |
| Mount | Its file tree: it starts with the image’s files |
| UTS | Its hostname |
| Network | Its network interfaces and its ports |
| User | Its account numbers, if configured (Docker doesn’t do it unless asked) |

A namespace changes **what the process sees**. It doesn’t give it a kernel of its own: the one that handles its calls is the same as the machine’s.

## To complete: what it can use

What a container can spend is controlled by another piece of the kernel, **control groups** (*cgroups*): each container ends up in a group, and the kernel keeps track of what the whole group uses and puts a cap on it. `--memory` and `--cpus` of `docker run` set those caps, and inside the container they can be read in `/sys/fs/cgroup`:

```text
$ docker run --rm --network none --memory 64m alpine:3.22 sh -c 'cat /sys/fs/cgroup/memory.max; free -m | head -2'
67108864
              total        used        free      shared  buff/cache   available
Mem:          15394        4992        1053        3974        9349        6097
$ docker run --rm --network none --cpus 1 alpine:3.22 sh -c 'cat /sys/fs/cgroup/cpu.max; nproc'
100000 100000
16
$ nproc
16
```

`memory.max` is the memory cap, in bytes:

$$
64 \times 1024 \times 1024 = 67\,108\,864
$$

`cpu.max` has two numbers: how many microseconds of CPU the group can use in each period and how long the period lasts. With `100000 100000`, the group can use 100,000 µs of CPU every 100,000 µs:

$$
\frac{100\,000\ \mu\text{s}}{100\,000\ \mu\text{s}} = 1 \text{ CPU}
$$

But `free -m` shows 15,394 MB, the memory of the whole computer, and `nproc` shows 16, the same as outside. Compare with class 3: in the virtual machine, `nproc` showed the virtual CPUs you chose, and changed when you changed them with the machine powered off; `free -m` showed a total a bit lower than the base memory, like Abril’s 1967 MB with 2048 MB assigned.

Complete the reason on paper, without reading on: in the virtual machine, `nproc` and `free` showed what was assigned because…; in the container they show the whole computer’s because… Think about which kernel answers in each case and which hardware that kernel sees. Also write down what `cpu.max` and `nproc` would show on the same computer with `--cpus 0.5`. The check asks about this.

> **Source:** the kinds of namespaces, what each one isolates and the `/proc/<pid>/ns/` directory, from [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html), sections “Namespace types” and “The /proc/pid/ns/ directory”; that the first process of a new PID namespace has PID 1, from [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html); that `nproc` counts the CPUs available to the process, from [nproc(1)](https://man7.org/linux/man-pages/man1/nproc.1.html); that `/proc/meminfo`, which `free` reads, reports the system’s memory, from [proc_meminfo(5)](https://man7.org/linux/man-pages/man5/proc_meminfo.5.html). The man pages are only linked. The formats of `memory.max` and `cpu.max`, from [Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), in the Linux kernel documentation, sections “CPU Interface Files” and “Memory Interface Files,” which is only linked (GPL 2). That Docker creates namespaces and control groups for each container, from “Kernel namespaces” and “Control groups” in [Docker Engine security](https://docs.docker.com/engine/security/), and what `--memory` and `--cpus` set, from [Resource constraints](https://docs.docker.com/engine/containers/resource_constraints/), by Docker, which are only linked (Apache 2.0). The case, the table and the outputs (from our own tests) are our own.
