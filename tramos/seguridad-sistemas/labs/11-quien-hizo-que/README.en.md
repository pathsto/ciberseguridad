---
original: e1ac265c23e9
---
# Who did what: the system logs

Fictional case. A bell foundry writes down on a sheet what it cast. The lab sets up the case on a virtual machine of yours, gathers the logs of what you do and compares your timeline with them.

You need a virtual machine **of yours** with Debian 13, an account that uses `sudo`, and the packages `auditd`, `openssh-server`, `sudo`, `python3` and `wget`. **Don’t run it on a work machine or on one someone else uses**: it creates accounts and a sudo rule, and it gathers logs. Without a virtual machine, the `muestra/` folder brings the logs of a real run, and Bash and Python 3 on Linux, macOS or WSL are enough.

## The files

| File | What it does |
| --- | --- |
| `caso.sh` | Creates and deletes the case. Read it before running it. |
| `preparar.sh` | Creates `trabajo/`, with `linea.txt` to complete. With `muestra`, it also copies the saved logs. |
| `recolectar.sh` | Copies this boot’s logs and the sheet’s last modification into `trabajo/`. |
| `check.sh` | Compares `trabajo/linea.txt` with those logs. It only reads. |
| `revisar.py` | The program `check.sh` uses. |
| `muestra/` | The logs of a run on Debian 13. |

`evidencia.sh`, `maquina.sh`, `teclado.py`, `Dockerfile` and `probar.sh` are for whoever maintains the class and hold the answers: don’t open them before you finish.

## The steps

| Command | What it changes on your machine |
| --- | --- |
| `bash preparar.sh` | Creates `trabajo/`. |
| `sudo bash caso.sh crear` | Creates the accounts `maia` and `bruno`, `/srv/fundicion`, the rule `/etc/sudoers.d/fundicion` and a note in `/var/lib`. |
| `sudo bash recolectar.sh` | Writes three files in `trabajo/`. It doesn’t change the original logs. |
| `bash check.sh` | Nothing. |
| `sudo bash caso.sh borrar` | Deletes the two accounts with their folders, the sheet, the sudo rule and the audit rule. The logs stay. |

`caso.sh` doesn’t touch an account or a file that already existed: if it finds a repeated name, it stops.

`maia` can sign in over SSH with a random password while the case is set up. If your virtual machine can be seen from other machines, delete the case when you finish.

## What the checker says

The programs speak Spanish. Each line of `linea.txt` comes out as `bien` (right) or `revisar` (look again), with something to look at.

| In `linea.txt` | What it is |
| --- | --- |
| `fallido`, `ingreso` | The failed sign-in and the successful one |
| `sudo` | The request that led to the change |
| `cambio`, `abrio` | The event that changed the sheet and the one that only opened it |
| `falso` | The fake message |
| `sesion`, `auid`, `uid` | The session and the two accounts of the change |

If a fact ended up in several records, any of them counts. To know which event changed the sheet, it uses the time of the last modification. It checks that your citations match the facts; it doesn’t read your column of what they don’t prove.

`trabajo/` keeps logs from your machine, your own account included: don’t publish them.

## If something fails

- **“ya existe una cuenta” (an account already exists):** your machine has one with the same name. Use another virtual machine: don’t delete it.
- **`ssh` answers `Connection refused`:** the server isn’t running. Look at `systemctl status ssh` and start it with `sudo systemctl start ssh`.
- **`Permission denied (publickey)` without asking for a password:** your SSH server doesn’t accept passwords. That’s a good setting and it’s better not to change it: go on with the saved logs, or use a freshly installed virtual machine.
- **`auditctl` answers `Operation not permitted`:** you left out `sudo`, or you’re in a container. auditd needs its own kernel: use a virtual machine.
- **`ausearch -k aleaciones` answers `<no matches>`:** look at `sudo auditctl -l`. If the rule isn’t there, add it and repeat maia’s steps: what came before wasn’t recorded. If `-a never,task` shows up, there’s a setting that turns auditing off, and `auditctl(8)` explains it under “DISABLED BY DEFAULT”.
- **You rebooted before `recolectar.sh`:** the copy only brings the current boot, and the rule was lost. Add it and repeat maia’s steps.
- **“En lo que juntaste no aparece” (it isn’t in what you gathered):** that step is missing, or you did it after gathering. Do it and run `sudo bash recolectar.sh` again.
- **“Ya existe trabajo/” (it already exists):** `preparar.sh` doesn’t overwrite what you did. Rename that folder.
- **Maia added more than one line:** the checker accepts the events before the last modification and warns about what it can’t decide.
- **You want to start again:** `sudo bash caso.sh borrar` and then `crear` again.

Messages may come out in another language if your Debian is set to it. To see them as in the class, run `export LC_ALL=C.UTF-8` first; in commands with `sudo`, write `sudo LC_ALL=C.UTF-8` and the command.

## Maintenance

`bash probar.sh` tests the checker with the logs in `muestra/`, as an ordinary user and without `sudo`: valid and invalid timelines. The `Dockerfile` also builds a virtual machine with Debian 13 and its own kernel, does the whole practice there and checks the freshly made logs. It takes about a minute and a half on CI and isn’t needed for studying.
