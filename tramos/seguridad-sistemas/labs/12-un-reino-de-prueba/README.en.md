---
original: 5d0b65ad06c3
---
# A test Kerberos realm

Fictional case. A tide station has two people, Celia and Omar, and two services, `planillas` and `boyas`. The lab builds their realm, `MAREAS.EXAMPLE`, to test what is cut and what goes on when someone’s access is removed.

Everything stays in the `trabajo/` folder and runs with your user, without `sudo`. The KDC listens only on `127.0.0.1`: another machine can’t reach it. It doesn’t change the system’s Kerberos configuration.

You need Debian 13, on a virtual machine of your own, and the Internet once, to install the programs. We tested it on Debian 13. On another Linux the package names may change.

The programs and their output are in Spanish.

## The programs

| File | What it does |
| --- | --- |
| `crear.sh` | Builds the realm in `trabajo/` and starts the KDC. |
| `kdc.sh` | `arrancar` (start), `apagar` (stop) or `estado` (status) of the test KDC. `registro` (log) summarises the requests it noted. |
| `entorno.sh` | Prepares the terminal for one person. It’s loaded with `source entorno.sh celia`. |
| `pedir.py` | The person’s program: it builds a request to get into a service. |
| `servicio.py` | The service’s program: it reads the request and decides, with its key and its list. |
| `check.sh` | Builds another realm, measures what happens with each change and compares it with `trabajo/respuestas.txt`. |

`medir.sh` and `probar.sh` show the practice solved: don’t open them before you finish. `revisar.py` compares the tables and `respuestas.txt` is the template `crear.sh` copies. The `Dockerfile` is for whoever maintains the class.

## Installing it

One command per line:

```sh
sudo env DEBIAN_FRONTEND=noninteractive apt install krb5-kdc krb5-admin-server krb5-user python3-gssapi
sudo systemctl disable --now krb5-kdc krb5-admin-server
```

The second turns off the services the packages bring. The lab doesn’t use them.

## Finishing

`bash kdc.sh apagar` and then `rm -r trabajo`. If you won’t use Kerberos on that machine any more: `sudo apt remove krb5-kdc krb5-admin-server krb5-user python3-gssapi`.

## If something fails

- **“Falta el programa krb5kdc”** (“the program krb5kdc is missing”), or another one: the packages still have to be installed.
- **`No module named 'gssapi'`**: `python3-gssapi` is missing, or you’re using a Python that isn’t Debian’s. Try `/usr/bin/python3`.
- **“Otro programa usa 127.0.0.1:7088”** (“another program uses…”): delete `trabajo` and run `PUERTO=7089 bash crear.sh`.
- **“Ya hay un reino en trabajo/”** (“there’s already a realm in trabajo/”): carry on with that one. To start from scratch, `bash kdc.sh apagar`, `rm -r trabajo` and `bash crear.sh`.
- **`Cannot find KDC for realm`, `Configuration file does not specify default realm` or `No KCM server found`**: that terminal isn’t prepared. Run `source entorno.sh celia`.
- **`kadmin.local: command not found`**: the same. It’s in `/usr/sbin`, and `entorno.sh` adds it.
- **`Cannot contact any KDC`**: the KDC is off. `bash kdc.sh arrancar`. If it doesn’t start, look at `trabajo/kdc/registro.log`.
- **`Password incorrect`**: the password is in `trabajo/contrasenas.txt`. It changes every time you create the realm.
- **`Client's credentials have been revoked`**: Celia’s access is removed. `kadmin.local modify_principal +allow_tix celia`.
- **`Request is a replay`**: that request was already used. Build another with `pedir.py`.
- **`Clock skew too great`**: more than 30 seconds went by between `pedir.py` and `servicio.py`. Build another request and run the two back to back.
- **The log has an `AS_REQ` you didn’t ask for**: when the initial ticket has 30 seconds or less left, the library `pedir.py` uses tries to renew it on its own. With Celia’s access removed it shows as `CLIENT LOCKED OUT`. It doesn’t change the result of the test.
- **`check.sh` says “No pude medir”** (“I couldn’t measure”): the message before it gives the reason. If the machine was very busy, run it again.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder. Without the Kerberos programs it tests only `revisar.py`, and says so. CI runs it in full on Debian 13, with the `Dockerfile`’s image, an ordinary user and no network.
