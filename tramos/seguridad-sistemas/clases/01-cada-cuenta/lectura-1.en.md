---
original: 1e8929bdd32d
---
# An account is a line, and someone answers for it

## Two lists that don't match

Fictional case. Vivero Quintral, a plant nursery, keeps its watering shifts on a machine running Debian. Irupé, who runs the place, has a list of who uses the machine and what for. The machine has its own. Nobody has compared them in two years.

An **account** is a name with a number, the **UID**. The kernel decides permissions with the number; the name is for people. The fact that an account exists doesn't say anyone needs it: it may belong to someone who works there, to someone who has already left or to a program nobody uses any more.

That's why each account needs two facts the system doesn't store: an **owner**, the person who answers for it, and a **reason**, what it exists for today. The guide from the French cybersecurity agency (ANSSI) asks for the same from the other side: accounts that aren't used are removed (R30), and each service has its own, just for itself (R35).

## Reading the line

`getent passwd` shows the accounts the system knows, one per line. With a name, it shows just one. **Sample listing**, put together for the case:

```text
$ getent passwd rocio
rocio:x:1004:1004:Rocío Vidal:/home/rocio:/bin/bash
```

There are seven fields separated by colons:

| Field | In the example | What it is |
| --- | --- | --- |
| 1 | `rocio` | The name |
| 2 | `x` | The password isn't here: it's in `/etc/shadow`, which only root reads |
| 3 and 4 | `1004` | The UID and the primary group |
| 5 | `Rocío Vidal` | A comment, almost always the full name |
| 6 | `/home/rocio` | Its folder |
| 7 | `/bin/bash` | The program that opens on signing in, the **shell** |

The UID hints at what kind of account it is. On Debian, 0 to 99 are fixed and come with the system; 100 to 999 are created by packages for their services, and people's accounts start at 1000. It's a custom, not a control: whoever administers the machine can choose another number.

A common mistake comes from there: showing only UIDs from 1000 up and calling the review done. The accounts of your own services are left out, and those are the ones fewest people look at.

## A worked case

The nursery has another machine, the one for the scale. Its list and its accounts:

| On the list | Person responsible | Reason |
| --- | --- | --- |
| `rocio` | Rocío Vidal | Weighs the orders |
| `balanza` | Rocío Vidal | Runs the program that reads the scale |
| `lautaro` | Lautaro Gil | Weighs on Saturdays, since this month |

```text
rocio:x:1004:1004:Rocío Vidal:/home/rocio:/bin/bash
balanza:x:997:997::/nonexistent:/usr/sbin/nologin
invitado:x:1005:1005:Invitado:/home/invitado:/bin/bash
```

You go through it in both directions:

1. **From the list to the machine.** `rocio` and `balanza` are there. `lautaro` isn't: it's **missing**. Today Lautaro weighs with someone else's account, or doesn't weigh at all. It's worth asking.
2. **From the machine to the list.** `invitado` isn't listed: it's **extra**. With the filter from 1000 up, `balanza` wouldn't have shown.
3. **For each one, who answers.** If `balanza` had no name next to it, it would have **nobody responsible**: no one could say whether it's still needed.

“Extra” doesn't mean “delete it now”. It means there's no reason in force. Before touching it you have to know whether anyone gets in with it, and this line doesn't show that. That's what comes next.

> **Source:** the fields of `/etc/passwd` and `getent`, adapted from §8.4 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.user-group-databases.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/); changes: summary, table and an example of our own. R30 and R35, from §6.2 of [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), by ANSSI, [Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); changes: summary. The UID ranges, from §9.2.2 of the [Debian Policy Manual](https://www.debian.org/doc/debian-policy/ch-opersys.html#uid-and-gid-classes), which is only linked. The case is our own.
