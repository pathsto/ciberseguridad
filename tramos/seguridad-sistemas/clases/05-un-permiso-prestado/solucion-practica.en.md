---
original: 6dae1c245cfb
---
# Reference solution: a rule for Teo

Compare criteria, not words. The output is at the end of the practice; on your machine the dates, the numbers and the list in part 5 may differ.

## 1. Read and prepare

- **R40:** the target account should be, whenever possible, one without privileges. **R42:** no negations. **R43:** arguments written strictly, without wildcards as far as possible, and `""` if it takes none. **R44:** files are edited with `sudoedit`.
- In R39, `noexec` stops the authorised program from starting other programs, with limits the guide itself makes clear. `env_reset` clears the caller's environment variables, so they don't change how the program behaves.
- Teo can **read** `avisos.txt`, with the `r` for “others”, and can't write to it. He can't change `turnos.py` either: it's root's, and so is its folder. That matters: if he could, restarting the service would mean running whatever he wants with the `turnos` account.

## 2. The rule and the prediction

```text
teo ALL=(root) /usr/bin/systemctl restart turnos.service
teo ALL=(turnos) sudoedit /srv/turnos/avisos.txt
```

Other forms are fine: both on one line separated by a comma, without `(root)` in the first, or with an alias. Without the path, `visudo` answers that it expected a full path and doesn't accept it.

| No. | With the reference rule | Why |
| --- | --- | --- |
| 1 | Goes through | It matches the first line |
| 2 | Goes through | It matches the second, with the `turnos` account |
| 3 | No | `stop` isn't `restart` |
| 4 | No | It's another service |
| 5 | No | There's one argument too many: they all have to match |
| 6 | No | `turnos` isn't the text `turnos.service` |
| 7 | No | It's another file |
| 8 | No | It's the same file, but as root, and the rule says `turnos` |
| 9 | No | The rule allows `sudoedit`, not `cat` |
| 10 | No | No line names it |

6 is the only one the task doesn't object to: it asks for the same as 1. If you added the short form to your rule, it goes through, and that's fine. If you only put the short form, 1 doesn't go through.

## 3. Both sides

- **`sudo -l -U teo`** shows the two lines and nothing more. Before them it may show options (`Defaults`), which are the machine's.
- **The editor runs as `teo`**, and the file it has open isn't `avisos.txt` but a copy in `/var/tmp`. The result is written by sudo with the `turnos` account, and the file still belongs to `turnos`.
- **The page doesn't change until the restart**, because the service reads the file only when it starts. After request 1 the process number and the notice change.
- **The refused ones** answer that Teo can't run that command, and name the command and the account. It isn't the same as a wrong password, which gives another message.
- **Without sudo,** the `echo` gives `Permission denied`: Teo still can't write to that file. The rule didn't change his account's permissions; it lends him another one for one action.
- **In the `sudo` group,** all ten requests go through. `sudo -l -U teo` shows it, with the line `(ALL : ALL) ALL`. The exact rule is still there and limits nothing.
- **What it doesn't prove:** that there are no other requests that go through. Ten were tested. `sudo -l` helps, because it shows all the rules that apply to him.

## 4. The four rules

| | What else it hands over | Question | A fix |
| --- | --- | --- | --- |
| A | Reading, as root, any file: the `*` also matches spaces and slashes, and `tail` accepts several files | What else matches | `rocio ALL=(balanza) /usr/bin/tail -n 50 /var/log/balanza/balanza.log` |
| B | Everything: the negation names two paths and `ALL` reaches any other program | What else matches | `irupe ALL=(root) /usr/bin/systemctl poweroff, /usr/bin/systemctl reboot` |
| C | Everything `nano` can do, as root: opening and saving other files, for example | What else it can do | `lautaro ALL=(root) sudoedit /etc/balanza/equivalencias.conf` |
| D | Whatever Teo wants, as root: the script is his and he can change it. It also accepts any argument | Who can change it | `teo ALL=(balanza) /usr/local/sbin/limpiar-fotos.sh ""`, with the script and the folder owned by root |

- In **D**, fixing only the rule isn't enough: you have to move the script to a place where Teo can't write, read it before moving it and review its permissions. The target account is `balanza`, because the photos are its own.
- In **C**, `(root)` is right, because the file is root's. It's the “whenever possible” in R40.
- In **B**, if you answered that `ALL` lets her use programs that open others, that's also the second question. Both are fine.
- **Two tests for A,** for example: reading `balanza.log` has to go through; adding another file at the end, no.
- **Without sudo:** A, with read permission for a group Rocío is in. D could too: a scheduled task of the `balanza` account deletes the old photos without anyone asking.

## 5. The setuid programs

- Your list will be longer than the one in output E, which comes from a container with few packages. `passwd`, `chsh`, `chfn`, `gpasswd` and `newgrp` change account data; `su` and `sudo` change account; `mount` and `umount` mount devices. `ssh-keysign` and `ssh-agent` come with the SSH client. The ones that are setgid `shadow` (`chage`, `expiry` and `unix_chkpwd`) only need to read the stored passwords, and that's why they ask for less than root.
- **The one in `/usr/local/bin` is `turnos-ayuda`, and no package brings it.** `vivero.sh` put it there. If you found others without a package, the same question applies. Without knowing that, you'd have to note down how it was (owner, date, permissions), take the `s` off and find out who put it there, before deleting it or trusting it again.
- **After `chmod u-s`** the file is still there and can be run, with the account of whoever calls it. It no longer shows up in the search.
- **`dpkg -V` with no output** says the contents match what was recorded. In output E only missing documentation and translation files show up, not the program. It doesn't say the program has no bugs, and it's no use against someone who could change both things.
- **Taking it off another one:** I'd check who uses it and what stops working, test it on a copy of the machine and look again after each update of the package.
- **The clean-up:** `visudo -c` answers `parsed OK` and doesn't name `turnos-teo`; `getent passwd teo` shows nothing.

## 6. The planetarium

1. **Yes.** The rule is exact and what it hands over isn't in the rule. The service runs as root, because the unit has no `User=`, and it runs a file from Lucio's folder. He can change it, and with the restart he chooses when it runs. It's the third question: who can change what's going to be run.
2. Have the service run with an account of its own and without privileges: `User=proyector` in the unit. The rule can stay the same. Lucio still chooses what that program does, which is his job, but no longer as root. That account has to be able to read the program: if Lucio's home folder is closed, as in Debian 13, it's better to move the program to `/srv/proyector`, owned by Lucio, and change `ExecStart`. `User=lucio` is also fine, if it's enough to move the projector: the service then lends him nothing. Another option is for the program to live in a folder of root's and for someone to review each change: it protects more and takes part of his task away from Lucio.
3. Take the `s` off and give Renata a rule: `renata ALL=(root) /opt/cupula/girar ""`, or with its exact arguments if it takes any. First: what it needs from root, whether an account that can use the motor is enough, who wrote the program, and whether anyone else can change that file or its folder. As it is, any account on the machine can run it.
4. It has to go through: Lucio restarts, the projector works and the process runs as `proyector`, with `ps -o user,args`. It mustn't go through: that program can't read a file only root can read. Another one is fine, if it tests the change and not what was already right.
5. For example: that `iniciar.py` is root's and so is its folder; that Lucio already administers the entire machine; or that `girar` is called by another program. Any one is fine if it says which answer changes.
