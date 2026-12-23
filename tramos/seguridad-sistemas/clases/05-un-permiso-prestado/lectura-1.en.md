---
original: 000047eb1ad2
---
# A rule says who, where, as whom and what

## The request and the permission

Fictional case. At Vivero Quintral, a plant nursery, Teo enters the week's watering notices. The `turnos` service shows them on a page, and it reads the file only when it starts. Teo needs two things: to correct that file and to restart that service. Today he asks Irupé, who runs the place, for both. Someone suggests giving Teo root's password. With it he'd do his task, and any other one too.

`sudo` lets you lend a part. The person types `sudo` and a command; `sudo` looks for a rule that allows it, asks for **the person's** password, not root's, and runs the command with another account. It also records who asked. The rules are written by whoever administers the machine, in `/etc/sudoers` or in small files inside `/etc/sudoers.d`.

## Reading a rule

Another machine at the nursery runs the scale. Irupé can restart its service with this rule:

```text
irupe ALL=(root) /usr/bin/systemctl restart balanza.service
```

| Part | In the example | What it says |
| --- | --- | --- |
| Who | `irupe` | The account that asks. With `%` in front it would be a group |
| Where | `ALL` | On which machines it applies. Useful when several share the file |
| As whom | `(root)` | Which account the command runs with. If it's missing, it's root |
| What | `/usr/bin/systemctl restart balanza.service` | The command, with its full path, and its arguments |

Debian comes with another rule for the `sudo` group, which you've already used to administer your machine:

```text
%sudo ALL=(ALL:ALL) ALL
```

It's the same four parts: anyone in the `sudo` group, on any machine, as any account and any group, any command. `ALL` isn't a decorative word: it's the entire permission.

## A worked case: the arguments

What changes if Irupé's rule ends earlier? There are three forms:

| The rule ends in | What it lets through |
| --- | --- |
| `/usr/bin/systemctl restart balanza.service` | That command with those arguments, and no others |
| `/usr/bin/systemctl ""` | `systemctl` alone, with no arguments |
| `/usr/bin/systemctl` | `systemctl` with **any** argument |

The third looks like the shortest and most cautious. It's the widest: it allows restarting the scale and also stopping any service or shutting down the machine. sudo refuses commands that no rule names. But if the rule names a command and says nothing about its arguments, the arguments are left open.

The first one has a cost. `sudo` compares what the person typed with what the rule says, without knowing what it means. For `systemctl`, `balanza` and `balanza.service` are the same service. For this rule they aren't: `sudo systemctl restart balanza` is refused. Whoever gets the permission has to know how to type it.

The guide from the French cybersecurity agency (ANSSI) asks for it like this: arguments are written strictly (R43), and the target account is, whenever possible, one without privileges (R40). Restarting a system service calls for root. Correcting a file that belongs to the `turnos` account doesn't.

## Before installing it

A typing mistake in these rules can leave someone without the permission they need, including whoever administers the machine. That's why they're reviewed first with `visudo`, which with `-c` only checks and with `-f` takes the file:

```text
$ sudo visudo -cf regla-balanza
regla-balanza: parsed OK
```

`parsed OK` means it's **well written**. It doesn't say whether it's wise: `teo ALL=(ALL:ALL) ALL` also gives `parsed OK`. What the rule lets through is checked in another way, and that comes next.

> **Source:** recommendations R40 and R43, from §6.3.1 of [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), by ANSSI, [Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); changes: summary. What sudo is for and the `/etc/sudoers.d` folder, from §8.9.4 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.config-misc.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/); changes: summary. The parts of a rule and the arguments, from [sudoers(5)](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html), and `visudo`, from [visudo(8)](https://manpages.debian.org/trixie/sudo/visudo.8.en.html), which are only linked. The case is our own.
