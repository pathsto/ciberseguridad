---
original: fe777847c5ec
---
# A baseline that comes from what was decided

Fictional case. Calesitas Tornavira, a workshop that repairs merry-go-rounds, has a machine with an agenda of jobs. There’s a list of what was decided about that machine. It’s for writing a script that compares it with that list without changing anything, and for testing the script with changes picked at random.

There are two ways of using it:

- **On a virtual machine of your own** with Debian 13 and an account that can use `sudo`. **Don’t run it on a machine from work or one someone else uses**: it creates accounts, services and tasks, and then changes permissions and configuration at random. The agenda only listens on `127.0.0.1`: it can’t be reached from another machine.
- **With the photo** (`foto`), on Linux or macOS, with Bash and Python 3.9 or later: your script asks a file that holds what a Debian 13 answered. It doesn’t need root and changes nothing outside the `trabajo` folder. We haven’t tested it on Windows.

The programs, their options and their output are in Spanish. The options are translated in the tables below.

## The files

| File | What it does |
| --- | --- |
| `decisiones.en.md` | The fifteen decisions, with what’s left open in each. `decisiones.md` is the Spanish one. |
| `decidido.json` | The baseline. You complete it. |
| `mirar.py` | The script. Three areas are worked out; you write the others. |
| `equipo.py` | Reads files and runs commands that only look. If it couldn’t, it warns you. |
| `taller.sh` | Sets up the case’s machine and removes it. Read it before running it. |
| `cambiar.py` | Makes changes at random and saves the answer separately. |
| `check.sh` | Checks your script and, at the end, the fifteen decisions. |
| `agenda.py`, `unidades/`, `claves/` | The service, its files and the public keys. The private ones were deleted when they were created: none of them can be used to log in. |

`cambios.py`, `revisar.py`, `armar.py`, `grabar.py`, `evidencia.sh`, `probar.py`, `probar.sh`, the `Dockerfile` and the `foto` folder have the answers: don’t open them before you finish.

## The steps

| Command | What it changes |
| --- | --- |
| `sudo bash taller.sh crear` | Creates the accounts `malvina`, `dardo`, `selva`, `elvio` and `agenda`, two services, a timer, a cron task, a sudo rule and a configuration file for the journal, which is restarted. If anything with those names already exists, it stops. |
| `sudo python3 mirar.py` | Nothing. It finishes with 0 if everything is the same, with 1 if there are differences and with 2 if something couldn’t be checked. |
| `bash check.sh` | Nothing. It tests your script with photos that have one change each. |
| `sudo python3 cambiar.py` | Several things on the machine. It asks you to confirm that it’s a copy, by typing `es una copia`. |
| `sudo python3 cambiar.py respuesta` | Nothing. It shows the changes, if you’ve already written `trabajo/hallazgos.txt`. |
| `sudo bash check.sh equipo` | Nothing. It looks at the fifteen decisions, including what your script doesn’t see. |
| `sudo bash taller.sh borrar` | Removes everything `taller.sh` and `cambiar.py` created. Your `trabajo` folder stays. |

With the photo: `python3 mirar.py --foto trabajo/foto.json`, `python3 cambiar.py --foto`, `python3 cambiar.py --foto respuesta`, `python3 cambiar.py --foto reparar` with the name of the area, and `bash check.sh foto`. To simulate missing permission, add `--sin-sudo` to `mirar.py`.

To look at a single thing without leaving the script, `python3 equipo.py leer` (read) and a path, `listar` (list) and a folder, or `correr` (run) and a command. With `--foto` and the file, it asks the photo.

## Commands for repairing

They’re general-purpose commands: which one is needed, and whether one is needed, is for you to decide. They all go with `sudo`. Where it says `ACCOUNT`, `PACKAGE` or `UNIT`, the name goes in.

| To | Command |
| --- | --- |
| Change an account’s shell | `usermod -s /bin/bash ACCOUNT` |
| Set an expiry date | `chage -E 2026-06-01 ACCOUNT` |
| Delete an account and its folder | `userdel -r ACCOUNT`. First look at what’s in the folder: it can’t be recovered |
| Take an account out of a group | `gpasswd -d ACCOUNT GROUP` |
| Correct a sudo rule | `visudo -f /etc/sudoers.d/FILE`. It checks the syntax before saving |
| Correct a text file | `nano PATH` |
| Delete a surplus file | `rm PATH` |
| Make systemd read its files again | `systemctl daemon-reload` |
| Make a service use what its unit file says | `systemctl restart UNIT`, after the one above |
| Turn off a service and stop it starting by itself | `systemctl disable --now UNIT` |
| Turn it on and make it start by itself | `systemctl enable --now UNIT` |
| See an account’s tasks, and delete them all | `crontab -u ACCOUNT -l`, `crontab -u ACCOUNT -r` |
| Stop holding a package | `apt-mark unhold PACKAGE` |
| Make the journal use its new configuration | `systemctl restart systemd-journald` |
| Change a file’s permissions | `chmod 644 PATH` |

`systemctl cat UNIT` shows which files a unit comes from, additions included. `systemd-analyze cat-config systemd/journald.conf` does the same for the journal.

## If something fails

- **«ya existe una cuenta» or «ya existe …»** (already exists): it’s from another class or yours. The script doesn’t touch it. If it’s from another class, use that one’s `borrar`.
- **«el caso ya está creado»** (the case is already set up): carry on with the step you were on, or `sudo bash taller.sh borrar` and start over.
- **`curl` says “Failed to connect” and then shows the squares**: that’s fine, the service was still starting. If it doesn’t show them, look at `sudo journalctl -u agenda.service -n 20`. If it says “Address already in use”, another program is using port 8045.
- **«decidido.json está mal escrito»** (badly written): the message says the line. It’s usually a comma missing on the previous line, or an extra one before `}`.
- **`NO PUDE` under `versiones`**: the list of versions is missing or has expired. Run `sudo apt update`.
- **`DISTINTO` for `sudo`, `cron` or `systemd`, with a version available**: there’s an update. Install it with `sudo apt upgrade`.
- **`NO PUDE` with «no está en la foto»** (it isn’t in the photo): you asked for something the photo didn’t keep. Write the command just as it is in the function’s comment. If you wanted to look at something extra, the idea is useful: note it down for the last point of part 5 and take it out to run `check.sh`.
- **`IndentationError` or `SyntaxError`**: there’s a typing mistake in `mirar.py`, on the line the message says. What goes inside a `for` or an `if` takes four more spaces.
- **«un cambio no se pudo hacer»** (a change couldn’t be made): go back to the snapshot and try again.
- **«ya hay cambios hechos y sin contestar»** (there are changes already made and not answered): find them and ask for the answer before another round.
- **«todavía hay una decisión que no se cumple»** (there’s still a decision that isn’t met): see which one with `sudo bash check.sh equipo`, or `bash check.sh foto`, and repair it before another round.
- **«dejaste un cambio que no rompía nada»** (you left a change that broke nothing): change it back on the machine, or in the photo with `reparar`, and in `decidido.json`.
- **You want to start a file over**: unpack the lab again in another folder and copy the original.

## Maintenance

`bash probar.sh` runs with an ordinary user: it puts together `mirar.py` and `decidido.json` from what the class’s solution publishes, puts them through the checker along with other valid versions and with mistakes, and does two rounds on the photo. In CI it also starts a Debian 13 with systemd in a container and does the whole practice with `evidencia.sh`: each change, each repair, one round and the removal. `foto/equipo.json` and `foto/cambios.json` come from the `FOTO-BASE` and `FOTO-CAMBIOS` lines of that run, which fails if the stored differences stop matching.
