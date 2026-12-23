---
original: 84e4616bbddf
---
# Watch first, then stop (9 min)

A profile written from memory almost never comes out complete the first time. If something is missing, the program stops working. That is why a profile has two modes.

| Mode | What is not on the list | In the log |
| --- | --- | --- |
| **complain** | Goes through | `apparmor="ALLOWED"` |
| **enforce** | Is denied | `apparmor="DENIED"` |

If you say nothing, a profile is in enforce. For complain you add `flags=(complain)` before the brace:

```text
profile etiquetas /opt/velas/etiquetas.py flags=(complain) {
```

The file is kept in `/etc/apparmor.d/`, from where it is loaded every time the machine starts. After changing it you have to load it again:

```sh
sudo apparmor_parser -r /etc/apparmor.d/etiquetas
```

`-r` replaces the one that was already there. `sudo aa-status` shows which profiles are in the kernel and in which mode.

**Complain does not protect.** It writes things down and lets them through. It is for a short test, not a place to stay. The guide from the French cybersecurity agency (ANSSI) asks in R45 that, where AppArmor is used, profiles be in enforce.

## Reading a line

What a profile stops, or would have stopped, ends up in the kernel log, which you can see with `sudo dmesg`:

```text
apparmor="ALLOWED" operation="open" class="file" profile="etiquetas" name="/etc/velas/marcas.csv"
comm="etiquetas.py" requested_mask="r" denied_mask="r" fsuid=0 ouid=0
```

It is an example written for the class. Four facts come out of it: the mode, the profile, the path (`name`) and what was missing (`denied_mask`). `fsuid` is the account that asked and `ouid`, the file’s owner: 0 is root. In `denied_mask` you will see letters that are not written in a profile: `c` is create and `d` is delete. Both are requested with `w`.

## Asking for it does not mean needing it

The log shows what the program **did**. Whether it needs it is another question. There are tools, such as `aa-logprof`, that propose one rule per line; whoever accepts everything writes a profile that also allows what is left over.

For each line, two questions:

1. Which part of its task stops working without this?
2. If it is needed, what is the smallest rule that is enough?

If the first one has no answer, you don’t add it. In enforce, that access is going to fail, and you have to test that the program carries on with its work.

You can leave it written as `deny /path r,`. A `deny` rule wins over any other that allows the same thing, leaves no line in the log and **stops in complain too**.

## Silence misleads

No more lines appearing does not prove that the profile is complete:

- **Only what ran is written down.** If the program does something different on Mondays and you tested on a Tuesday, it is missing.
- **The kernel cuts off.** Without another program collecting the messages, it writes up to ten of this kind every five seconds and discards the rest. A single file can leave three identical lines.

That is why you work in rounds: run, add what is needed, load and run again, until only what you decided not to allow is left.

**Fill it in yourself.** `etiquetas` left these three lines in complain. The task is to read the orders and write `hoy.txt`, with the name of each brand:

| `name` | `denied_mask` | Add it? | Reason |
| --- | --- | --- | --- |
| `/etc/velas/marcas.csv` | `r` | Yes: `/etc/velas/marcas.csv r,` | Without it the labels come out without a brand |
| `/srv/velas/etiquetas/ayer.txt` | `d` | ______ | It deletes the previous day’s label, and nobody else cleans that folder |
| `/srv/velas/sueldos.csv` | `r` | ______ | ______ |

**To compare, once you have filled it in:** `ayer.txt` yes, with `/srv/velas/etiquetas/ayer.txt w,`: deleting is requested with `w` and is part of the task. `sueldos.csv` no: no label uses it. In enforce you have to test that `hoy.txt` still comes out.

> **Source:** the modes, what `deny` does and the message limit, from [apparmor(7)](https://manpages.debian.org/trixie/apparmor/apparmor.7.en.html); loading, from [apparmor_parser(8)](https://manpages.debian.org/trixie/apparmor/apparmor_parser.8.en.html). Only linked. R45, from §6.3.2 of [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), by ANSSI, [Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); changes: summary. `aa-logprof`, from [The Debian Administrator’s Handbook, §14.4.3](https://debian-handbook.info/browse/en-US/stable/sect.apparmor.html), CC BY-SA 3.0, summarised. The ten messages every five seconds, the three lines per file and `c` being covered by `w` come from our own tests with the Debian 13 tools. The case is our own.
