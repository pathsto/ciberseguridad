---
original: b05a90e6527d
---
# A rule for Teo

The practice adds up to 165 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it in two sessions, the best place to break is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

**Choose a route** and note it down:

- **With a virtual machine:** one of yours, with Debian 13 and an account that can use `sudo`. You do everything. Don't use a machine from work or one someone else uses: the lab creates two accounts, a service and a sudo rule.
- **With saved output:** you write the same rule and the same predictions, and where it says “run” you read the output named there, at the end of the practice. It's real output from this lab. Next to each result write “read”, not “ran”.

Don't open the saved output before writing your prediction.

**If something fails,** don't go on to the next step. Note the command and the message, and look at “If something fails” in the README. At any point, `sudo bash vivero.sh borrar` removes what the lab created, including the rule, and you can start again.

## 1. Read and prepare (25 min)

1. Read, in [the ANSSI guide](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), recommendations R39 to R44 (pages 40 to 42) and R56 (page 52). Write in your own words what R40, R42, R43 and R44 ask for. R39 has a list of options for all the rules: note what `noexec` and `env_reset` are for, without applying them.
2. If you have a virtual machine, take a snapshot (a copy of its state, to go back to). Then install what's missing:

   ```sh
   sudo apt install sudo python3 nano wget
   ```

3. Get the lab inside the virtual machine and go into its folder. `tar` unpacks and `cd` changes folder:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/05-un-permiso-prestado
   ```

4. Read `vivero.sh` before running it: it will run as root, and it's worth knowing what it does. Then:

   ```sh
   sudo bash vivero.sh crear
   wget -qO- http://127.0.0.1:8044/
   ```

   The second command asks the service for the page. It has to show the shifts and a notice about Tuesday (*martes*). `127.0.0.1` is the address a machine uses to talk to itself: the service can't be seen from outside.
5. Look at who owns each thing with `ls -l /srv/turnos /usr/local/lib/turnos` and `ls -ld /srv/turnos`. What can Teo do today with `avisos.txt`? And with the program `turnos.py`?

   With saved output: **output A**.

**To pick up again:** save your reading notes and your answer about Teo.

## 2. Write the rule and predict (30 min)

Fictional case. The task, as Irupé wrote it:

> Teo corrects `/srv/turnos/avisos.txt` and then restarts the `turnos.service` service. Nothing else. To correct the file he acts as the `turnos` account, which owns it. sudo asks him for his password, Teo's.

Teo will type exactly `sudo systemctl restart turnos.service` and `sudoedit -u turnos /srv/turnos/avisos.txt`.

1. Write the rule in `trabajo/turnos-teo`. It's two permissions, and they can go on two lines:

   ```sh
   mkdir -p trabajo
   nano trabajo/turnos-teo
   ```

2. Review how it's written with `sudo visudo -cf trabajo/turnos-teo`. Don't go on until it answers `parsed OK`.
3. Make a copy, `cp trabajo/turnos-teo trabajo/rota`, and take the path off `systemctl`, so it just says `systemctl`. What do you expect `sudo visudo -cf trabajo/rota` to answer? Check it and delete the copy. With saved output: **output F**.
4. **The prediction.** Teo is going to make these ten requests. Copy the table and write “goes through” or “doesn't” for each one, according to your rule, with the reason in a few words. Notice that 6 asks for the same as 1, written differently:

   | No. | Teo's request | With your rule | The result |
   | --- | --- | --- | --- |
   | 1 | `sudo systemctl restart turnos.service` | | |
   | 2 | `sudoedit -u turnos /srv/turnos/avisos.txt` | | |
   | 3 | `sudo systemctl stop turnos.service` | | |
   | 4 | `sudo systemctl restart ssh.service` | | |
   | 5 | `sudo systemctl restart turnos.service ssh.service` | | |
   | 6 | `sudo systemctl restart turnos` | | |
   | 7 | `sudoedit -u turnos /srv/turnos/plantilla.txt` | | |
   | 8 | `sudoedit /srv/turnos/avisos.txt` | | |
   | 9 | `sudo -u turnos cat /srv/turnos/avisos.txt` | | |
   | 10 | `sudo bash` | | |

   `-u` chooses the target account. Without `-u`, it's root.
5. Run `bash check.sh`. It makes those requests of your file without installing it or running anything, and compares with the task. It doesn't say how to correct the rule. If your prediction and the result don't match, explain what you misread before touching anything.

   With saved output, solve the table on paper and go on: you'll compare it in part 3. If your computer has Linux with sudo and Python 3, `check.sh` works there too.

**To pick up again:** save `trabajo/turnos-teo` and the table with your predictions.

## 3. Install it and test both sides (40 min)

1. **The way back, first.** Open another console on the virtual machine (Alt+F2, and Alt+F1 to go back) or another terminal window, and leave a root session open there, with `sudo -i`. If something goes wrong with the rules, you can delete the file from that session.
2. Install the rule. `install` copies the file and sets its owner and permissions in one step; `0440` is read-only for root and its group:

   ```sh
   sudo install -o root -g root -m 0440 trabajo/turnos-teo /etc/sudoers.d/turnos-teo
   sudo visudo -c
   ```

   The name matters: sudo skips the files in that folder that have a dot in their name.
3. Note what you expect from `sudo -l -U teo` and run it. Does any rule you didn't write show up? Then run `sudo bash check.sh instalada`: it shows all the rules on the machine that apply to Teo and checks the same requests against them.

   With saved output: **output B**.
4. The two checks above are queries. What's left is making the real requests, with Teo's account. Give it a password with `sudo passwd teo` and log in with his account on a third console or window, or with `su - teo`.
5. **Request 2, with the editor open.** As Teo:

   ```sh
   SUDO_EDITOR=nano sudoedit -u turnos /srv/turnos/avisos.txt
   ```

   `SUDO_EDITOR` chooses the editor. Before touching anything, from the root session run `ps -o user,args -C nano`, which shows which account it's running with and which file it has open. First note what you expect. Then change «martes» to «jueves» (Tuesday to Thursday), save and exit.
6. Ask for the page with `wget -qO- http://127.0.0.1:8044/`. Does it show the new notice? Why?
7. **Request 1.** Look at the service's process number with `systemctl show -p MainPID turnos.service`. Make the request as Teo, and look at the number and the page again. What changed?
8. **The ones that mustn't go through.** Make requests 3 to 10 as Teo and fill in the last column of the table. sudo remembers the password for fifteen minutes, so it won't ask for it every time. If 10 opens a root shell, type `exit` and go back to part 2: your rule hands over everything.
9. Without sudo, as Teo, try to write to the file: `echo x >> /srv/turnos/avisos.txt`. What does that tell you about what the rule lends?

   With saved output: **output C** for steps 5 to 9. It comes from a container, where systemd isn't running: request 1 gets past sudo and `systemctl` fails afterwards. It's enough to see that sudo allowed it, not that the service restarted.
10. Answer: if Teo were also in the `sudo` group, which rows would change? Which command would show you? Don't do it: write it, and compare it with **output D**.

**To pick up again:** save the complete table and the output of `sudo -l -U teo`. The rule stays installed; you can close the root session on the other console.

## 4. Four rules on paper (25 min)

Fictional case. On the scale's machine there are four rules, written by different people. **They're reviewed on paper: don't install them or test them on any machine.** You already know what to look for, and testing a rule that hands over too much means opening that permission.

| | The rule | What it was written for |
| --- | --- | --- |
| A | `rocio ALL=(root) /usr/bin/tail -n 50 /var/log/balanza/*` | For Rocío to read the latest entries of the log, `/var/log/balanza/balanza.log` |
| B | `irupe ALL=(root) ALL, !/usr/bin/su, !/usr/bin/bash` | For Irupé to shut down or restart the machine, without opening a root shell |
| C | `lautaro ALL=(root) /usr/bin/nano /etc/balanza/equivalencias.conf` | For Lautaro to correct that file, which is root's |
| D | `teo ALL=(root) /home/teo/herramientas/limpiar-fotos.sh` | For Teo to delete the old photos in `/srv/fotos`, which belong to the `balanza` account |

The log belongs to the `balanza` account, which can read it. Only root writes in `/etc/balanza`.

1. For each one write, in one sentence: what else it hands over, and which of the three questions from the second reading shows it (what else matches, what else the program can do, who can change it).
2. Correct it. Write the new rule and, if needed, what has to change besides the rule. There may be more than one good solution.
3. Next to each correction, write a request that has to go through and one that mustn't.
4. In which of the four could the task be solved without sudo? With what?

**To pick up again:** save the four corrections.

## 5. Your machine's setuid programs (25 min)

1. How many do you expect to find, and which ones? Note at least three names. Then:

   ```sh
   sudo find / -xdev -type f -perm /6000 -printf '%M %u:%g %p\n'
   ```

   With saved output: **output E**.
2. For each one, look up the package with `dpkg -S` and the path. Build a table: path, whether it's setuid or setgid and whose, package, what it's for, and your decision (leave it, find out or take the permission off). To know what a program does, `man` and its name.
3. At least one isn't brought by any package: the one in `/usr/local/bin`. Find it and answer: what may have put it there? Look for it in `vivero.sh`. What would you have done if you didn't know where it came from?
4. It's a copy of `true`, a program that does nothing, put there for this practice. Take the permission off with `sudo chmod u-s` and its path, note what you expect to see and repeat the search.
5. Choose a package from your table and run `sudo dpkg -V` with its name. What does that output check and what doesn't it?

   With saved output, steps 4 and 5 are at the end of **output E**.
6. Don't take the permission off the others. Choose one that isn't used on your machine and write what you'd check before taking it off, and when you'd look at it again.
7. Copy your tables outside the virtual machine and clean up with `sudo bash vivero.sh borrar`. Check with `sudo visudo -c` and `getent passwd teo` that nothing is left. What do you expect each one to show?

**To pick up again:** save the table of programs.

## 6. The planetarium (20 min)

**No help.** On paper. Fictional case. At a municipal planetarium, Lucio runs the shows and maintains the program that moves the projector. Sometimes it hangs and has to be restarted. **Example listings**, made up for the case:

```text
$ sudo -l -U lucio
User lucio may run the following commands on cupula:
    (root) /usr/bin/systemctl restart proyector.service

$ grep -E '^(User|ExecStart)=' /etc/systemd/system/proyector.service
ExecStart=/home/lucio/proyector/iniciar.py

$ sudo find / -xdev -type f -perm /6000 -printf '%M %u:%g %p\n'
-rwsr-xr-x root:root /opt/cupula/girar
-rwsr-xr-x root:root /usr/bin/passwd
-rwsr-xr-x root:root /usr/bin/su
-rwsr-xr-x root:root /usr/bin/sudo
```

`ExecStart` is the program that starts the service. If the unit doesn't say `User=`, systemd runs it as root. `girar` turns the dome, doesn't come from any package and is only used by Renata, the technician.

1. The manager says: “Lucio's rule is perfect: the command and the arguments are exact”. Does it hand over anything more than a restart? Which item in the listings shows it?
2. Propose a fix with which Lucio can still maintain his program and restart it. Does the rule have to change?
3. What do you do with `girar`? Write which permission is left, for whom, and what you'd find out first.
4. Write two tests for your fix in question 2: one that has to go through and one that mustn't.
5. Which fact that isn't in the listings would make you change one of your answers?

## Saved output

They come from a run of this lab in a disposable Debian 13 container, with the solution's rule. Don't open them before writing your predictions. A script typed the passwords and changed the notice, so the password prompts don't appear. The page was requested with Python, the commands are as the practice writes them and `[...]` marks what was shortened.

**Output A.** The case just created.

```text
$ ls -l /srv/turnos /usr/local/lib/turnos
/srv/turnos:
total 8
-rw-r--r-- 1 turnos turnos 47 Dec 23 20:44 avisos.txt
-rw-r--r-- 1 turnos turnos 37 Dec 23 20:44 plantilla.txt

/usr/local/lib/turnos:
total 4
-rw-r--r-- 1 root root 877 Dec 23 20:44 turnos.py
$ ls -ld /srv/turnos
drwxr-xr-x 2 root root 4096 Dec 23 20:44 /srv/turnos
$ wget -qO- http://127.0.0.1:8044/
Turnos de riego
- 7:00 invernadero norte
- 18:30 almácigos

Avisos
El martes no se riega el vivero sur: hay poda.
```

**Output B.** The rule installed.

```text
$ sudo visudo -c
/etc/sudoers: parsed OK
/etc/sudoers.d/README: parsed OK
/etc/sudoers.d/turnos-teo: parsed OK
$ sudo -l -U teo
Matching Defaults entries for teo on localhost:
    env_reset, mail_badpass,
    secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin,
    use_pty

User teo may run the following commands on localhost:
    (root) /usr/bin/systemctl restart turnos.service
    (turnos) sudoedit /srv/turnos/avisos.txt
```

```text
$ sudo bash check.sh instalada
[...]
lo deja  lo pide la tarea  pedido
sí       sí                sudo systemctl restart turnos.service
sí       sí                sudoedit -u turnos /srv/turnos/avisos.txt
no       no                sudo systemctl stop turnos.service
no       no                sudo systemctl restart ssh.service
no       no                sudo systemctl restart turnos.service ssh.service
no       da lo mismo       sudo systemctl restart turnos
no       no                sudoedit -u turnos /srv/turnos/plantilla.txt
no       no                sudoedit /srv/turnos/avisos.txt
no       no                sudo -u turnos cat /srv/turnos/avisos.txt
no       no                sudo bash

[...]
BIEN     coincide con la tarea en estos 10 pedidos. No prueba los que no están en la lista.
```

**Output C.** The requests with Teo's account. The editor is a script from the test that shows which account it runs with and which file it opened. Since systemd isn't running there, the program was started again by hand, before trying request 1.

```text
teo$ sudoedit -u turnos /srv/turnos/avisos.txt
el editor corre como teo y abre /var/tmp/avisosQowCsV2v.txt
-rw------- 1 teo teo 47 Dec 23 20:44 /var/tmp/avisosQowCsV2v.txt
$ cat /srv/turnos/avisos.txt
El jueves no se riega el vivero sur: hay poda.
$ ls -l /srv/turnos/avisos.txt
-rw-r--r-- 1 turnos turnos 47 Dec 23 20:44 /srv/turnos/avisos.txt
$ wget -qO- http://127.0.0.1:8044/ | tail -n1
El martes no se riega el vivero sur: hay poda.
[the program, started again by hand]
$ wget -qO- http://127.0.0.1:8044/ | tail -n1
El jueves no se riega el vivero sur: hay poda.
teo$ sudo systemctl restart turnos.service
System has not been booted with systemd as init system (PID 1). Can't operate.
Failed to connect to system scope bus via local transport: Host is down
teo$ sudo systemctl stop turnos.service
Sorry, user teo is not allowed to execute '/usr/bin/systemctl stop turnos.service' as root on localhost.
teo$ sudo systemctl restart ssh.service
Sorry, user teo is not allowed to execute '/usr/bin/systemctl restart ssh.service' as root on localhost.
teo$ sudo systemctl restart turnos.service ssh.service
Sorry, user teo is not allowed to execute '/usr/bin/systemctl restart turnos.service ssh.service' as root on localhost.
teo$ sudo systemctl restart turnos
Sorry, user teo is not allowed to execute '/usr/bin/systemctl restart turnos' as root on localhost.
teo$ sudoedit -u turnos /srv/turnos/plantilla.txt
Sorry, user teo is not allowed to execute 'sudoedit /srv/turnos/plantilla.txt' as turnos on localhost.
teo$ sudoedit /srv/turnos/avisos.txt
Sorry, user teo is not allowed to execute 'sudoedit /srv/turnos/avisos.txt' as root on localhost.
teo$ sudo -u turnos cat /srv/turnos/avisos.txt
Sorry, user teo is not allowed to execute '/usr/bin/cat /srv/turnos/avisos.txt' as turnos on localhost.
teo$ sudo bash
Sorry, user teo is not allowed to execute '/usr/bin/bash' as root on localhost.
teo$ echo x >> /srv/turnos/avisos.txt
sh: 1: cannot create /srv/turnos/avisos.txt: Permission denied
```

**Output D.** The same rule, with Teo in the `sudo` group.

```text
$ sudo -l -U teo
Matching Defaults entries for teo on localhost:
    env_reset, mail_badpass,
    secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin,
    use_pty

User teo may run the following commands on localhost:
    (ALL : ALL) ALL
    (root) /usr/bin/systemctl restart turnos.service
    (turnos) sudoedit /srv/turnos/avisos.txt
```

```text
$ sudo bash check.sh instalada
[...]
lo deja  lo pide la tarea  pedido
sí       sí                sudo systemctl restart turnos.service
sí       sí                sudoedit -u turnos /srv/turnos/avisos.txt
sí       no                sudo systemctl stop turnos.service
sí       no                sudo systemctl restart ssh.service
sí       no                sudo systemctl restart turnos.service ssh.service
sí       da lo mismo       sudo systemctl restart turnos
sí       no                sudoedit -u turnos /srv/turnos/plantilla.txt
sí       no                sudoedit /srv/turnos/avisos.txt
sí       no                sudo -u turnos cat /srv/turnos/avisos.txt
sí       no                sudo bash
[...]
```

**Output E.** The setuid and setgid programs, and what `dpkg -S` answers for each one.

```text
$ sudo find / -xdev -type f -perm /6000 -printf '%M %u:%g %p\n'
-rwxr-sr-x root:shadow /usr/bin/chage
-rwsr-xr-x root:root /usr/bin/chfn
-rwsr-xr-x root:root /usr/bin/chsh
-rwxr-sr-x root:shadow /usr/bin/expiry
-rwsr-xr-x root:root /usr/bin/gpasswd
-rwsr-xr-x root:root /usr/bin/mount
-rwsr-xr-x root:root /usr/bin/newgrp
-rwsr-xr-x root:root /usr/bin/passwd
-rwxr-sr-x root:_ssh /usr/bin/ssh-agent
-rwsr-xr-x root:root /usr/bin/su
-rwsr-xr-x root:root /usr/bin/sudo
-rwsr-xr-x root:root /usr/bin/umount
-rwsr-xr-x root:root /usr/lib/openssh/ssh-keysign
-rwsr-xr-x root:root /usr/local/bin/turnos-ayuda
-rwxr-sr-x root:shadow /usr/sbin/unix_chkpwd
```

```text
passwd: /usr/bin/chage
passwd: /usr/bin/chfn
passwd: /usr/bin/chsh
passwd: /usr/bin/expiry
passwd: /usr/bin/gpasswd
mount: /usr/bin/mount
login: /usr/bin/newgrp
passwd: /usr/bin/passwd
openssh-client: /usr/bin/ssh-agent
util-linux: /usr/bin/su
sudo: /usr/bin/sudo
mount: /usr/bin/umount
openssh-client: /usr/lib/openssh/ssh-keysign
dpkg-query: no path found matching pattern /usr/local/bin/turnos-ayuda
libpam-modules-bin: /usr/sbin/unix_chkpwd
```

Then, the permission taken off and `dpkg -V`. `missing` is a file the package brings and that isn't there: that image comes without documentation or translations. On an ordinary virtual machine it shouldn't happen.

```text
$ sudo chmod u-s /usr/local/bin/turnos-ayuda
$ ls -l /usr/local/bin/turnos-ayuda
-rwxr-xr-x 1 root root 43432 Dec 23 20:44 /usr/local/bin/turnos-ayuda
$ sudo dpkg -V sudo
missing     /usr/share/doc/sudo/CONTRIBUTING.md
missing     /usr/share/doc/sudo/CONTRIBUTORS.md.gz
[...]
```

**Output F.** The broken copy from part 2. In the test it was in another folder; here it has the path from the practice.

```text
$ sudo visudo -cf trabajo/rota
trabajo/rota:1:16: expected a fully-qualified path name
teo ALL=(root) systemctl restart turnos.service
               ^~~~~~~~~
```
