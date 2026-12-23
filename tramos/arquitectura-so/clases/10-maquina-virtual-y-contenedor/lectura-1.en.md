---
original: 3d27864b5919
---
# Same kernel, different files

## The label program

Fictional case. Marta’s nephew found a program to print the price labels for the hardware store. It is distributed as a **container image**: a package with the program and all the files it needs to run. Before taking it to the hardware store’s virtual machine, he tries it on his own computer, which has Ubuntu 26.04 and Docker.

`docker run` creates a **container** from an image and runs inside it the command you give it; `--rm` removes it when the command ends and `--network none` leaves it without a network, which these tests don’t need. The nephew asks the same two questions of his computer and of two containers, one made from the Alpine Linux image and another from the Debian 13 image (`trixie` is the name of Debian 13). The outputs in this class come from our own tests, with Docker 29.1:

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

All three give a different name, and all three show the same kernel. Which operating system does each container use?

## Two different questions

The two lines don’t ask the same thing of the same part of the system:

- `uname -r` makes the `uname` system call, which asks the running kernel for its name and version. As you saw in class 7, a system call is handled by the kernel. Only one kernel runs on the computer, Ubuntu’s, and that’s the one that answers, also when the call comes from a container.
- `/etc/os-release` is a file, with the name and version of the distribution. Each container sees the files of its image: the Alpine one reads Alpine’s `/etc/os-release`, and the Debian one, Debian’s.

That’s why “which operating system does it use” has two answers. The programs, the libraries and the configuration files, the **part of the system that runs in user mode**, come from the image. The kernel is the one of the machine where the container runs. Debian 13 ships kernels from the 6.12 series; the Debian container shows `7.0.0-48-generic`, which isn’t one of them: it’s Ubuntu’s.

A virtual machine is something else. In class 3 you saw that it boots a complete operating system, with its own kernel, on the hardware the hypervisor simulates: `uname -r` inside shows the guest’s kernel, not the host’s. A container doesn’t boot anything: it’s a process of the machine, with its own files and its own separate view. That’s why it starts in about a second.

| Where the program runs | Which kernel handles its calls | Where `/etc/os-release` comes from | What boots when it starts |
| --- | --- | --- | --- |
| On the computer with Ubuntu | Ubuntu’s (7.0) | From Ubuntu | Nothing: it’s one more process |
| In an Alpine container | Ubuntu’s (7.0) | From the Alpine image | Nothing: it’s one more process |
| In a Debian 13 container | Ubuntu’s (7.0) | From the Debian image | Nothing: it’s one more process |
| In a virtual machine with Debian 13 | Debian’s, from the 6.12 series, which the virtual machine booted | From the virtual machine’s disk | A complete system, with its kernel |

## A worked case: the same task in four places

Fictional case. At the hardware store, Marta’s computer has Windows 11. VirtualBox runs there, and in VirtualBox, the virtual machine with Debian 13 from class 3. The nephew wants to install Docker in that virtual machine and run the label program in a container made from the Alpine image. Which kernel handles each program?

```mermaid
flowchart TB
  accTitle: Which kernel each layer uses on the hardware store’s computer
  accDescr: From bottom to top: the computer’s hardware; Windows 11 with its kernel, where the Windows programs and VirtualBox run; the virtual machine, which boots Debian 13 with its own Linux kernel; Docker inside the virtual machine; and the label container, which brings Alpine’s files and uses the virtual machine’s Debian kernel.
  C["Label container: Alpine’s files, no kernel of its own"] --> D["Debian 13 in the virtual machine: its Linux kernel, with Docker"]
  D --> V["VirtualBox: the hypervisor"]
  W["Windows programs"] --> N["Windows 11: its kernel"]
  V --> N
  N --> H["The computer’s hardware"]
```

1. **The Windows programs** make their calls to the Windows kernel.
2. **The virtual machine** booted its own kernel, Debian’s. Debian’s programs make their calls to that kernel, which runs on the hardware VirtualBox simulates.
3. **The container** runs inside the virtual machine: it’s one more Debian process, and its calls are handled by the Debian kernel, even though its `/etc/os-release` says Alpine. It can’t use the Windows kernel: a Linux container makes Linux system calls, and it needs a Linux kernel.
4. **If the nephew ran the same image at home**, with Docker Desktop on Windows or macOS, the same would happen by another route: Docker Desktop runs Linux containers inside a small Linux virtual machine that it manages, because the Windows or macOS kernel isn’t Linux. The kernel that answers is the one of that virtual machine.

The same task, printing labels, runs with the same Alpine files everywhere: what changes from one place to another is which kernel handles it.

> **Source:** that a virtual machine boots a complete operating system with its kernel, that the containers on a machine share its kernel and start in about a second, and that Docker Desktop runs Linux containers in a Linux virtual machine, from the section “Containers versus virtual machines” of [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), by Docker, which is only linked (Apache 2.0, which isn’t one of the licenses this repo allows adapting). That a container runs the user-mode portion of an operating system and a virtual machine a complete system with its kernel, adapted from the rows “Operating system” and “Guest compatibility” of [Containers vs. virtual machines](https://learn.microsoft.com/en-us/virtualization/windowscontainers/about/containers-vs-vm), by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); changes: summary and our own example. That Debian 13 ships kernels from the 6.12 series, from §2.2.10, “Desktops and well known packages,” of the [Debian 13 release notes](https://www.debian.org/releases/trixie/release-notes/whats-new.en.html), which are only linked (GPL 2). That `uname` returns the name and version of the running kernel, from [uname(2)](https://man7.org/linux/man-pages/man2/uname.2.html), and that `/etc/os-release` identifies the operating system, from [os-release(5)](https://man7.org/linux/man-pages/man5/os-release.5.html); the man pages are only linked. The case, the diagram, the table and the outputs (from our own tests) are our own.
