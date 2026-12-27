---
original: 923ee967a9bd
---
# Just enough, and when it isn't enough (8 min)

You already know which limits not to remove. You can go further: also remove what Docker gives and the program doesn't use.

## A container with just enough

| What is asked for | Option | Field in `docker inspect` |
| --- | --- | --- |
| Another account, one that isn't root | `--user 10001:10001` | `User` |
| No capability | `--cap-drop ALL` | `CapDrop` |
| That it doesn't gain privileges later, by running another program | `--security-opt no-new-privileges` | `SecurityOpt` |
| That it can't change the files of its image | `--read-only` | `ReadonlyRootfs` |
| A folder in memory for temporary things | `--tmpfs /tmp:size=64m` | `Tmpfs` |
| A memory cap | `--memory 384m` | `Memory`, in bytes |
| A cap on processes | `--pids-limit 60` | `PidsLimit` |

The system call filter isn't in the table because it already comes in place: it is enough not to turn it off.

You start with nothing and add what the task asks for. The caps come from measuring: the highest use that was seen, with some margin. A cap lower than what the program needs cuts it off.

## What is still shared

Even with just enough, the program makes its requests to the machine's kernel. If that kernel has a flaw, a program prepared to use it can get out of the container. Trimming powers reduces the ways to get there. It doesn't separate the kernel.

A **small virtual machine** (microVM) starts one of its own. The program makes its requests to that kernel, and to reach the machine it also has to break the **hypervisor**, the program that creates virtual machines. It costs something: it takes longer to start and uses more memory.

When is that cost worth it? When you don't trust what is going to run. The OWASP guide names three cases: code that isn't trusted, code from several customers on the same machine, and code written and run by AI agents.

## What no separation fixes

| | Ordinary container | Container with just enough | Small virtual machine |
| --- | --- | --- | --- |
| **Whose kernel it is** | The machine's | The machine's | Its own |
| **With a folder mounted** | It reads it and, if it can be written to, changes it | The same, with its account's permissions | The same, with the permissions it was given |
| **With a key inside** | It can use it and copy it | The same | The same |

The two rows at the bottom say almost the same thing in all three columns. **What you give a program has already crossed the separation.** It didn't have to break anything.

That is why they are two different questions, and both get answered:

1. **How much do I trust this code?** It decides whether a container is enough.
2. **What am I giving it?** Folders, keys and network. It decides what is lost even if the separation holds.

## One to decide

**Fictional case.** An estate agency has two programs. «avisos» (listings) they wrote themselves, it has tests and it reads the folder of listings that are already published. «planillas» (spreadsheets) opens files that anyone sends by email, with an old program nobody updates, and the contracts folder was mounted in it “in case it's needed”.

On paper, without reading on, write down for each one whether a container with just enough will do and what you would take away from it. The check asks about this.

## To take with you

- A container is a process with limits. Some are lost through one option too many, and others because nobody asked for them.
- A finding is written with what comes within reach and which option is changed.
- `ro` stops changes in a folder. It doesn't stop the orders that go through a socket.
- A virtual machine separates the kernel. It doesn't protect what you mount in it or the key you give it.

> **Sources:** when a virtual machine is advisable, what it limits, what it doesn't protect and what it costs, adapted from “Stronger isolation with VM-based containers”, in the [Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); changes: translation, summary and our own table. From the same guide, the options for trimming: rules 2, 3, 4, 7 and 8. The cap on processes, from [docker container run](https://docs.docker.com/reference/cli/docker/container/run/), and that it is best to remove all capabilities except the ones that are needed, from “Linux kernel capabilities” in [Docker Engine security](https://docs.docker.com/engine/security/): in English and linked only. The estate agency and the numbers are invented.
