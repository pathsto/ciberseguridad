---
original: bd0074f949cb
---
# Two permissions for the same file (8 min)

Fictional case. In a candle factory, the program `etiquetas` reads the day’s orders and writes the labels for the boxes. Root starts it every morning. The same machine holds `sueldos.csv`, the payroll, which only root can read. The program never uses it. But if a flaw lets someone choose which file it opens, `sueldos.csv` is within reach.

## The one the owner sets

The permissions in `ls -l` are decided by the file’s **owner**, who can change them with `chmod` at any time. That form is called **discretionary** access control (*DAC*). It looks at which account is asking, not which program. And root barely feels it: it can read and write a file without the owner having allowed it.

## The one the system sets

There is another control, which the owner does not decide. Whoever administers the machine writes a list of what a program may use, and the kernel applies it. That is **mandatory** access control (*MAC*). In Debian it is done by **AppArmor**, which comes already enabled. The list is called a **profile**.

| | Owner’s permissions | AppArmor profile |
| --- | --- | --- |
| Who writes it | The file’s owner | Whoever administers the machine |
| What it depends on | The account | The program |
| What nobody named | The nine letters of each file say it | Denied |
| Does it stop root? | Almost never | Yes, inside that program |

**Both are needed.** The profile does not give permissions: if the owner does not allow it, a profile that names the file is not enough. And if the profile does not name it, the owner’s `chmod` is not enough either.

What about systemd? Its unit can limit a service: which account it runs as and which folders it sees. That holds for what systemd starts with that unit; an AppArmor profile follows the program, whether systemd, `cron` or a person starts it.

## A profile, line by line

```text
abi <abi/4.0>,
include <tunables/global>

profile etiquetas /opt/velas/etiquetas.py {
  include <abstractions/base>
  include <abstractions/python>

  /opt/velas/etiquetas.py r,
  /srv/velas/pedidos/ r,
  /srv/velas/pedidos/*.csv r,
  /srv/velas/etiquetas/hoy.txt w,
}
```

- `abi <abi/4.0>` says which version of the rules it was written for. `tunables/global` brings variables used by the files that follow.
- `profile etiquetas` is the name. The path next to it is that of the program it applies to.
- An **abstraction** is a group of rules already written. `base` brings what almost every program needs to start, such as the libraries; `python`, what Python uses.
- The others are **file rules**: a path, the permission letters and a **comma at the end**. `r` is read and `w` is write, create and delete.
- A path ending in `/` is the folder itself: it is needed to see what is inside.
- `*` stands for any text without crossing a slash: `pedidos/*.csv` does not reach `pedidos/2025/enero.csv`. `**` does cross.

What is not on the list is denied. You don’t have to name `sueldos.csv` to close it.

## The case, solved

`etiquetas.py` runs as root:

| Request | Owner? | Profile? | Result |
| --- | --- | --- | --- |
| Read `pedidos/lunes.csv` | Yes | Yes, through `*.csv` | It opens it |
| Read `sueldos.csv` | Yes, it is root | Not there | `Permission denied` |
| Change `pedidos/lunes.csv` | Yes, it is root | It only has `r` | `Permission denied` |

From a terminal, root runs `cat` on `sueldos.csv` and reads it: `cat` is another program, and this profile does not limit it.

> **Source:** adapted from [The Debian Administrator’s Handbook, §14.4](https://debian-handbook.info/browse/en-US/stable/sect.apparmor.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary, comparison and our own examples. The form of the rules and the asterisks, from [apparmor.d(5)](https://manpages.debian.org/trixie/apparmor/apparmor.d.5.en.html); that the kernel adds this control to ordinary permissions, called DAC, from [AppArmor](https://docs.kernel.org/admin-guide/LSM/apparmor.html), in the Linux documentation; what a unit does, from [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html). These three are only linked.
