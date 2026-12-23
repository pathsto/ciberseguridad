---
original: f9fe32361bb4
---
# The lock's control cabin

Fictional case. A computer operates a canal lock, and several people and devices get into it remotely. It's for getting in with an SSH key, limiting what each key can do, closing password entry and withdrawing a lost key.

You need Linux with Bash and the OpenSSH programs. It's designed for Debian 13, where they're the packages `openssh-client` and `openssh-server`. It also works on Ubuntu 24.04, which comes with an earlier version: there, the method for agreeing the encryption is `sntrup761x25519-sha512@openssh.com`, another post-quantum hybrid. We haven't tried it on macOS or Windows: use a virtual machine or the practice's saved output.

The scripts run as your user, without `sudo`. The server listens only on `127.0.0.1`: it can't be reached from another computer.

## The files

| File | What it does |
| --- | --- |
| `crear.sh` | Creates the practice server and two tablets' keys in the `trabajo` folder, and starts it. |
| `servidor.sh` | Starts, reloads or stops that server. Before reloading it checks the configuration. |
| `vuelta.sh` | Prepares the way back: it puts the configuration back by itself if you don't cancel it in time. |
| `nivel.sh` | Shows the canal's level. It's the only thing the sign should be able to run. |
| `check.sh` | Tests eight points of your server and says which to look at again. It changes nothing. |
| `comun.sh` | What the others share. There's no need to change it. |

`probar.sh` is for whoever maintains the class and solves the practice: don't open it before you finish.

`trabajo/servidor` holds what would be in the cabin in real life: `sshd_config`, the `sshd_config.d` folder, `authorized_keys`, the server's key and `registro.txt`, the log. `trabajo` holds the client's side.

## The keys

They're ECDSA P-384. We use them for now, because Debian 13's OpenSSH doesn't come with ML-DSA signatures. P-384 isn't post-quantum: it will have to be replaced.

`trabajo` has private test keys, and some have no passphrase. Only your user can read them. Don't use them for anything else or upload them anywhere. **Don't use on your real server the line `PerSourcePenalties no`** that may appear in `sshd_config`: it turns off a protection, and it's here because you're going to fail on purpose. Don't use `LogLevel DEBUG` either: it records too much about the people who log in, and the manual doesn't recommend it.

## If something fails

- **«Falta el programa sshd»** (the sshd program is missing): install `openssh-server`.
- **«El puerto 2222 está ocupado»** (port 2222 is taken): use another one with `PUERTO=2223 bash crear.sh`. In the practice, where it says 2222, put that number.
- **«Otras cuentas pueden cambiar la carpeta…»** (other accounts can change the folder…): `sshd` doesn't trust a list of keys that another account can change. If the folder is yours, run the `chmod go-w` in the message; if not, copy the lab to your home folder.
- **`Permission denied (publickey…)`** when it should have got in, or if it asks for a password: the log says why. Run `grep -E 'expired|bad' trabajo/servidor/registro.txt | tail -n 3`. If it says `bad key options`, there's an error in the line's options: a comma with a space, an unclosed quote or a misspelt name. If it says `expired`, the date has passed. If it says neither, the public key isn't in `authorized_keys` or got split over two lines.
- **`Please type 'yes', 'no' or the fingerprint`**: what you pasted isn't the same as the server's fingerprint. Copy it again, from `SHA256:` and without the size or the name.
- **`Connection refused`**: the server is off. Run `bash servidor.sh iniciar`.
- **«La configuración tiene un error»** (the configuration has an error): the message above says the file and the line. The server is still running with the earlier one.
- **You forgot the passphrase**: it can't be recovered. Delete `trabajo/renata` and `trabajo/renata.pub`, remove its line from `authorized_keys` and create another one.
- **You want to start again**: run `bash servidor.sh detener`, delete everything with `rm -r trabajo` and then `bash crear.sh`.

## Maintenance

`bash probar.sh` does the practice from end to end as a regular user. It uses the `trabajo` folder, which it deletes on exit, and it doesn't start if there's already something in it. It tests the checker with answers that comply and others that don't.

The `Dockerfile` is for the CI: it runs the same with Debian 13's OpenSSH. While building the image it also runs `probar-debian.sh`, which tests the system's `sshd` with root, PAM and an invented password. Don't run it on your computer.
