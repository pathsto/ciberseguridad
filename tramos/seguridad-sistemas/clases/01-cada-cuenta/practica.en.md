---
original: b651efc7c230
---
# The nursery, account by account

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it in two sessions, the best place to break is the end of part 2.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

**Choose a route** and note it down:

- **With a virtual machine:** one of yours, with Debian 13 and an account that can use `sudo`. You do everything. Don't use a machine from work or one someone else uses: the lab creates accounts and deletes them.
- **With saved output:** you write the same commands and the same predictions, and where it says “run” you read the output named there, at the end of the practice or in the `ejemplo` folder. It's real output from this lab. Next to each result write “read”, not “ran”.

Don't open the saved output before writing your prediction.

**If something fails,** don't go on to the next step. Note the command and the message, and look at “If something fails” in the README. At any point, `sudo bash vivero.sh borrar` removes what the lab created and you can start again.

## 1. Read and prepare (30 min)

1. Read [§8.4.4 of The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.user-group-databases.html), “Disabling an Account”. Note which sentence says `passwd -l` isn't enough and what has to be added. The text is missing a space: where it says `chage -E 1user`, it should be `chage -E 1 user`. The handbook also counts changing the shell as a way of disabling the account. Compare that sentence with what you saw in reading 2.
2. Read [§6.2 of the ANSSI guide](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), “Accounts”, pages 34 to 36. Write recommendations R30, R34 and R35 in your own words. Which command does the guide suggest for locking an account, and what does each of its two options do?
3. If you have a virtual machine, take a snapshot (a copy of its state, to go back to). Then install what's missing:

   ```sh
   sudo apt install openssh-server openssh-client python3
   ```

   Once installed, `openssh-server` starts by itself. The practice uses a separate server, which listens only within the machine itself, so turn off the general one with `sudo systemctl disable --now ssh.service`. **Don't turn it off if you get into your virtual machine over SSH**: it would lock you out.
4. Get the lab inside the virtual machine and go into its folder. `tar` unpacks and `cd` changes folder:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/01-cada-cuenta
   ```

   With saved output, download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) on your computer and open that same folder.
5. **The before picture.** Save the names of the accounts already there. `cut` keeps the first field and `sort` puts them in order:

   ```sh
   mkdir -p trabajo
   getent passwd | cut -d: -f1 | sort > trabajo/antes.txt
   ```

   Count them with `wc -l trabajo/antes.txt`. Almost all belong to the system and its packages: they go in your table as a single line, with that reason.
6. Before running it, read `vivero.sh`: it creates accounts on your machine, and it's worth knowing what a script that will run as root does. Then:

   ```sh
   sudo bash vivero.sh crear
   ```

**To pick up again:** save your notes from the two readings and `trabajo/antes.txt`.

## 2. The table (40 min)

Fictional case. `lista.csv` is Irupé's list: account, person responsible, reason and last day of work, if there is one. Open it with `cat lista.csv`.

1. **The prediction.** From the list alone, write for each account whether you expect it to exist, whether its password will be usable or locked, and whether the account will be expired. Think about what fits a person, a service and someone whose last day has passed.
2. **From the machine to the list.** See which accounts appeared. `comm -13` shows the lines that are only in the second file:

   ```sh
   getent passwd | cut -d: -f1 | sort > trabajo/despues.txt
   comm -13 trabajo/antes.txt trabajo/despues.txt
   ```

   Compare with the list in both directions. Which one is on only one of the two sides? Look at the full lines with `getent passwd name`. Which would have been missed with a filter on UIDs from 1000 up?

   With saved output: `ejemplo/antes.txt`, `ejemplo/despues.txt` and `ejemplo/passwd.txt`.
3. **The state.** For each account that exists, run `sudo passwd -S name` and `sudo chage -l name`. Then look for SSH keys in all the home folders:

   ```sh
   sudo find /home -name authorized_keys -printf '%u %p\n'
   ```

   With saved output: `ejemplo/estado.txt`.
4. Write the table in `trabajo/tabla.csv` with an editor, for example `nano trabajo/tabla.csv`. One line per account and seven columns separated by semicolons:

   ```text
   cuenta;responsable;motivo;situacion;contrasena;vencimiento;prueba
   ```

   They're account, person responsible, reason, situation, password, expiry and test. The checker also accepts the values in English:

   - `situacion`: `ok`, `extra`, `missing` or `no owner`. **Extra** is an account that exists and today has no reason in force, whether open or closed.
   - `contrasena`: `usable` or `locked`. If the account doesn't exist, `-`.
   - `vencimiento`: `never expires`, `expires` (it has a future date) or `expired`. If it doesn't exist, `-`.
   - `prueba`: the command and what it showed, in a few words.
   - Where there's no person responsible or no reason, `-`. Don't make it up.
5. Note what you expect the checker to say and run `sudo bash check.sh`. With saved output, `bash check.sh ejemplo`, if you have Python 3. It points at what to review, in Spanish, and doesn't give the answer: `REVISAR` (review) is followed by the account and the column, and `BIEN` means the table matches.
6. With the table in hand, answer: which of these accounts could someone who shouldn't get in with today? Which one looks open in one command and is closed?

**To pick up again:** save `trabajo/tabla.csv` and your two answers.

## 3. Close an account and try the doors (45 min)

The script creates the account `prueba`, with a password and an SSH key, and starts an SSH server that listens only on `127.0.0.1`, the address a machine uses to talk to itself. The key is of the ECDSA P-384 type. It's a choice for now: P-384 isn't post-quantum, meaning it isn't designed to withstand a quantum computer, and it will have to be replaced.

1. Run `sudo bash vivero.sh prueba` and look at the password with `cat trabajo/contrasena.txt`. It's practice data: don't use it anywhere else.
2. These are the three doors. The first and the third ask you for the password; nothing shows on the screen as you type it. `ssh -F` says which configuration file to use, `su` switches accounts on the same machine, and `id -un` shows which account you ended up with:

   ```sh
   ssh -F trabajo/ssh_config con-contrasena 'id -un'
   ssh -F trabajo/ssh_config con-clave 'id -un'
   su - prueba -c 'id -un'
   ```

   `con-contrasena` is with the password and `con-clave`, with the key.

3. **The prediction.** Copy this table and fill it all in, “gets in” or “no”, before trying the second row:

   | State of `prueba` | Password over SSH | Key over SSH | `su` |
   | --- | --- | --- | --- |
   | 1. Just created | | | |
   | 2. Password locked | | | |
   | 3. Locked and expired | | | |
   | 4. Expired, with the password unlocked | | | |

4. **Row 1.** Try the three doors. All three have to open: if one fails, sort it out before going on, because what follows wouldn't prove anything.
5. **Row 2.** Lock the password with `sudo passwd -l prueba`. Look at `sudo passwd -S prueba` and `sudo chage -l prueba`, and try all three.
6. **An open session.** In another window, or in another console of the virtual machine (Alt+F2), go into the lab folder, run `ssh -F trabajo/ssh_config con-clave` and leave it open.
7. **Row 3.** In the first one, run `sudo usermod -e 1 prueba`. Note what you expect from the open session and type `id -un` there. Then try the three doors.
8. **Row 4.** Unlock the password with `sudo passwd -u prueba` and try all three. What is this row for, if the third already showed everything closed?
9. Read the server's log with `sudo cat /var/lib/vivero-quintral/sshd.log`. Find a sign-in with a key rejected because of the account and one rejected because of the password. Which line tells them apart?
10. Cut off the session that was left open with `sudo pkill -KILL -u prueba`. Note first what you expect to see in the other window.

With saved output: **output A** for the rows, **B** for the open session and **C** for the log.

**To pick up again:** save the table with your predictions and the results. If you restarted the virtual machine, `sudo bash vivero.sh servidor` starts the practice server again.

## 4. Before deleting (25 min)

`prueba` is no longer needed and will be deleted. It left files.

1. Note its number, with `id -u prueba`, and which folders you expect to find its files in. Look for them:

   ```sh
   sudo find / -path /proc -prune -o -user prueba -printf '%U %u %p\n'
   ```

   Which ones are outside `/home/prueba`? Next to each one write what you'd do: hand it to someone else, store it or delete it.
2. **On purpose, delete the account without settling them**, to see what happens: `sudo userdel prueba`. If it answers that a process is using it, end its sessions again. Note what you expect from `ls -l /srv/vivero-quintral` and check it.
3. Run the same search with `-nouser` instead of `-user prueba`. Do the same ones show up? Why does `-user prueba` no longer work?
4. An account on the list is missing. Create it, and note first which number you expect it to get:

   ```sh
   sudo useradd -m -s /bin/bash -c 'Teo Maidana' teo
   id -u teo
   ls -l /srv/vivero-quintral
   ```

   `-m` creates the home folder, `-s` picks the shell and `-c` is the comment. Whose is `notas.txt` now, which only its owner could read? Who decided it?

   If `teo` got another number on your machine, it's because there was already an account with a higher one. The files still have no owner, and the risk is left for another account: note it down and go on with output D.
5. Fix it: give `notas.txt` to whoever it belongs to with `sudo chown irupe: /srv/vivero-quintral/notas.txt`, and decide what you do with the one in `/var/tmp`.

With saved output: **output D**.

**To pick up again:** save both searches and the `ls -l` from before and after creating `teo`.

## 5. Put the nursery in order (15 min)

1. One of the extra accounts is still open. Close it completely with a single command, and write which test shows it's closed. You don't have its key to try to get in: what does what you saw with `prueba` still let you say, and what doesn't it?
2. Don't delete it yet. Which file of its is there in `/srv/vivero-quintral`, and who would you ask about it?
3. You asked about `etiquetas`. Irupé answers: “We returned that printer in August”. Does anything change in your table? Write what you'd do and in what order, without doing it. The list is corrected when Irupé corrects it: for now, leave that line as it is.
4. Update `trabajo/tabla.csv` with the current state: two lines change. Note what you expect and run `sudo bash check.sh`. With saved output, correct the table on paper and compare it with the solution: `ejemplo` holds the starting state.
5. Copy your table outside the virtual machine and clean up: `sudo bash vivero.sh borrar`, and then `sudo userdel -r teo`, which you created. Compare the accounts with `trabajo/antes.txt`. What do you expect `comm -13` to show?

**To pick up again:** save the final table and the last comparison.

## 6. The clock workshop (20 min)

**No help.** On paper. Fictional case. A workshop restores tower clocks. Its machine accepts SSH sign-ins with a password or a key. **Sample listing**, put together for the case. Today is Tuesday 10 November 2026, 10 in the morning.

| On the list | Person responsible | Reason | Last day |
| --- | --- | --- | --- |
| `mirta` | Mirta Olguín | Owner of the workshop | |
| `ramiro` | Ramiro Paz | Apprentice | 10 November |
| `copias` | Mirta Olguín | Receives the backup of the photos every night, from another computer | |

| Account on the machine | `passwd -S` | `Account expires` | Has `authorized_keys` | Files |
| --- | --- | --- | --- | --- |
| `mirta` | `P` | never | Yes | 2100 |
| `ramiro` | `P` | Nov 11, 2026 | No | 85 |
| `copias` | `L` | never | Yes | 9400 |
| `sergio` | `L` | never | No | 340, in `/srv/planos` |

1. Which accounts can get in today, and by which route? And the day after tomorrow?
2. Someone suggests: “Everything that shows `L` is already closed. Let's expire it too, so it's all even”. What breaks? How can you tell from these two tables?
3. What do you do with `sergio`, and in what order?
4. Which fact that isn't in the tables would make you change one of your answers?

## Saved output

It's from a run of this lab in a throwaway Debian 13 container. `systemctl`, the second console with Alt+F2 and the `wget` download weren't tested there. Don't open it before writing your predictions. The passwords were typed by a script, so the prompts don't show. The commands are as the practice writes them, and the spaces in `chage` are shortened.

**Output A.** The four rows.

```text
1. Just created
$ sudo passwd -S prueba
prueba P 2026-12-23 0 99999 7 -1
$ sudo chage -l prueba | grep 'Account expires'
Account expires : never
$ ssh -F trabajo/ssh_config con-contrasena 'id -un'
prueba
$ ssh -F trabajo/ssh_config con-clave 'id -un'
prueba
$ su - prueba -c 'id -un'
prueba

2. Password locked
$ sudo passwd -S prueba
prueba L 2026-12-23 0 99999 7 -1
$ sudo chage -l prueba | grep 'Account expires'
Account expires : never
$ ssh -F trabajo/ssh_config con-contrasena 'id -un'
prueba@127.0.0.1: Permission denied (publickey,password).
$ ssh -F trabajo/ssh_config con-clave 'id -un'
prueba
$ su - prueba -c 'id -un'
su: Authentication failure

3. Locked and expired
$ sudo passwd -S prueba
prueba L 2026-12-23 0 99999 7 -1
$ sudo chage -l prueba | grep 'Account expires'
Account expires : Jan 02, 1970
$ ssh -F trabajo/ssh_config con-contrasena 'id -un'
prueba@127.0.0.1: Permission denied (publickey,password).
$ ssh -F trabajo/ssh_config con-clave 'id -un'
Your account has expired; please contact your system administrator.
Connection closed by 127.0.0.1 port 2222
$ su - prueba -c 'id -un'
su: Authentication failure

4. Expired, with the password unlocked
$ sudo passwd -S prueba
prueba P 2026-12-23 0 99999 7 -1
$ sudo chage -l prueba | grep 'Account expires'
Account expires : Jan 02, 1970
$ ssh -F trabajo/ssh_config con-contrasena 'id -un'
Your account has expired; please contact your system administrator.
Connection closed by 127.0.0.1 port 2222
$ ssh -F trabajo/ssh_config con-clave 'id -un'
Your account has expired; please contact your system administrator.
Connection closed by 127.0.0.1 port 2222
$ su - prueba -c 'id -un'
Your account has expired; please contact your system administrator.
su: Authentication failure
```

**Output B.** The session opened before the account expired, which ended with `id -un` three seconds after the `usermod`.

```text
$ id -un
prueba
```

**Output C.** The server's log in rows 3 and 4, from when the account expired. There's one attempt over SSH with the password and one with the key in each row; `su` doesn't go through this server.

```text
Failed password for prueba from 127.0.0.1 port 47774 ssh2
Connection closed by authenticating user prueba 127.0.0.1 port 47774 [preauth]
Access denied for user prueba by PAM account configuration [preauth]
Failed password for prueba from 127.0.0.1 port 50090 ssh2
Access denied for user prueba by PAM account configuration [preauth]
Access denied for user prueba by PAM account configuration [preauth]
```

**Output D.** The files, before and after deleting.

```text
$ id -u prueba
1004
$ sudo find / -path /proc -prune -o -user prueba -printf '%U %u %p\n'
1004 prueba /home/prueba
1004 prueba /home/prueba/.ssh
1004 prueba /home/prueba/.ssh/authorized_keys
1004 prueba /home/prueba/.bash_logout
1004 prueba /home/prueba/.bashrc
1004 prueba /home/prueba/.profile
1004 prueba /var/tmp/prueba-copia.txt
1004 prueba /srv/vivero-quintral/notas.txt
$ sudo userdel prueba
$ ls -l /srv/vivero-quintral
total 12
-rw-r--r-- 1 nahuel nahuel 27 Dec 23 19:48 macetas.txt
-rw------- 1   1004   1004 19 Dec 23 19:48 notas.txt
-rw-r--r-- 1 turnos turnos 34 Dec 23 19:48 turnos.txt
$ sudo find / -path /proc -prune -o -nouser -printf '%U %u %p\n'
1004 1004 /home/prueba
1004 1004 /home/prueba/.ssh
1004 1004 /home/prueba/.ssh/authorized_keys
1004 1004 /home/prueba/.bash_logout
1004 1004 /home/prueba/.bashrc
1004 1004 /home/prueba/.profile
1004 1004 /var/tmp/prueba-copia.txt
1004 1004 /srv/vivero-quintral/notas.txt
$ sudo useradd -m -s /bin/bash -c 'Teo Maidana' teo
$ id -u teo
1004
$ ls -l /srv/vivero-quintral
total 12
-rw-r--r-- 1 nahuel nahuel 27 Dec 23 19:48 macetas.txt
-rw------- 1 teo    teo    19 Dec 23 19:48 notas.txt
-rw-r--r-- 1 turnos turnos 34 Dec 23 19:48 turnos.txt
```
