---
original: 2c363d60e4ce
---
# A service’s secret: delivering, rotating and withdrawing it

Fictional case. On a machine at Vivero Quintral, a plant nursery, the service `turnos` (the watering schedule) asks another one, `humedad` (moisture), for the soil moisture, and to do so it sends a key. The key is written in the systemd unit file for `turnos`. The lab is for finding out who else sees it, delivering it only to `turnos`, changing it for another one and checking that the previous one is no longer accepted.

You need a virtual machine **of your own** with Debian 13, an account that uses `sudo`, and the packages `python3`, `curl` and `git`. **Don't run it on a machine from work or on one someone else uses**: it installs services and creates accounts and folders. Both services listen only on `127.0.0.1`: they can't be reached from another machine. Without a virtual machine, the output in the practice is enough to do it by reading.

The key is made up, different each time, and opens nothing outside your machine.

## The files

| File | What it does |
| --- | --- |
| `turnos.py`, `turnos.service` | The watering schedule service and its unit file. Where it says `CLAVE-DE-HUMEDAD`, the lab puts the key when it installs it. |
| `humedad.py`, `humedad.service` | The moisture station. It accepts requests with a valid key and writes down the key's name, never the key. |
| `emisor.py` | Issues, lists, tests and withdraws keys. It stands in for a provider's page. |
| `buscar.py` | Searches for keys in eight places, with four accounts. It doesn't show them. |
| `vivero.sh` | Installs the case and removes it. Read it before running it. |
| `check.sh` | Checks your work. |
| `revisar.py` | The program `check.sh` uses. |

`evidencia.sh`, `Dockerfile`, `probar.py` and `probar.sh` are for whoever maintains the class and contain the solution: don't open them before finishing.

## The steps

| Command | What changes on your machine |
| --- | --- |
| `sudo bash vivero.sh crear` | Creates the accounts `turnos`, `visita` and `soporte`; the folders `/opt/vivero-quintral`, `/srv/vivero-quintral`, `/var/lib/turnos` and `/var/lib/vivero-10`; installs and starts both services, and leaves your copy of the unit file in `trabajo/turnos.service`. |
| `sudo python3 buscar.py` | Nothing: it looks. |
| `sudo python3 emisor.py lista` | Nothing: it says which keys there are and what state they're in. |
| `sudo python3 emisor.py emitir PATH` | Creates a key and saves it in a new file, which only root reads. |
| `sudo python3 emisor.py probar PATH` | Sends a request with the key in that file. |
| `sudo python3 emisor.py retirar k1` | From that moment on, `humedad` rejects `k1`. |
| `sudo bash check.sh` | Restarts `turnos` with what you installed and repeats the search. |
| `bash check.sh archivo` | Nothing: it reads `trabajo/turnos.service`, without a virtual machine. |
| `sudo bash vivero.sh borrar` | Stops the services and deletes everything above, including `/etc/turnos` and the three accounts. Your `trabajo` folder stays. |

The script doesn't overwrite anything: if there's already a folder, a unit file or an account with those names, or a port in use, it stops.

## What each line of the search says

| Line | What it runs with each account |
| --- | --- |
| `argumentos` (arguments) | `ps`, on the `turnos` process |
| `entorno` (environment) | `cat /proc/NUMBER/environ` |
| `unidad` (unit file) | `cat` of the unit file |
| `systemd` | `systemctl show turnos` |
| `registro` (log) | `journalctl -u turnos` |
| `historial` (history) | `git log -p --all` in `/srv/vivero-quintral/unidades` |
| `archivo` (file) | `cat` of whatever is in `/etc/turnos`, and of the file the unit file names |
| `credencial` (credential) | `cat` of the copy systemd leaves for the service |

In each cell, `no` means that account found no key there. `k1`, that it found the first one. `(k1)`, that it found it and it's already withdrawn. `otra` (another), that there's a key from an earlier round of the lab: the system log keeps them.

`systemctl show` doesn't show the value of `SetCredential=`, even though systemd gives it to whoever asks for it another way. With that line, the key appears in `unidad`.

`visita` has no special permissions. `soporte` is in the group `systemd-journal`. `turnos` runs like the service, with its same account and its only capability. root sees almost everything: its column is there as a reminder.

`humedad` doesn't store the keys. It stores their hash, a digest you can't get back to the key from, and that's why anyone can read that file. It works because the key is random and very long; with a short password it wouldn't be enough.

## What the checker looks at

`sudo bash check.sh` doesn't compare your unit file with a saved one: it tests what happens. It accepts other ways of delivering the key, for example `LoadCredentialEncrypted=` or a file in `/etc/credstore`. It asks:

- that `turnos` answers with the schedule and the moisture;
- that the key in use isn't in the arguments, the environment, the unit file, what systemd answers, the log or the history;
- that only `turnos` and root read the file and the copy;
- that `k1` is withdrawn and gets rejected, and that a single valid key is left.

`bash check.sh archivo` only reads. When that isn't enough, it answers “no alcanza con leer” (reading isn't enough): that doesn't mean it's wrong. Neither of the two proves that the key is safe: they look at those places and those accounts, and nothing else.

## If something fails

- **“ya existe…” (already exists):** something was left over from another class or another round. Use that class's `borrar`, or another virtual machine.
- **“el puerto 80 o el 8640… está ocupado” (port 80 or 8640 is in use):** another program is using it, perhaps an nginx from an earlier class. Stop it while you do this practice, for example with `sudo systemctl stop nginx`.
- **`turnos` doesn't answer:** look at `systemctl status turnos --no-pager` and `sudo journalctl -u turnos -n 20 -o cat`.
- **`status=243/CREDENTIALS`:** systemd couldn't read the file in `LoadCredential=`. It's almost always a mistyped path.
- **“no encontré la clave” (I didn't find the key):** the `LoadCredential=` line is missing, or the name to the left of the colon isn't `clave-humedad`.
- **`turnos` answers 502:** `humedad` rejected the key. Look at what it wrote down: `sudo journalctl -u humedad -n 3 -o cat`. If it says “retirada” (withdrawn), `turnos` needs restarting. If it says “desconocida” (unknown), the file has something extra or something missing.
- **“Ya existe … y no lo piso” (it already exists and I won't overwrite it):** `emitir` asks for a new file. Choose another name.
- **`Start request repeated too quickly`:** you restarted it many times in a row. `sudo systemctl reset-failed turnos` and try again.
- **`check.sh` says the key in use is in the log:** you started with `--detalle` and it wrote it down. Remove the option and rotate again: deleting the line isn't enough.
- **You want to start again:** `sudo bash vivero.sh borrar`, delete `trabajo` and `crear` again.

The programs' messages may come out in another language if your Debian is set to it. To see them as in the class, first run `export LC_ALL=C`; in the commands with `sudo`, write `sudo LC_ALL=C` and the command.
