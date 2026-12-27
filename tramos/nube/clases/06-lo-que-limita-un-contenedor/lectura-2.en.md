---
original: add496a59837
---
# What comes within reach (8 min)

Saying “a limit is missing” isn't enough to decide. You have to say **what comes within reach** and **which option is changed**. Not all options weigh the same.

## A worked case: the read-only socket

**Docker's socket** is `/var/run/docker.sock`. It looks like a file, and it is a connection point: programs connect there to give Docker orders.

**Fictional case.** A gym has «tablero» (dashboard), a program that shows which containers are running. The socket was mounted in it like this: `/var/run/docker.sock:/var/run/docker.sock:ro`. They say: “It can only look, because it ends in `ro`”.

1. **What `ro` stops.** Changing the file: deleting it, or changing its permissions.
2. **What it doesn't stop.** Connecting and sending a request. A request doesn't write to the file: it goes through it, the way a call goes through a phone screwed to the table.
3. **Who carries out the order.** Docker, which usually runs as root, outside the container. The limits on «tablero» don't reach it.
4. **What comes within reach.** The whole machine. Docker can be asked for another container, with any option.
5. **What is changed.** The mount is removed. If «tablero» needs the list, a program on the machine writes it to a file every minute, and that file is what gets mounted read-only.

The conclusion about `ro` is different for an ordinary folder: there, reading or writing files is all that can be done, and `ro` takes away half.

## The other options

- **Privileged mode.** It gives all the capabilities, turns off the filter and gives access to the machine's devices, such as the disks. Docker says it plainly: such a container isn't securely isolated. It was almost always asked for because of one single thing. That thing is given: for example, one device, with `--device`.
- **The machine's network.** Some programs listen on `127.0.0.1`, the address that can only be reached from the same machine, and so they don't ask for a password. With `host`, the container counts as the same machine.
- **The filter turned off.** On its own it doesn't open any file. It allows asking more things of the kernel, which is the one everybody shares. If the kernel has a flaw, there are more ways to get to it. Docker's stops some 44 calls out of more than 300.
- **No memory cap.** It doesn't show anyone's data. It can stop the machine's other programs.
- **A system folder.** `/etc` holds the configuration and the accounts. If it can be written to, who gets in can be changed. NIST names it among its examples of locations that control the system. Read-only lowers the risk, and it still shows how the machine is set up.

**Options combine.** A system folder with another account allows reading some things. With root, it allows changing them: to the kernel, the container's root is the machine's own, unless Docker is configured to separate them.

## One to complete

**Fictional case.** At a radio station, «hora» (time) shows the time on a screen. It was launched as root and with `--cap-add SYS_TIME`, the capability that allows changing the clock. Docker's documentation makes clear that the date and the time aren't separated per container.

Complete on your sheet:

- If the program changes the time, it changes it for…
- To show the time, `SYS_TIME`…, because reading the clock…
- The option that is changed is… And also…

To compare: it changes it for the whole machine, and that confuses logs and expiry dates. It isn't needed: reading the time doesn't ask for any power. `--cap-add` is removed, and another account is chosen as well.

> **Sources:** that the read-only socket still accepts orders, adapted from rule 1 of the [Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); changes: translation, summary and our own example. The system folders, from §3.4.3 of [SP 800-190](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf), by NIST, public domain in the United States. In English and linked only, from Docker: privileged mode, from [docker container run](https://docs.docker.com/reference/cli/docker/container/run/); the network, from [Host network driver](https://docs.docker.com/engine/network/drivers/host/); the filter and the time, from [Seccomp security profiles for Docker](https://docs.docker.com/engine/security/seccomp/). The cases are our own.
