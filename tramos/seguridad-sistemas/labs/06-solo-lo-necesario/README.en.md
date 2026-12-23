---
original: bef5fd35e4f4
---
# A service that can do only what it needs

Fictional case. On a machine at Vivero Quintral, a plant nursery, there are two in-house services: `turnos` (the watering schedule), which is needed and runs as root, and `etiquetas` (labels), which is no longer any use to anyone. It's for switching one off, narrowing the other line by line, and testing at each step what it can and can't do.

You need a virtual machine **of your own** with Debian 13, an account that uses `sudo`, and the packages `python3` and `curl`. **Don't run it on a machine from work or on one someone else uses**: it installs services and creates folders. Both services listen only on `127.0.0.1`: they can't be reached from another machine. Without a virtual machine, the `ejemplo` folder and the output in the practice are enough to do it by reading.

## The files

| File | What it does |
| --- | --- |
| `servicios.csv` | The nursery's list: service, what it's for and person responsible. |
| `turnos.py`, `turnos.service` | The watering schedule service and its unit file, as it came. |
| `etiquetas.py`, `etiquetas.service` | The service for the printer that's no longer there. |
| `vivero.sh` | Installs the case and removes it. Read it before running it. |
| `sonda.py` | The probe: tries twelve things and says which ones it could do. It doesn't show the contents of what it reads and deletes what it creates. |
| `sonda.sh` | Runs `sonda.py` with the same lines as the `turnos` unit file. |
| `check.sh` | Checks your unit file. |
| `revisar.py` | The program `check.sh` uses. |
| `ejemplo/` | The probe output for the nine steps, from a real run on Debian 13, for anyone without a virtual machine. |

`evidencia.sh`, `Dockerfile`, `probar.py` and `probar.sh` are for whoever maintains the class and contain the solution: don't open them before finishing.

## The steps

| Command | What changes on your machine |
| --- | --- |
| `sudo bash vivero.sh crear` | Installs and starts the two services. Creates `/opt/vivero-quintral`, `/srv/vivero-quintral` and `/var/lib/turnos`, and leaves your copy of the unit file in `trabajo/turnos.service`. |
| `sudo bash sonda.sh` | Nothing that stays: it puts together a temporary unit, runs it and deletes it. |
| `sudo bash check.sh` | Starts `turnos` again with the unit file you installed and sends it a request. |
| `bash check.sh archivo` | Nothing: it reads `trabajo/turnos.service`, without a virtual machine. |
| `sudo bash vivero.sh borrar` | Stops the services and deletes everything above, the account `turnos` included. Your `trabajo` folder stays. |

Without a virtual machine, make the copy yourself, from this folder: `mkdir -p trabajo && cp -n turnos.service trabajo/`.

The script doesn't overwrite anything: if there's already a folder, a unit or an account with those names, or port 80 is taken, it stops.

## What each line of the probe says

| Line | What it tries |
| --- | --- |
| `cuenta`, `en uso`, `techo` (account, in use, ceiling) | They don't try anything: they say which account it runs as, which capabilities it has and which it could come to have. |
| `leer-planillas` | To read the week's schedule. |
| `escribir-estado` | To create a file in `/var/lib/turnos`. |
| `puerto-bajo` | To open a free port below 1024. |
| `leer-shadow` | To read `/etc/shadow`, where the stored passwords are. |
| `escribir-etc` | To create a file in `/etc`. |
| `subir-a-root` | To start `su`, which has setuid, and see whether it ended up as root. It doesn't type any password. |
| `escribir-comun` | To create a file in `/srv/vivero-quintral/comun`. |
| `ver-tmp-ajeno` | To read a file in `/tmp` that another program left. |
| `leer-pagos` | To see what's in `/srv/vivero-quintral/pagos`. |
| `ver-home` | To see what's in `/home`. |
| `leer-passwd` | To read `/etc/passwd`, which any account can read. |
| `escribir-shm` | To create a file in `/dev/shm`, a folder in memory where anyone writes. |

## What the checker looks at

`sudo bash check.sh` doesn't compare your file with a stored one: it tests what it can do. It accepts other ways of getting to the same place, for example `DynamicUser=yes`. It asks:

- that `etiquetas` isn't running and doesn't start with the machine;
- that `turnos` answers on port 80 and notes down the request;
- that it doesn't run as root, and that it neither has nor can have any capability other than the port one;
- that the probe fails at the six things it doesn't need.

`bash check.sh archivo` only reads. It recognizes the most common forms and, when that isn't enough, it answers “no alcanza con leer” (reading isn't enough): that doesn't mean it's wrong. Neither of the two shows that the service is secure: they look at those tests and nothing else. `BIEN` means fine and `REVISAR`, something to go over.

## If something fails

- **“ya existe…” (already exists):** something was left over from another class or another round. Use that class's `borrar`, or another virtual machine.
- **“el puerto 80… está ocupado” (port 80 is taken):** another program is using it, perhaps an nginx from an earlier class. Stop it while you do this practice, for example with `sudo systemctl stop nginx`.
- **`turnos` doesn't answer:** look at `systemctl status turnos --no-pager` and `sudo journalctl -u turnos -n 20`. In steps 1 and 2 it's what's expected.
- **`status=217/USER`:** the account in `User=` doesn't exist. Create it with the `useradd` from the practice.
- **`status=226/NAMESPACE`:** systemd couldn't build the view of the folders. It's almost always a misspelled path.
- **`Start request repeated too quickly`:** you restarted it many times in a row. `sudo systemctl reset-failed turnos` and try again.
- **You changed the file and nothing changed:** you missed copying it to `/etc/systemd/system`, `daemon-reload` or `restart`.
- **“La sonda no arrancó con esta unidad” (the probe didn't start with this unit file):** the reason is in the lines that follow. It's usually the same one that keeps the service from starting.
- **You want to start over:** `sudo bash vivero.sh borrar`, delete `trabajo` and `crear` again.

The programs' messages may come out in another language if your Debian is set to it. To see them as in the class, run `export LC_ALL=C` first; in commands with `sudo`, write `sudo LC_ALL=C` and the command.
