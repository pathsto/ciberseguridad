---
original: 5f66da933cd1
---
# Solution: a machine you can check again

Your script may be different. What has to match is what it sees and what it admits to not having seen: that’s what `check.sh` tests.

## Part 1

- **Fewer pieces:** there’s less attack surface, and monitoring is easier because there are fewer components to follow.
- **Getting through a barrier** leaves signals, alarms or log messages. They help to detect something suspicious and react, and also to repair, because they give context.
- **`dpkg --verify`’s checksum** is on the same disk, in `/var/lib/dpkg/info`. Whoever gets root can change the file and its checksum too.
- **AIDE’s database** is best kept on read-only media. It protects against whoever got root and could replace it. Your `decidido.json` has the same problem.

## Part 2

These are the rows that were missing. The order doesn’t matter.

```json
{
  "claves": {
    "malvina SHA256:zKEbmuPt+6ynIri/e9EX9e8N6F6/wBRAFNu5hgfwiOw": "sin límites",
    "selva SHA256:c8u/kFiLO9iyPSp1xVHGfPXksELuNLB4wN0YuXWuW4c": "restrict,command=\"/usr/local/bin/ver-agenda\"",
    "dardo SHA256:IIJEO6fxqNISAS5lXoNk6kDlJK0PjQ6+VnP3qPoDBf0": "sin límites"
  },
  "servicios": {
    "copia-agenda.service ActiveState": "inactive",
    "copia-agenda.service NeedDaemonReload": "no",
    "copia-agenda.service NoNewPrivileges": "yes",
    "copia-agenda.service ProtectSystem": "strict",
    "copia-agenda.service UnitFileState": "static",
    "copia-agenda.service User": "agenda",
    "agenda.service ActiveState": "active",
    "agenda.service NeedDaemonReload": "no",
    "agenda.service NoNewPrivileges": "yes",
    "agenda.service ProtectSystem": "strict",
    "agenda.service UnitFileState": "enabled",
    "agenda.service User": "agenda"
  },
  "tareas": {
    "/etc/cron.d/tornavira": "0 6 * * 1 agenda /usr/bin/cp /srv/tornavira/agenda.csv /var/lib/copias-agenda/semana.csv",
    "copia-agenda.timer ActiveState": "active",
    "copia-agenda.timer OnCalendar": "*-*-* 02:30:00",
    "copia-agenda.timer UnitFileState": "enabled"
  },
  "registros": {
    "MaxRetentionSec": "90day",
    "Storage": "persistent",
    "agenda deja registro": "sí"
  }
}
```

- Dardo’s old key does **not** go in: `decisiones.en.md` says a single key per person, and it’s another one.
- Elvio has no row in `claves`. If one appeared, it would come out as `esperado: nada`.
- `copia-agenda.service` is `inactive` almost all the time: it starts, copies and finishes.

## Part 3

As it comes, the script says that four areas couldn’t be checked and finishes with 2. It can’t say “all fine”: it knows nothing about them.

```python
def claves(e):
    visto = {}
    for renglon in e.leer("/etc/passwd").splitlines():
        partes = renglon.split(":")
        nombre, carpeta = partes[0], partes[5]
        texto = e.leer(carpeta + "/.ssh/authorized_keys")
        if texto is None:
            continue
        for clave in renglones(texto):
            limites, huella = partir_clave(clave)
            visto[f"{nombre} {huella}"] = limites or "sin límites"
    return visto


def servicios(e):
    visto = {}
    for nombre in e.listar("/etc/systemd/system"):
        if nombre.endswith(".service"):
            for renglon in e.correr("systemctl", "show", nombre, "-p", PROPIEDADES).splitlines():
                propiedad, valor = renglon.split("=", 1)
                visto[f"{nombre} {propiedad}"] = valor
    return visto


def tareas(e):
    visto = {"/etc/crontab": " | ".join(renglones(e.leer("/etc/crontab")))}
    for carpeta in ("/etc/cron.d", "/var/spool/cron/crontabs"):
        for nombre in e.listar(carpeta):
            ruta = f"{carpeta}/{nombre}"
            visto[ruta] = " | ".join(renglones(e.leer(ruta)))
    for nombre in e.listar("/etc/systemd/system"):
        if nombre.endswith(".timer"):
            horas = [r for r in e.correr("systemctl", "cat", nombre).splitlines() if r.startswith("OnCalendar=")]
            visto[f"{nombre} OnCalendar"] = " | ".join(r.split("=", 1)[1] for r in horas)
            for renglon in e.correr("systemctl", "show", nombre, "-p", "UnitFileState,ActiveState").splitlines():
                propiedad, valor = renglon.split("=", 1)
                visto[f"{nombre} {propiedad}"] = valor
    return visto


def registros(e):
    visto = {"Storage": "sin decir", "MaxRetentionSec": "sin decir"}
    for renglon in renglones(e.correr("systemd-analyze", "cat-config", "systemd/journald.conf")):
        campo, _, valor = renglon.partition("=")
        if campo in visto:
            visto[campo] = valor
    texto = e.correr("journalctl", "-u", "agenda.service", "-n", "1", "-o", "cat")
    visto["agenda deja registro"] = "sí" if texto.strip() else "no"
    return visto
```

- In `claves`, `continue` skips the accounts without a file. It also works without that `if`, because `renglones(None)` gives an empty list.
- The fingerprint goes in the row’s name. If you use only the account, two keys belonging to the same person overwrite each other and you see one.
- In `registros`, each turn replaces the previous value: the last one stays, which is the one systemd uses. If you keep the first, a file added at the end goes unnoticed.
- `journalctl -o cat` without permission shows nothing, gives no warning and finishes fine. That’s why `equipo.py` looks separately at whether the account can read the system’s log and, if not, warns with `NoPude`. The lab’s first version didn’t, and the report said `agenda` left nothing in the log.
- **Catching `NoPude` and carrying on** is the most expensive mistake. The script works, and without permission it says “the same” or “there’s nothing”.

## Part 4

**Without permission** you can’t check accounts (`/etc/shadow`), sudo (`/etc/sudoers`), keys (other accounts’ folders), tasks (each person’s crontab) or logs. Services and versions, you can. The last line says which areas the report says nothing about.

**The difference that was already there** is a second key in Dardo’s account, with the comment `dardo@notebook-anterior` (“previous notebook”). It breaks decision 7. The comment suggests it’s from a computer no longer in use, and doesn’t prove it: anyone can write a comment. You don’t need to know in order to remove it, because what was decided is a single key.

If the baseline had been copied from the machine, that key would have ended up as expected, and no review would have shown it.

**The copy outside** protects you from whoever gets root on that machine and changes the list or the script so that everything comes out the same. It doesn’t protect you from whoever can change the copy too.

## Part 5

Your changes came out at random. This table has every possible one: look for yours.

| Area | What changed | Decision | Does it break it? |
| --- | --- | --- | --- |
| cuentas | Elvio’s account no longer expires | 3 | Yes |
| cuentas | There’s a new account, `soporte` | 4 | Yes |
| cuentas | Malvina’s shell is dash | 1 | No |
| sudo | Dardo’s rule also allows stopping `agenda` | 5 | Yes |
| sudo | Selva is in the `sudo` group | 6 | Yes |
| sudo | Dardo’s same rule, in a file with another name | 5 | No |
| claves | Malvina has one more key | 7 | Yes |
| claves | Selva’s key lost its limits | 8 | Yes |
| claves | Dardo has one more key in `authorized_keys2` | 7 | Yes, and the script doesn’t see it |
| servicios | `agenda` runs as root because of an added file | 9 | Yes |
| servicios | There’s an extra service, `avisos` | 10 | Yes |
| servicios | Anyone can change `agenda.py` | 15 | Yes, and the script doesn’t see it |
| tareas | Dardo has their own cron task | 12 | Yes |
| tareas | The backup’s timer is off | 11 | Yes |
| tareas | The backup runs at 3:45 | 11 | No |
| tareas | There’s a new program in `/etc/cron.daily` | 12 | Yes, and the script doesn’t see it |
| versiones | `sudo` is held and won’t be updated | 13 | Yes |
| registros | The journal is kept for a single day | 14 | Yes |

- **A rule that moved** shows up as two rows: one where it was expected and isn’t, and another where it is and wasn’t expected. It’s a single change, and it breaks nothing if the text is the same. A timer that’s off gives two as well.
- **The order.** First, whatever is being lost or opens a way in: logs kept for one day, an extra key, a root permission. Then the rest. Another order is valid if it has a reason.
- **Both sides.** For a key, that the surplus one is gone and the decided one is still there. For the sudo rule, that `sudo -l -U dardo` shows a single command. For `agenda`, that it answers **and** that `ps` says `agenda`. If you deleted the addition and didn’t restart, the report comes out the same and the process is still root: that’s output D.
- **What breaks nothing** can be left, with the new row in `decidido.json` and the reason, or changed back. `check.sh` accepts both.
- **The change you didn’t see.** Your report wasn’t lying: it said the rows it looked at were the same. The problem comes when it’s read as “nothing changed”.

The row that’s missing depends on your change:

| What thing | How it has to be | Why | What’s left open |
| --- | --- | --- | --- |
| Each account’s `.ssh/authorized_keys2` | Doesn’t exist | `sshd` reads that file too | Nothing |
| `/opt/tornavira/agenda.py` | `644 root root` | Whoever changes it decides what the service runs | Nothing |
| `/etc/cron.daily` and the ones like it: `hourly`, `weekly`, `monthly` | Only what the packages bring | Cron runs everything in there | What an installed package adds |

## Part 6

**The other round** is reviewed with the same table.

**The museum:**

1. **Wrong.** The backup went from 2:00 to 4:30, and A leaves the time open between 0:00 and 6:00. C shows a difference, not a broken decision.
2. **Wrong.** C says `NO PUDE` for keys: that report shows nothing about them. Two hours later, D found an extra one.
3. **Correct.** B looked at that file with permission on the 10th and the key wasn’t there. D found it on the 17th.
4. **Unsupported.** It’s in Gaspar’s account, and no evidence says who put it there. It could have been Gaspar, someone who got into the account or someone with root.
5. **Correct.** E shows it: the account, the key and the time. It doesn’t say which person it was.
6. **Unsupported.** D shows what the unit file says, and B makes clear that the script doesn’t look at the processes. It may be true; nobody looked.

**What to do:** first the key, because it opens a way in and someone has already used it. Before deleting it, save report D and the login log, and look for what that session did. If the session is still open, removing the key doesn’t close it. Then the time: note it in the baseline or change it back.

**How to check it:** `ssh-keygen -lf` on the file shows a single fingerprint, the decided one; Gaspar logs in with the right key. Testing that `Qe7…` is rejected takes its private part. If nobody has it, it’s enough to say so and show that it isn’t in any of the files `sshd` reads.

**What can’t be known:** who added the key and exactly when, what the session on the 15th did, and whether there’s another key in a file the script doesn’t look at. E shows that nobody else logged in that week with a key other than the decided ones.
