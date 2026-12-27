---
original: e9bd4b2ed8ef
---
# Five traces before switching off

Fictional case. At Radio Comunitaria Totoral there is a suspicious machine, `grilla` (schedule), and someone wants to switch it off. You set up a harmless scene on a virtual machine of your own, collect what is there from outside, and then restart it to see what was left.

You need Python 3.9 or later on your computer and a virtual machine with Debian 13, where Python usually comes already. On the virtual machine everything runs with your ordinary account; `sudo` is needed only to restart, and to install the SSH server if you don't have it. If you can't use a virtual machine, there is a saved run in `ejemplo/` (example).

## The files

| File | Where it is used | What it does |
| --- | --- | --- |
| `escena.py` (scene) | On the virtual machine | Sets up the five traces, says whether the machine restarted and deletes everything. |
| `guardar.py` (save) | On your computer | Runs a command on the machine and saves the output, the time and the hash here. |
| `revisar.py` (check) | On your computer | Checks the table, what you collected and what was left. |
| `comun.py` (common) | On your computer | How each file is read. |
| `ejemplo/` | | A saved run. Don't open `despues/` before part 6. |

`probar.py`, `probar.sh` and `prueba-debian/` are for whoever maintains the class.

## What the scene does

`python3 escena.py empezar en`, with your account and without `sudo`:

1. Copies the program `sleep` to `~/totoral-escena/copia-sleep` and adds a random line at the end. That way each copy has its own hash.
2. Opens a connection from `127.0.0.1` to itself, on ports chosen by the system. It doesn't go out to the network and nobody can get in through it.
3. Starts the copy, which waits for 24 hours and has both ends of the connection open. Then it deletes its file.
4. Writes `/tmp/totoral-nota.txt` and a message in the log with the tag `totoral`.
5. Notes the hash, the PID and the marks in `~/totoral-escena/inicio.json`, so that you can be corrected.

`python3 escena.py estado` (status) says whether the machine restarted and whether the copy is still running. `python3 escena.py terminar` (finish) closes the copy and deletes the folder and the note. The message in the log stays, because a log isn't edited. With `en` at the end of `empezar` (start), `escena.py` answers in English. The note and the message are in Spanish: they say that they belong to the practice scene and are harmless.

## Reaching the virtual machine

You use **SSH**, which lets you run commands on another machine over an encrypted connection. With VirtualBox:

1. On the virtual machine, see whether it already has the server: `systemctl is-active ssh` should say `active`. If not, install it with `sudo apt install openssh-server`.
2. Right there, run `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` and note what follows `SHA256:`. It is the fingerprint that identifies that server.
3. Switch it off. On your computer, with the name it has in VirtualBox in place of `NOMBRE` (name):

   ```sh
   VBoxManage modifyvm "NOMBRE" --natpf1 "ssh,tcp,127.0.0.1,2222,,22"
   ```

   Whatever reaches port 2222 of **your** computer goes to port 22 of the virtual machine. With `127.0.0.1`, it can't be reached from another machine on your network. It can also be done in the VirtualBox window, in the network settings of adapter 1: it is called *Port Forwarding*.
4. Switch it on and try `ssh -p 2222 USUARIO@127.0.0.1 hostname`, with your account in place of `USUARIO` (user). The first time it shows a fingerprint and asks whether to go on. **Compare it with the one you noted** before answering `yes`.

It will ask for your password on every command. If you already use an SSH key, it won't.

**To undo it** when you finish, with the machine switched off: `VBoxManage modifyvm "NOMBRE" --natpf1 delete "ssh"`.

With another virtual machine program, what changes is how you get there. If your virtual machine has its own address, use that one and take out `-p 2222`.

## Using it

```sh
python3 guardar.py preparar en
python3 guardar.py equipo ssh -p 2222 USUARIO@127.0.0.1
python3 revisar.py tabla
python3 guardar.py antes ARCHIVO "COMANDO"
python3 guardar.py antes cuaderno
python3 revisar.py antes
python3 guardar.py despues ARCHIVO "COMANDO"
python3 guardar.py despues cuaderno
python3 revisar.py despues
```

`ARCHIVO` is the file name and `COMANDO`, the command. Without `en`, the messages come out in Spanish. With Bash, `bash preparar.sh en` and `bash check.sh` also work; the second one, with nothing else, checks all three things.

## What `revisar.py` checks

- **`tabla`** (table): that it is complete. It doesn't say whether you were right.
- **`antes`** (before): that there are six commands at most, not counting the ones that failed; that no file has changed; that the five traces are there, and that the program's hash is the one the scene noted. It recognises each trace by its contents: you can use other commands and other file names.
- **The order:** it only asks that the log, if in your table it survives, doesn't go before the connection, the process or the program. You compare the reason for your order with the solution.
- **`despues`** (after): that the machine restarted, that you looked for the five traces and that `quedo` says the same as the saved files.

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing.

## The example run

`python3 guardar.py ejemplo` copies it into `trabajo/`. It is real output, from 27 December 2026, with this difference: it didn't come from a Debian 13 that restarted, but from an **isolated space** on Ubuntu 26.04, with its own processes, its own network and its own `/tmp` in memory. It was closed with everything running inside it and another was opened, with the same home folder on disk.

Because of that:

- there is no SSH connection, and the commands run in the same space;
- process 1 is the program that ran the steps (`/mnt/uno.sh`, and later `/mnt/dos.sh`), and not the system's;
- the log service is the outside one, which never stopped. We changed the machine's name, kept only that scene's message and calculated that file's hash again;
- the recovered program isn't there, only its hash: it is a copy of a system program, and it takes up 11 MB.

## If something fails

- **“Connection refused” or “The machine couldn't be reached”**: the virtual machine is off or still starting, the SSH server is missing or the port forwarding is missing.
- **“REMOTE HOST IDENTIFICATION HAS CHANGED”**: you already used port 2222 with another virtual machine. If that is it, and the new fingerprint is the one you noted, run `ssh-keygen -R '[127.0.0.1]:2222'`. If you don't know why it changed, don't go on.
- **“First complete the table”**: the first command runs once the prediction is written.
- **“antes/… already exists”**: what was collected isn't overwritten. Use another name.
- **“I couldn't bring the scene's notebook”**: the scene isn't set up on that account.
- **“There is already a scene”**: go on with it, or delete it with `python3 escena.py terminar`.
- **The copy of `sleep` did not start**: your home folder may not allow programs to run. Use the saved output.
- **`copia-sleep` doesn't show up before restarting**: 24 hours went by, or the machine restarted. Look at it with `python3 escena.py estado`.
- **`cat /proc/PID/exe` says “Permission denied”**: that PID isn't that of `copia-sleep`, or you logged in with another account.
- **`journalctl` says “insufficient permissions”**: on your machine, your account can't read the log. Log in and add it to the group that can, with `sudo usermod -aG systemd-journal USUARIO`. It applies from the next time you log in.
- **The log wasn't left after restarting**: see whether `/var/log/journal` exists. If not, it lived in memory, and `no` is the right answer.
- **The note was left after restarting**: your `/tmp` is on the disk and nothing empties it. `yes` is the right answer.
- **You want to start again**: on the virtual machine, `terminar` and `empezar en`; on your computer, rename `trabajo/`.

## Maintenance

`bash probar.sh` runs as an ordinary user, without `sudo`, in about a minute. It sets up the scene, tries different valid submissions and rejects the ones with foreseeable mistakes. There the restart is imitated. It uses `/tmp/totoral-nota.txt`, so don't run two at once.

In CI it runs on Ubuntu 24.04 and also goes through the whole practice in a Debian 13 container with systemd, which is stopped and started again. It does so three times: with `/tmp` in memory, on disk with the rule that empties it and on disk without it. A container uses the kernel of the machine it runs on: every service starts again, but not the kernel. The practice in VirtualBox, over SSH, hasn't been tested end to end. It hasn't been tested on Windows or macOS either.
