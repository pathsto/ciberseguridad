---
original: aa68de8fdd9d
---
# Every account, with an owner and a reason

Fictional case. Vivero Quintral, a plant nursery, has a list of who uses its machine, and the machine has its accounts. It's for comparing the two, closing an account while trying each way in, and seeing what happens to the files of a deleted account.

You need a virtual machine **of your own** with Debian 13, an account that uses `sudo`, and the packages `openssh-server`, `openssh-client` and `python3`. **Don't run it on a machine from work or on one someone else uses**: it creates accounts and deletes them. Without a virtual machine, the `ejemplo` folder and the output in the practice are enough to do it by reading.

## The files

| File | What it does |
| --- | --- |
| `lista.csv` | The nursery's list: account, person responsible, reason and last day. |
| `vivero.sh` | Creates and deletes the accounts. Read it before running it. |
| `check.sh` | Compares your table with the state of the accounts. It changes nothing. |
| `revisar.py` | The program `check.sh` uses. |
| `ejemplo/` | The accounts from a real run on Debian 13, for anyone without a virtual machine. |

`evidencia.sh`, `Dockerfile` and `probar.sh` are for whoever maintains the class and do the whole practice: don't open them before finishing.

## The steps

| Command | What changes on your machine |
| --- | --- |
| `sudo bash vivero.sh crear` | Creates five accounts and the folders `/srv/vivero-quintral` and `/var/lib/vivero-quintral`. |
| `sudo bash vivero.sh prueba` | Creates the account `prueba`, its password and its key, and starts an SSH server on `127.0.0.1:2222`, just for it. |
| `sudo bash vivero.sh servidor` | Starts that server again, for example after a restart. |
| `sudo bash check.sh` | Nothing: it only reads. With `bash check.sh ejemplo` it uses the `ejemplo` folder. |
| `sudo bash vivero.sh borrar` | Stops the server and deletes the accounts and folders it created. |

The script doesn't touch `/etc/ssh` or any account that already existed: if it finds a repeated name, it stops.

## Your table

It goes in `trabajo/tabla.csv`, with seven columns separated by semicolons:

```text
cuenta;responsable;motivo;situacion;contrasena;vencimiento;prueba
```

- `situacion`: `ok`, `extra`, `missing` or `no owner`.
- `contrasena`: `usable`, `locked` or `empty`.
- `vencimiento`: `never expires`, `expires` or `expired`.
- What doesn't apply is filled in with `-`.

The checker gets the answer from the list and from the accounts at that moment: if you change an account, what the table has to say changes. It doesn't look at whether the person responsible, the reason and the test are true, only whether they're there. It doesn't compare `prueba` or accounts that aren't part of the case.

## If something fails

- **“ya existe una cuenta” (an account already exists):** your machine has one with the same name. Use another virtual machine: don't delete it.
- **“falta el servidor de SSH” (the SSH server is missing):** install `openssh-server`.
- **`Connection refused` when getting in over SSH:** the practice server is off. Run `sudo bash vivero.sh servidor`.
- **The password door doesn't open in the first row:** copy the password from `trabajo/contrasena.txt` without spaces. If it goes on, look at `sudo passwd -S prueba`: it has to show `P`.
- **`userdel` says a process is using the account:** `sudo pkill -KILL -u prueba` and try again.
- **You want to start over:** `sudo bash vivero.sh borrar`, `sudo userdel -r teo` if you created it, and `crear` again.

The programs' messages may come out in another language if your Debian is set to it. To see them as in the class, run `export LC_ALL=C` first; in commands with `sudo`, write `sudo LC_ALL=C` and the command.
