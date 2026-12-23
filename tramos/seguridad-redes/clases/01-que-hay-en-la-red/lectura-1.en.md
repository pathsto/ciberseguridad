---
original: 1b64a7c5dd8e
---
# Who can reach each service

## The list everything else comes from

Fictional case. A bird ringing station has a server, `fichas` (records), with the data on every bird. Vera looks after it. When someone asks “is it protected?”, the first useful answer isn’t a rule or a program. It’s a list with four facts per line:

| Host | Service | Who uses it | Owner |
| --- | --- | --- | --- |
| `fichas` | the lookup page | the four people who ring birds | Vera |

That is an **inventory**. A **service** is a program that waits for requests from others. The **owner** is whoever decides whether something stays, changes or gets turned off; it may not be the person who uses it.

Without the list you can’t protect anything properly: nobody updates a host that isn’t on it or checks a program they don’t know they have. The list starts by asking each host what it is waiting for.

## Asking a host

On Linux you use `ss`, which shows **sockets**: the points through which programs send and receive. On `fichas`, Vera types:

```sh
sudo ss -ltunp
```

That’s five options together:

| Option | What it asks for |
| --- | --- |
| `-l` | Only the sockets that are listening, that is, the ones that wait. Without it, `ss` leaves them out |
| `-t` | The TCP ones |
| `-u` | The UDP ones |
| `-n` | Ports as numbers: `22`, not `ssh` |
| `-p` | Which program uses each socket |

The `sudo` is there because of `-p`. A regular user sees the same ports, but the program column is empty for the ones that belong to another user. An empty cell means “it didn’t show me”, not “there is no program”.

## A solved case

A made-up listing, in the format `ss` uses on Debian 13. I took out the queue columns:

```text
Netid State  Local Address:Port Peer Address:Port Process
tcp   LISTEN       0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=690,fd=6))
tcp   LISTEN     127.0.0.1:5432      0.0.0.0:*    users:(("postgres",pid=845,fd=6))
tcp   LISTEN  192.168.50.10:873      0.0.0.0:*    users:(("rsync",pid=790,fd=5))
tcp   LISTEN             *:80              *:*    users:(("apache2",pid=812,fd=4))
tcp   LISTEN          [::]:22           [::]:*    users:(("sshd",pid=690,fd=7))
```

The column that decides is `Local Address`: **at which address** the program waits. The port says which door to knock on; the address, from where you can get to that door.

- **`127.0.0.1:5432`** is the address each machine uses to talk to itself (*loopback*). Only programs on `fichas` itself can get there. In IPv6 it’s `[::1]`.
- **`0.0.0.0:22`** means “any IPv4 address this machine has”. It can be reached from outside. **`[::]:22`** is the same with IPv6.
- **`*:80`** is a single socket that accepts IPv6 and also IPv4. It can be reached from outside over both.
- **`192.168.50.10:873`** is the address of `fichas` on its network. It isn’t “all of them”, but it can be reached from outside just the same: any host that can get to that address can try.

So the inventory has four services, not five: `sshd` listens at two addresses and is the same service. Three can be reached from the **network**. One, `postgres`, is **local**.

What about `Peer Address`? It says who the socket is talking to. For one that is waiting there’s nobody yet, and an asterisk appears as the port. It isn’t a permission.

## What this listing doesn’t say

- **Whether anyone uses it.** A program can wait for years without anyone talking to it.
- **Whether something stops it on the way.** A filter on the host or on the router can cut off the request first. `ss` shows that the program is waiting, not that the request arrives.
- **What’s on the other hosts.** Each machine reports its own, at that moment.

> **Source:** the options, and that without `-l` listening sockets don’t appear, from [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html), in English. What `0.0.0.0` and `127.0.0.1` are, from [ip(7)](https://man7.org/linux/man-pages/man7/ip.7.html). The manual doesn’t explain the `*` or the empty column. The first can be read in the [code of `ss`](https://github.com/iproute2/iproute2/blob/v6.15.0/misc/ss.c); the second was checked on Debian 13 while preparing the class. These are links only. The case, the listing and the tables are our own.
