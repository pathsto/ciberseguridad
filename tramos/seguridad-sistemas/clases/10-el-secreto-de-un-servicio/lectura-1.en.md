---
original: 41adec8ce4df
---
# Where a key can be seen

## A program also has to identify itself

Fictional case. On a machine at Vivero Quintral, a plant nursery, the service `turnos` shows the watering schedule and the soil moisture on a page. It asks another program, `humedad`, for the moisture, and that program answers only if the request carries a **key**: a long text, made at random, sent with every request. Whoever has the key can ask as if they were `turnos`. There's no second factor and nobody asking questions. That makes it a **secret**.

Both programs run in the background and are started by **systemd**, which reads in a text file, the **unit file**, which program to run, with which account and within which limits. `turnos` already has its own account and can't write where it has no business. But someone had to give it the key, and took the shortest path:

```ini
[Service]
User=turnos
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_3f…
```

`ExecStart` is the command that starts the program. What comes after the program's name are its **arguments**. It works. The question in this class is who else sees it.

## Five places

The key was written once and ended up in several places. Each one has its own rules about who reads it:

| Place | Why it gets there | Who can read it on Debian, if nobody changed anything |
| --- | --- | --- |
| The process's **arguments** | They're part of its command | Any account, with `ps` |
| The process's **environment** | Someone put it in a variable | The same account and root |
| **Unit file** | It was written in the file | Any account |
| **Log** | The program wrote down too much | root and the groups that read the log, such as `systemd-journal` and `adm` |
| **Git history** | A version with the key was saved | Whoever can read the repository, or has a copy |

The **environment** is a list of variables, `NAME=value`, that each program receives when it starts and passes on to the ones it starts. **Git** keeps the versions of a folder: each saved version is a *commit*, and all of them together are the **history**.

## The environment trap

In the table, the environment looks like a good place: other accounts don't read it. That's why it's the most common fix. But the variable has to be written somewhere, and with systemd it's usually written like this:

```ini
Environment=TURNOS_CLAVE=viv_3f…
```

That line is in the unit file, which anyone reads. And if the file is closed off, another door stays open: systemd tells every account how a service is configured. `systemctl show turnos -p Environment` shows the variable **without opening the file**. Its manual says so plainly: environment variables aren't a place for secrets.

There's a second reason. The environment passes from a program to the ones it starts. If `turnos` called another program, that one would also receive the key, whether it needs it or not.

## A solved case: the lighthouse

Fictional case. In a lighthouse, a service sends the state of the lamp to a control center. The key is in `Environment=`, and the unit file has permissions so that only root reads it. Someone says that's fine. It's checked in order:

1. **Where is it written?** In the unit file. `ls -l` confirms that the other accounts can't open it.
2. **Who else has that piece of data?** systemd, which read the file. With an ordinary account, `systemctl show faro -p Environment` shows the key.
3. **What does that program start?** It calls `gzip` to compress. `gzip` receives it in its environment.
4. **Where was it before?** Someone asks whether the unit file was ever in a repository and whether the program writes down its requests.

The file's permission was right. What was missing was following the data: **the question isn't where I stored it, but where it passes through**.

## Searching without showing it

To search for a key you have to know what it looks like. At the nursery they all start with `viv_`, so searching for that beginning is enough.

You search with the account that worries you, not with yours. `sudo -u visita command` runs a command with the account `visita`. If you search as root, you'll find it everywhere and you won't know who else sees it.

> **Source:** that the environment is exposed by systemd and inherited, from `Environment=` in [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html) and from the introduction to [System and Service Credentials](https://systemd.io/CREDENTIALS/); who reads the log, from [journalctl(1)](https://manpages.debian.org/trixie/systemd/journalctl.1.en.html). These pages are link only. Which account sees each place came from our own test on Debian 13. The cases are our own.
