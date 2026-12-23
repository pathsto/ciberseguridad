---
original: 54f044bd8e5d
---
# What isn’t needed gets turned off

## Three questions per service

With the list of services done, each one goes through three questions, in this order:

1. **Who uses it?** You answer with tasks, not with the program’s name: “the copy every night”, “the month-end report”.
2. **If nobody uses it, what does its owner say?** If it isn’t on the task list, it may be unnecessary or the list may be incomplete.
3. **If it’s needed, who has to reach it?** Only here do you think about a rule.

The second question guards against an expensive mistake. A list made by watching for a week doesn’t show what happens once a month. That’s why you collect tasks by asking about a whole year, and before turning something off you ask whoever decides.

## Why turning off comes before the rule

Fictional case. `*:9090` turned up on `fichas`: a test dashboard. Vera confirms having installed it to compare programs, and that nobody needs it. Someone suggests: “Block it at the router and that’s that”.

The router sees what crosses from one network to another. Two hosts on the **same** subnet talk to each other without going through it. With that rule, the dashboard is still waiting for `camara-1`, for `camara-2` and for anyone who plugs in there. It’s also still a program someone has to update.

Turned off, on the other hand, it serves nobody, wherever they come from. And there isn’t one more rule to maintain.

NIST’s server guide says it in more detail: remove the services that aren’t required and, if they can’t be removed, disable them. Each service is another possible way in for an attacker. It prefers removing to disabling, because something disabled can be turned back on by mistake.

What if you can’t get hold of its owner and it worries you? A temporary rule helps in the meantime, with a date to review it. It doesn’t replace the answer.

## How to turn it off, and how to check

On a Debian system with systemd, the program that starts and stops services, the one for the fictional dashboard (`tablero`) would be turned off like this:

```sh
sudo systemctl disable --now tablero
sudo ss -ltunp
```

`disable` stops it from starting by itself next time, and `--now` also stops it now. To go back: `sudo systemctl enable --now tablero`. Write that command down **before** turning it off.

The second command is the check. It isn’t enough for the first one to finish without complaining: sometimes another part of the system starts the service again. What you look at is that `ss`, **on that host**, no longer shows the port. After a while with no complaints, you uninstall it.

## Reading a connection attempt

From another host you can try a TCP port with `nc`:

```sh
nc -nvz -w 3 192.168.50.10 9090
```

`-n` is don’t look up names, `-v` say what’s happening, `-z` connect without sending data and `-w 3` wait up to three seconds. There are three endings:

| It says | What happened | What it doesn’t prove |
| --- | --- | --- |
| `succeeded!` | The connection opened | That anyone uses it |
| `Connection refused` | A refusal came back: most often, nobody is listening at that address | That the service doesn’t exist: it may be waiting only at `127.0.0.1` |
| `timed out` | Nothing came back in time | That it’s turned off: a filter that drops looks the same |

You only try this on your own hosts or with written permission.

## You decide

Fictional case. These are left on `fichas`, after talking to Vera:

- `127.0.0.1:631`, the print queue. There is no printer.
- `192.168.50.10:873`, the copy. Another host uses it, once a month.
- `*:9090`, the dashboard. Nobody.

Before the check, write what you’d do with each one and which goes first. Then compare: 9090 goes first, because it isn’t needed and can be reached from the network. 631 isn’t needed either and goes later: it’s local. 873 stays, because it has a task; what comes next is limiting who gets there.

## To take away

- An inventory gives host, service, who uses it and owner. Nobody looks after what isn’t there.
- The address where a program listens says from where it can be reached; it doesn’t say whether anyone uses it.
- You find a host missing from the plan by crossing sources, and you compare by MAC. Its name doesn’t prove what it is.
- What isn’t needed gets turned off, with its owner’s agreement and a look at `ss` afterwards. The rule is for what stays.

> **Source:** removing or disabling what isn’t needed, why, and the order of preference, from §4.2.1 of the guide [SP 800-123](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-123.pdf), by Karen Scarfone, Wayne Jansen and Miles Tracy, from NIST, public domain, paraphrased. `disable`, `--now` and the warning that another unit can activate a service again, from [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html). The options of `nc`, from [nc_openbsd(1)](https://manpages.debian.org/trixie/netcat-openbsd/nc_openbsd.1.en.html). Both manuals, links only. The three messages are the ones `nc` gave on Debian 13. The case and the tables are our own.
