---
original: dc7706cceda2
---
# Seven limits and how they are lost (8 min)

A **container** is a process on the machine with a separate view: it sees its own files, its own processes and its own network. It doesn't bring a complete system. The **kernel**, the central part of the operating system, is the machine's own.

So what separates it from the rest isn't a wall. It is a set of limits that the kernel applies because someone asked for them. **Docker**, the program that launches containers, asks for several without being told. And it also does what it is ordered to do, even if the order removes one.

## The limits

Each container keeps a record of how it was launched. `docker inspect` shows it in JSON, and these are the names of its fields:

| Limit | It is lost when | Field |
| --- | --- | --- |
| **The account.** The program isn't root, the account that manages everything | Nobody chooses another: by default it is root | `User` empty, `0` or `root` |
| **The files.** It sees those of its image, the package it comes from | A system folder is mounted in it, such as `/etc` | `Binds` |
| **The orders.** It can't ask Docker for anything | Docker's socket is mounted in it | `Binds` |
| **The network.** It has its own | It uses the machine's | `NetworkMode` set to `host` |
| **The powers.** Even as root, it has only a part | One part is added, or it is given all of them | `CapAdd`, `Privileged` |
| **The system calls.** A filter stops the most delicate ones | The filter is turned off | `SecurityOpt` with `seccomp=unconfined` |
| **The memory.** It can have a cap | Nobody sets one | `Memory` at 0 |

Root's powers are split into pieces called **capabilities**: one is for changing the network, another for changing the time. A **system call** is a request from a program to the kernel. The filter for those calls is called **seccomp**.

Look at the second column another way. There are limits that are lost **by writing something extra**, such as `host`. And there are two that are lost **by writing nothing**: the account and the memory. Anyone who only looks for strange options doesn't see those two.

## A worked case

**Fictional case.** A bakery runs «pedidos» (orders), a program that reads the orders and puts together a list. Whoever launched it typed:

```sh
docker run --name pedidos --network host -v /srv/panaderia/pedidos:/pedidos:ro panaderia/pedidos:3
```

| Part | What it does |
| --- | --- |
| `docker run` | Launches a container |
| `--name pedidos` | Gives it a name |
| `--network host` | Gives it the machine's network |
| `-v SOURCE:DESTINATION:ro` | **Mounts** a folder of the machine inside the container. `ro` is read-only |
| `panaderia/pedidos:3` | The image it comes from |

This is what was recorded. These are some of the fields:

```json
{
  "Name": "pedidos",
  "User": "",
  "Binds": ["/srv/panaderia/pedidos:/pedidos:ro"],
  "NetworkMode": "host",
  "Privileged": false,
  "CapAdd": [],
  "SecurityOpt": [],
  "Memory": 0
}
```

It is read field by field:

1. **`User` is empty.** It runs as root. Another account has to be chosen, with `--user`.
2. **`Binds`** mounts a folder of its own, not a system one, and read-only. It is what the program needs.
3. **`NetworkMode` is `host`.** It reaches everything that listens on the machine, including what is meant to be used only from there. That option has to be removed.
4. **`Privileged` and `CapAdd`** don't add powers.
5. **`SecurityOpt` is empty.** That's fine: Docker applies its filter if nobody turns it off.
6. **`Memory` is 0.** There is no cap. If the program fails and keeps asking for memory, it can leave the others without any. It is set with `--memory`.

That makes three limits lost, and only one stands out in the command. The other two are what is missing.

Notice too what this does **not** say. It doesn't say that anyone has taken advantage of anything. It says what comes within reach if the program fails or if someone takes it over.

Before the check, cover the table and name from memory the two limits that are lost without writing anything.

> **Sources**, in English and linked only: which limits Docker sets, from [Docker Engine security](https://docs.docker.com/engine/security/); that by default the account is root and the options of `docker run`, from [Running containers](https://docs.docker.com/engine/containers/run/); that by default there are no caps, from [Resource constraints](https://docs.docker.com/engine/containers/resource_constraints/); the filter that comes in place, from [Seccomp security profiles for Docker](https://docs.docker.com/engine/security/seccomp/). They are Docker's. The bakery, the tables and the explanation are our own.
