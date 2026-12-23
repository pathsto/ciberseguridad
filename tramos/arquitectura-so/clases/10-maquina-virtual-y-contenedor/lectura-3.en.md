---
original: 88b008c15a57
---
# The folder that gets mounted

The label program has to read the price list, which is in the virtual machine, in `/srv/ferreteria` from class 9. This block gives you four `docker run` options and three facts, and leaves it to you to decide how to run it.

## Four `docker run` options

| Option | What it does |
| --- | --- |
| `-v <source>:<destination>` | **Mounts** (*bind mount*) a folder of the machine inside the container: what the container reads or writes in `<destination>` is what is in `<source>`, and the changes stay on the machine |
| `-v <source>:<destination>:ro` | The same, but *read-only*: the container can’t change anything there |
| `--user <uid>:<gid>` | Runs the program with that account number and that group number, instead of root |
| `--group-add <gid>` | Adds another group to the program |

## Three facts

- **The kernel compares numbers.** In class 9 you saw that the inode stores the owner and the group; what it stores are numbers. The names come from `/etc/passwd` and `/etc/group`, and each container has those of its image. That’s why, in our own test, `ls -ln` of the mounted folder showed the same numbers inside and outside, and a program with `--user 1001:1001` had no name:

  ```text
  $ ls -ln /srv/ferreteria
  total 16
  drwxrwx--- 2 1000 1003 4096 Dec 19 03:58 pedidos
  drwxr-xr-x 2 1000 1003 4096 Dec 19 03:58 precios
  -rw-rw-r-- 1 1000 1003   24 Dec 19 03:58 stock.txt
  -rw------- 1 1000 1003   26 Dec 19 03:58 sueldos.txt
  $ docker run --rm --network none --user 1001:1001 alpine:3.22 id
  uid=1001 gid=1001 groups=1001
  ```

  (In the test, the folder was at another path on the computer; it’s shown with the virtual machine’s path.) In the virtual machine from class 9, 1000 is `marta`, 1001 is `tomas`, 1002 is `lucia` and 1003 is the `ferreteria` group. Inside Alpine, those numbers have no name, but the kernel treats them the same.
- **Root in the container keeps part of its powers.** Unless told otherwise, Docker runs the program as root and leaves it a list of **capabilities**, the pieces into which Linux divides root’s powers. Among the ones it leaves is `CAP_DAC_OVERRIDE`, which bypasses the read, write and execute permission checks.
- **Using Docker is almost being root.** Docker’s documentation warns about it twice: the `docker` group gives an account root-level privileges, and only trusted accounts should be able to give orders to Docker, because you can run a container that mounts the machine’s `/` folder and modifies it without restrictions.

## A case to decide

Fictional case. The label program only needs to read `precios/lista.txt`. The nephew wants to leave it running like this:

```sh
docker run -d --name etiquetas -v /srv/ferreteria:/datos etiquetas:1.0
```

The `etiquetas:1.0` image doesn’t say which account it runs as, so it runs as root. Marta, who doesn’t get along with the terminal, also asks that Tomás be able to restart the container without calling her. There are three proposals:

1. Leave the command as it is.
2. Mount only what it needs, read-only, and run it with Tomás’s account: `docker run -d --name etiquetas --user 1001:1001 -v /srv/ferreteria/precios:/datos:ro etiquetas:1.0`.
3. Either of the two, and also add Tomás to the `docker` group (`sudo adduser tomas docker`) so he can restart it without `sudo`.

On paper, without reading on, write down:

- with proposal 1, whether the program could read `sueldos.txt` and modify `stock.txt`, and which fact decides it;
- with proposal 2, which files it can read, what happens if it tries to write and which account of the virtual machine applies for each permission;
- what Tomás could do with proposal 3, besides restarting the container;
- how you would check your answer and what those checks wouldn’t prove.

Decide it on your own, without help: the check asks about these points.

## To take away

- A container is a process of the machine: its kernel handles it. The image provides the files and the part of the system that runs in user mode; the kernel doesn’t come in the image. A virtual machine, instead, boots its own kernel.
- Namespaces change what the process sees (its processes, its files, its name, its network); control groups limit what it can spend. That’s why a cap is read in `/sys/fs/cgroup` and not in `nproc` or `free`.
- For the kernel, an account is a number: root in a container is the machine’s 0, unless the accounts are remapped, and what you mount with `-v` is subject to those numbers.
- A virtual machine’s separation is set by the hypervisor; a container’s, by the kernel it shares with the others.

> **Source:** the `-v` and `ro` options, from “Options for --volume” and “Use a read-only bind mount” in [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/); `--user` and `--group-add`, from the sections “User” and “Additional groups” of [Running containers](https://docs.docker.com/engine/containers/run/), and the list of capabilities Docker leaves by default, with `DAC_OVERRIDE`, from the section “Runtime privilege and Linux capabilities” of the same page; that the `docker` group gives root-level privileges, from the warning in “Manage Docker as a non-root user” in [Linux post-installation steps for Docker Engine](https://docs.docker.com/engine/install/linux-postinstall/); that only trusted accounts should control Docker and that a container can mount `/`, from “Docker daemon attack surface” in [Docker Engine security](https://docs.docker.com/engine/security/). Docker’s documentation is only linked (Apache 2.0). What capabilities are and what `CAP_DAC_OVERRIDE` bypasses, from [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html), section “Capabilities list,” which is only linked. The separation of each, from “Containers versus virtual machines” in [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), by Docker. The case, the `etiquetas:1.0` image and the proposals are our own and fictional; the outputs come from our own tests.
