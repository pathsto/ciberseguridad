---
original: bc0374f4edb0
---
# An account of its own and a single permission

## What it does and what it could do

The unit file for `turnos` has no `User=` line. So it runs as **root**. The program reads a schedule and notes down each request, nothing else. But permissions belong to the process, not to the intention: if a flaw in the program lets someone choose which file to open, that someone chooses with root's permissions.

Before limiting it, you write down what it needs, by looking at the program:

| What `turnos` needs | What for |
| --- | --- |
| To read `/srv/vivero-quintral/planillas` | The week's schedule |
| To write in `/var/lib/turnos` | Noting down each request |
| To open port 80 | So the address has no number at the end |

Everything that isn't in the table is extra.

## The account

`User=turnos` makes the program run as that account, which has to be created first. It's a system account, with no home folder and no terminal, because nobody is going to log in with it. From there on, the usual permissions apply: `turnos` can't read `/etc/shadow` or write in `/etc`.

It has to be **its own**. If two services share an account, for example `nobody`, whatever one can read or write because it's that account, the other can too. ANSSI asks for this in R35: one account per service, dedicated only to it.

systemd can also create it for you. With `DynamicUser=yes` it makes one up when the service starts and releases it when it stops. It works well when the service keeps everything in the folder systemd gives it. It also turns on several of this class's restrictions at once. Here you'll use a fixed account, to see what each one does separately.

## What stops working

With the new account, `turnos` loses two things it does need.

**The folder.** `/var/lib/turnos` belongs to root. `StateDirectory=turnos` creates it if it's missing and hands it over to the service's account, with whatever is inside.

**The port.** On Linux, opening a port below 1024 takes a special permission. root has it because it has them all. That power is divided into parts, the **capabilities**, and each one can be given on its own. The one for low ports is `CAP_NET_BIND_SERVICE`. Two directives name it and do different things:

| Directive | What it does | What it doesn't do |
| --- | --- | --- |
| `AmbientCapabilities=` | **Gives** that capability to a process that isn't root | It doesn't limit anything |
| `CapabilityBoundingSet=` | Sets a **ceiling**: the service can't have any that's off the list | It doesn't give anything |

The common mistake is writing only the second one, because it names the capability that's needed. With that, the service still can't open the port: a ceiling isn't a permission.

If the program used 8080, it wouldn't need any.

## So it can't climb back up

One way is left. Some programs, such as `su`, have the **setuid** bit: they start with the permissions of their owner, which is root, whoever runs them. A `turnos` process can start one. `NoNewPrivileges=yes` cuts that off: neither the process nor the ones it starts gain new permissions by running another program.

## So far

```ini
[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
StateDirectory=turnos
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py
```

**You complete it.** Fictional case. At an aquarium, a service reads `/srv/acuario/sensores` and shows the temperature on port 8443. It doesn't save anything. Someone copies the lines above and changes the names. Two are extra and can be deleted: ______ and ______. The reason for each is ______. And `CapabilityBoundingSet=` can be left ______.

> **Source:** R35, from §6.2 of [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), by ANSSI, [Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); changes: summary. `DynamicUser`, `StateDirectory`, `AmbientCapabilities`, `CapabilityBoundingSet` and `NoNewPrivileges`, from [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html); what `CAP_NET_BIND_SERVICE` allows, from [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html). The man pages are only linked. The cases and the tables are our own.
