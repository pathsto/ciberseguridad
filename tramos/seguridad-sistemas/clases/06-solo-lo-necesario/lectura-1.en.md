---
original: a4f68e94b74c
---
# Is this service needed?

## What nobody switched off

Fictional case. Vivero Quintral, a plant nursery, has a machine with Debian 13. Irupé, who runs the place, opens a page there with the watering schedule. On the same machine runs a program that used to send labels to a printer. The printer was returned in August. The program is still on, because nobody remembered it was there.

A **service** is a program that runs in the background, without a terminal. In Debian they're started and stopped by systemd, which reads in a text file, the **unit file**, which program to run and how. A service that's on is code running, with some account's permissions and sometimes with a port accepting connections. If that code has a flaw, it's just as good for getting in even if the service is no longer any use to anyone.

That's why the first question isn't how to protect it, but whether it's needed. The guide from the French cybersecurity agency (ANSSI) asks for it like this in R62: uninstall the services nobody can justify or, if that's not possible, disable them.

## Three ways of looking

Each command answers one question and says nothing about the others:

| Question | Command | What it doesn't say |
| --- | --- | --- |
| What's running now | `systemctl list-units --type=service --state=running` | Whether it'll come back after a restart |
| What starts with the machine | `systemctl list-unit-files --type=service --state=enabled` | Whether it's running, and what starts because another unit asks for it |
| Who accepts TCP connections | `sudo ss -ltnp` | Whether anyone uses them |

In `ss`, `-l` keeps the ports waiting for connections, `-t` the TCP ones, `-n` shows numbers and `-p`, the program. With a name in view, `systemctl cat name` shows its unit file:

```ini
[Unit]
Description=Etiquetas de Vivero Quintral

[Service]
User=nobody
ExecStart=/usr/bin/python3 /opt/vivero-quintral/etiquetas.py

[Install]
WantedBy=multi-user.target
```

`Description` is a sentence for people; this one says “Vivero Quintral labels”. `User` says which account it runs as. `ExecStart`, which program. `WantedBy=multi-user.target` means that, if it's enabled, it starts with the machine.

## A worked case: the dashboard

Fictional case. On another of the nursery's machines, the one by the scale, `tablero.service` turns up. Nobody present knows what it is. It's settled in order:

1. **What it is.** `systemctl cat tablero` shows an in-house program that publishes the day's sales on port 8088.
2. **Who answers for it.** Rocío, who keeps the sales, says a spreadsheet replaced it in March.
3. **What uses it.** `journalctl -u tablero` shows the service's log: the last request is from March. `systemctl list-dependencies --reverse tablero` shows which other units ask for it: none, apart from the machine starting up.
4. **Switch it off.** `sudo systemctl disable --now tablero`.
5. **Check it.** `systemctl is-active tablero` says `inactive`, `systemctl is-enabled tablero` says `disabled`, and 8088 is no longer listed in `ss`.
6. **Write it down**, with the way back: `sudo systemctl enable --now tablero`. If nobody asks for it in a few weeks, it's uninstalled.

Step 3 isn't enough on its own. A log with no requests shows that the program didn't write any down: maybe it doesn't log them, or someone uses it once a year. That's why it goes together with step 2.

## Two different things: stopping and disabling

- `stop` stops it now. If it was enabled, it comes back next time the machine starts.
- `disable` takes it out of startup. If it's running, it carries on.
- `disable --now` does both.

A disabled service can still start if a person asks for it, or if another unit does. A timer, for example, starts a service at a set time or every so often. `systemctl mask` prevents it in those cases too, until it's undone with `unmask`. It's mostly useful with units that come from a package.

`turnos`, on the other hand, is needed every day. That's where the second question begins: how much we let it do.

> **Source:** R62, from chapter 7 of [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), by ANSSI, [Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); changes: summary. What a unit file is and how it's managed, from §9.1.1 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/unix-services.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.en); changes: summary and our own examples. `stop`, `disable`, `mask` and `list-dependencies`, from [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html), which is only linked. The cases are our own.
