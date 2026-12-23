---
original: 10ee752d193f
---
# A borrowed permission: sudo and setuid

Fictional case. At Vivero Quintral, a plant nursery, Teo corrects a file of notices and restarts the service that shows them. The lab is for giving him that permission with a sudo rule, testing what it allows and what it doesn't, and reviewing a machine's setuid programs.

You need a virtual machine **of your own** with Debian 13, an account that uses `sudo`, and the packages `sudo`, `python3`, `nano` and `wget`. **Don't run it on a machine from work or one someone else uses**: it creates accounts, a service and a sudo rule. Without a virtual machine, the output in the practice is enough to do it by reading.

## The files

| File | What it does |
| --- | --- |
| `vivero.sh` | Creates and deletes the case. Read it before running it. |
| `turnos.py` | The service: shows the shifts and the notices at `http://127.0.0.1:8044/`. |
| `turnos.service` | The systemd unit that starts it. |
| `check.sh` | Makes ten requests of your rule and compares with the task. It changes nothing. |
| `revisar.py` | The program `check.sh` uses. |

`variantes.py`, `evidencia.sh`, `Dockerfile` and `probar.sh` are for whoever maintains the class and contain the answers: don't open them before finishing.

## The steps

| Command | What it changes on your machine |
| --- | --- |
| `sudo bash vivero.sh crear` | Creates the accounts `teo` and `turnos`, `/srv/turnos`, `/usr/local/lib/turnos`, the `turnos` service and `/usr/local/bin/turnos-ayuda`. |
| `bash check.sh` | Nothing: it reads `trabajo/turnos-teo`, the rule you write. |
| `sudo bash check.sh instalada` | Nothing: it shows all the rules on the machine that apply to Teo and makes the same requests of them. |
| `sudo bash vivero.sh borrar` | Deletes all of the above and the rule `/etc/sudoers.d/turnos-teo`. |

The script doesn't touch an account or a file that already existed: if it finds a repeated name, it stops.

## What the checker says

The checker's messages are in Spanish.

- **`BIEN`** (good): the rule answers what the task asks for in those ten requests. It accepts any way of writing it that gives that result.
- **`REVISAR`** (review): it allows something the task doesn't ask for, doesn't allow something Teo needs, or changes how the password is asked for.
- **`NO SÉ`** (I don't know): the rule uses something the program can't evaluate. It doesn't mean it's wrong.
- **`aviso`** (note): something to look at by hand. With `instalada`, the `sudoedit` requests are worked out by reading the rules, because `sudo -l` cannot answer them. The real test is opening the file with Teo's account.

The table's columns are “allowed”, “asked for by the task” and “request”; `sí` is yes. In the task column, `da lo mismo` (either way) is a request that may go through or not. A `BIEN` doesn't test the requests that aren't on the list.

## If something fails

- **“ya existe una cuenta”** (an account already exists): your machine has one with the same name. Use another virtual machine: don't delete it.
- **The page doesn't answer:** look at `systemctl status turnos.service`. If another program uses port 8044, the service doesn't start.
- **`visudo: command not found`:** it's in `/usr/sbin`. Type it with `sudo` in front.
- **`visudo -c` reports an error after installing:** from the root session you left open, `rm /etc/sudoers.d/turnos-teo`, correct your file and install it again.
- **`sudo -l -U teo` doesn't show your rule:** check that the file is in `/etc/sudoers.d` and that its name has no dot.
- **You're left without `sudo` and without the other session:** go back to the snapshot.
- **`sudoedit` says the file is unchanged:** you closed the editor without saving.
- **You want to start again:** `sudo bash vivero.sh borrar` and `crear` once more. Your file in `trabajo/` stays.

The programs' messages may come out in your Debian's language. To see them as in the class, first run `export LC_ALL=C`; in commands with `sudo`, type `sudo LC_ALL=C` and the command.
