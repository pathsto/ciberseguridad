---
original: 5ad0dd793b32
---
# Who gets into the cabin

The practice adds up to 190 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence demonstrates and something it doesn't.

**Choose a route** and note it down:

- **With Debian:** a virtual machine of your own running Debian 13, like the one from Computer architecture. You do everything.
- **With saved output:** if you have nowhere to run it. You read the same files, write the same predictions and use the output at the end. Next to each result write “read”, not “ran”.

Don't open the saved output before writing your prediction. The practice server listens only on `127.0.0.1`, which is your own computer, and everything stays in the `trabajo` folder. It doesn't touch your `~/.ssh` or the system's `sshd`.

**If something fails,** don't go on to the next step. Look at “If something fails” in the README and at the end of `trabajo/servidor/registro.txt`, which says why the server rejected an entry. If you can't sort it out in 15 minutes, do that part with the saved output.

The lab's names and messages are in Spanish. These are the ones you'll see:

| In the lab | Means |
| --- | --- |
| `esclusa`, `cartel`, `nivel`, `perdida` | canal lock, sign, level, lost |
| `trabajo`, `servidor`, `cliente`, `registro` | work, server, client, log |
| `tablet-mantenimiento` | maintenance tablet |
| `El servidor escucha en 127.0.0.1, puerto 2222.` | The server is listening on 127.0.0.1, port 2222. |
| `Nivel del canal: 2,14 m. La esclusa funciona.` | Canal level: 2.14 m. The lock is working. |
| `iniciar`, `recargar`, `detener`, `cancelar` | start, reload, stop, cancel |
| `El servidor volvió a leer su configuración.` | The server read its configuration again. |
| `La configuración tiene un error: no cambié nada.` | The configuration has an error: I changed nothing. |
| `bien`, `REVISAR` | fine, look at this one again |
| `Puntos para revisar: 3 de 8` | points to look at again: 3 of 8 |
| `Todo coincide` | everything matches |

## 1. Meet the server and get in (40 min)

1. On your virtual machine, install what's needed and download the repository:

   ```sh
   sudo apt install openssh-server git
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/seguridad-sistemas/labs/04-claves-de-ssh
   ```

   `openssh-server` brings the `sshd` program and also starts a server on the virtual machine's port 22. If you don't use it, turn it off with `sudo systemctl disable --now ssh`. The practice uses another one, separately.
2. Create the cabin's server:

   ```sh
   bash crear.sh
   ```

   Everything runs as your user. In real life, `trabajo/servidor` would be in the cabin, and the rest, on each person's computer. Read `trabajo/servidor/sshd_config`: each line is an option and its value.
3. **The fingerprint, by another route.** Imagine you're in the cabin, in front of the screen, and write down the server's fingerprint. `-l` asks for the fingerprint and `-f` says which file it's from:

   ```sh
   ssh-keygen -lf trabajo/servidor/clave_host.pub
   ```

   The number at the start is the size, and the type is at the end.
4. **Renata's key.** Now you're Renata, at home. Create her key pair:

   ```sh
   ssh-keygen -t ecdsa -b 384 -C renata -f trabajo/renata
   ```

   `-t` is the type and `-b` the size: together they ask for P-384. `-C` is the comment and `-f`, the file. It asks for a passphrase twice and doesn't show it while you type. Make one up from several words that you don't use anywhere else.
5. Look at the permissions with `ls -l trabajo`. Who can read `renata`? And `renata.pub`?
6. Authorise the public key. `>>` adds to the end of the file; with a single `>` you'd erase what was there:

   ```sh
   cat trabajo/renata.pub >> trabajo/servidor/authorized_keys
   ```

7. **The prediction.** Write which two things `ssh` is going to ask and in what order. Then get in:

   ```sh
   ssh -F trabajo/cliente.conf -i trabajo/renata esclusa
   ```

   `-F` uses the practice's configuration, where `esclusa` is a short name for `127.0.0.1` and its port. `-i` says with which key. When it asks whether you want to continue, **paste the fingerprint you wrote down** instead of typing `yes`.
8. You're in another session, with your same account and in your home folder: that's why it looks almost the same. To notice the difference, run `echo $SSH_CONNECTION`. Inside the session it shows the connection's addresses and ports. Leave with `exit` and run it again.
9. Get in again. What did it ask this time? Find the reason in `trabajo/known_hosts`.
10. **Which methods were used.** `-v` makes `ssh` report each step. `true` is a command that does nothing, and `2>&1 |` passes everything to `grep`, which keeps the lines we're after:

    ```sh
    ssh -v -F trabajo/cliente.conf -i trabajo/renata esclusa true 2>&1 | grep 'kex: \(algorithm\|host\)'
    ssh -Q key-sig
    ```

    The second one lists the signatures your `ssh` knows. Which part of the connection is post-quantum and which isn't? Is there any ML-DSA signature, which would appear as `mldsa`?

With saved output: **output A**.

**To pick up again:** save the fingerprint, your predictions and the output. Don't delete `trabajo`: you'll use it until part 5. If you turn off the virtual machine, when you come back run `bash servidor.sh iniciar` in the lab folder.

## 2. Two readings (20 min)

1. In [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html), look for **“AUTHORIZED_KEYS FILE FORMAT”**. Read the beginning and the options `command`, `expiry-time` and `restrict`. Answer:
   - What does the server use the comment at the end of the line for?
   - If there's a `command`, what happens to the command the client asked for? Where is it left?
   - What does the page warn about forwarding when there's only `command`?
   - In which time zone is the `expiry-time` date read? How is that changed?
2. In [The Debian Administrator's Handbook, §9.2.1](https://debian-handbook.info/browse/en-US/stable/sect.remote-login.html), read “Key-Based Authentication” and the box “Protection of the private key”. Answer:
   - Someone copied a private key that had a passphrase. Which two things does it recommend doing?
   - The handbook creates the key with `ssh-keygen -t rsa`. What changes in this class and why?

**To pick up again:** save your answers.

## 3. The sign's key (40 min)

1. Create the sign's key. `-N ''` leaves it without a passphrase, because nobody is on the dock to type it:

   ```sh
   ssh-keygen -t ecdsa -b 384 -N '' -C cartel -f trabajo/cartel
   cat trabajo/cartel.pub >> trabajo/servidor/authorized_keys
   ```

2. You're going to try two attempts. Notice what each one is after:

   ```sh
   ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa 'echo hola'
   ```

   It asks to run a command that isn't the level one.

   ```sh
   ssh -F trabajo/cliente.conf -i trabajo/cartel -W 127.0.0.1:2222 esclusa < /dev/null
   ```

   `-W` asks to reach another port, through the cabin. Here we use the practice server's own, because it's already running: if the corridor opens, it answers with its name, `SSH-2.0-OpenSSH…`. `< /dev/null` means you send it nothing.
3. **The prediction.** Complete the table before trying:

   | The sign's line | `'echo hola'` | `-W` |
   | --- | --- | --- |
   | A. No options | | |
   | B. Only `command` | | |
   | C. Only `restrict` | | |
   | D. `restrict` and `command` | | |

4. Try both attempts with the line as it is: that's row A.
5. Find the full path of the script that shows the level with `realpath nivel.sh`. Open the file with `nano trabajo/servidor/authorized_keys` and find the line ending in `cartel`. At the beginning, before `ecdsa-sha2`, write the option and a space, with your path:

   ```text
   command="bash /home/you/…/nivel.sh" ecdsa-sha2-nistp384 AAAA…
   ```

   It's a single line, even if the screen shows it across several. Save with Ctrl+O and Enter, and leave with Ctrl+X. There's no need to reload anything. Repeat both attempts: that's row B.
6. Do the same with row C, `restrict` instead of `command`, and with D, `restrict,command="…"`. No spaces around the comma.
7. With row D in place, ask for a terminal with `-t` and read what it answers:

   ```sh
   ssh -t -F trabajo/cliente.conf -i trabajo/cartel esclusa
   ```

8. **The expiry.** `date` works out dates in the format you need:

   ```sh
   date -d yesterday +%Y%m%d
   date -d '+30 days' +%Y%m%d
   ```

   Add `,expiry-time="…"` after the `command`, first with **yesterday's** date. Predict what the sign sees. Then try it and look for the reason in the server's log:

   ```sh
   ssh -F trabajo/cliente.conf -o BatchMode=yes -i trabajo/cartel esclusa
   grep expired trabajo/servidor/registro.txt | tail -n 1
   ```

   `BatchMode=yes` keeps `ssh` from asking anything, as on the dock, where nobody is around. Who learns the reason, the client or the server?
9. Change the date to the one 30 days from now and check that the level comes back. What has to happen in real life before that time is up?

With saved output: **output B**.

**To pick up again:** save the table and the sign's final line. What's in `trabajo` stays.

## 4. Close the password (40 min)

You'll need **two terminals**, both in the lab folder. On a virtual machine without a desktop, Alt+F2 opens another console and Alt+F1 goes back to the first.

1. This client only offers a password. `-o` changes an option just this once: that the only method is `password`, that it doesn't use keys and that it asks only once. Predict whether it will ask and run:

   ```sh
   ssh -F trabajo/cliente.conf -o PreferredAuthentications=password \
       -o PubkeyAuthentication=no -o NumberOfPasswordPrompts=1 esclusa
   ```

   **Don't type your password:** press Enter. This server runs as your user, can't check passwords and rejects any of them. What we're looking at is whether it asks. In the final message, in brackets, are the methods it accepts.
2. Look at what applies now. `sshd` has to be called by its full path, and `"$PWD/…"` completes the file's:

   ```sh
   /usr/sbin/sshd -T -f "$PWD/trabajo/servidor/sshd_config" | grep -E '^(password|kbdinteractive|pubkey)authentication'
   ```

3. **The safety net.** In the second terminal, get in as Renata and leave that session open. In the first, prepare the way back:

   ```sh
   bash vuelta.sh 20
   ```

   It copies the configuration and puts it back by itself in 20 minutes, if you don't cancel it first.
4. With `nano trabajo/servidor/sshd_config`, change `PasswordAuthentication yes` to `no`. Predict what `sshd -T` will say. Then reload and look at it:

   ```sh
   bash servidor.sh recargar
   ```

5. Did it give what you expected? Find which file is winning and why. Correct it, reload and look again.
6. Repeat the client from point 1. It no longer asks for a password. Read the methods in brackets: is there any left besides `publickey`? Add the missing line to `sshd_config`, reload and check that only one is left.
7. In the second terminal, the one that was open, run `echo sigo`. What does its answering demonstrate, and what doesn't it? In the first, get in as Renata on a new connection and leave.
8. If everything went well, cancel the way back:

   ```sh
   bash vuelta.sh cancelar
   ```

   If the 20 minutes went by and the configuration came back by itself, repeat the changes: this time you already know which they are.

With saved output: **output C**. In point 5, the files are in the output.

**To pick up again:** save which lines you changed, in which files, and the `sshd -T` output. Close the session in the second terminal.

## 5. A lost tablet (20 min)

1. Read `trabajo/perdida.txt`. It says a maintenance tablet was lost, that the other is still used every day, and gives the fingerprint of the lost key. Then look at the fingerprints of all the authorised keys:

   ```sh
   ssh-keygen -lf trabajo/servidor/authorized_keys
   ```

   Is the comment enough to know which one was lost?
2. In the second terminal, imagine you have the lost tablet. The private keys of both are in `trabajo/tablet-a` and `trabajo/tablet-b`, and with `ssh-keygen -lf trabajo/tablet-a.pub` you can tell which is which. Get in with the lost one and leave the session open. Run `tty` there, which gives the name of that terminal, and write it down.
3. **The prediction.** Write what will happen to a new entry from each tablet, and to the open session, when you delete the line.
4. In the first terminal, delete the right line with `nano`. The lines are in the same order as the fingerprints; in `nano`, Ctrl+K deletes a whole one. Try both tablets with `'echo adentro'` and look at the second terminal.
5. Close that session from the server. `ps` lists the programs that are running; the one for your session says `sshd` and the name you wrote down, without `/dev/`. The number in the first column identifies it:

   ```sh
   ps -u "$USER" -o pid,args | grep sshd
   kill NUMBER
   ```

6. Look for the lost fingerprint in the log. The second `grep` keeps only the entries and the rejections:

   ```sh
   grep -F 'SHA256:…' trabajo/servidor/registro.txt | grep -E '^(Accepted publickey|Failed)'
   ```

   What can you say about what whoever had it did? What can't you?
7. **The table.** Write who gets into the cabin, with what and to do what. One row for each key that's left, another for the one you withdrew and another for the password, with the proof that shows it in each one.
8. Predict what the checker will say, which tests eight points, and run it. If any says `REVISAR`, look for the cause before opening the solution:

   ```sh
   bash check.sh
   ```

With saved output: **output D**.

**To pick up again:** save your table and the checker's output. To finish, run `bash servidor.sh detener` and delete the `trabajo` folder with `rm -r trabajo`: it has test keys that shouldn't be used for anything else.

## 6. The planetarium (30 min)

On paper and with **no help**. Fictional case.

A planetarium's projector is operated by a computer running Debian. People get in over SSH with the account `cupula` (dome). The planetarium's network uses addresses starting with `192.0.2.`; whatever comes from the internet has others. The lines of `authorized_keys` are numbered and the keys, shortened:

```text
1  ecdsa-sha2-nistp384 AAAA…k1 orlando
2  restrict ecdsa-sha2-nistp384 AAAA…k2 boleteria
3  command="/srv/proxima-funcion" ecdsa-sha2-nistp384 AAAA…k3 pantalla-entrada
4  restrict,command="/srv/copiar-funciones",expiry-time="20261201" ecdsa-sha2-nistp384 AAAA…k4 empresa-copias
```

The box office (`boleteria`) and the entrance screen (`pantalla-entrada`) only have to see the next show (`proxima-funcion`). The copying company (`empresa-copias`) worked until 30 November. Nobody changed PAM: as in the test in reading 3, the only thing it asks for is the account's password.

| | Record |
| --- | --- |
| A | `sshd -T`, on 9 December: `pubkeyauthentication yes`, `passwordauthentication no`, `kbdinteractiveauthentication yes`, `usepam yes` |
| B | Log, 9 December, 03:12: `Accepted keyboard-interactive/pam for cupula from 198.51.100.24` |
| C | Log, 10 December, 02:00: entry rejected for the key `k4` |
| D | Log, 10 December, 11:20: `Accepted publickey for cupula from 192.0.2.15`, with the fingerprint of `k2` |
| E | 10 December, 11:40: Orlando deletes line 2 and reloads the server |
| F | 10 December, 12:05: the session opened at 11:20 is still in the process list |

This is the report going around:

1. “Remote passwords have been off since before the 9th.”
2. “The box office couldn't open a terminal, so it couldn't change anything.”
3. “The copying company's key no longer gets in.”
4. “At 12:05, the box office's key still opens new sessions.”
5. “On the 9th at 03:12 it was Orlando who got in.”

Hand in:

- a verdict on each point and with which record or line: **correct** if they show it, **wrong** if they contradict it, **unsupported** if they neither show nor contradict it;
- the four lines as they should end up, and why;
- what you'd change to close password entry, in what order and with which two tests you'd consider it done;
- what you do with the 12:05 session;
- a table of who gets in, with what and to do what, after your changes;
- what you can't know with these records.

**To pick up again:** save your verdict before opening the solution.

## Saved output

It's from a run of the lab with Debian 13's OpenSSH in a container, on 23 December 2026. A program that follows the steps of the practice did it. The fingerprints and ports change on every run. We took out a warning from `ssh` that only appears when a program runs it. Messages from the lab's scripts are in Spanish.

### Output A: meet the server and get in

The configuration, `trabajo/servidor/sshd_config`:

```text
# Configuración del sshd de práctica. La de un Debian está en /etc/ssh/sshd_config.
Include /esclusa/trabajo/servidor/sshd_config.d/*.conf

# Solo escucha en esta computadora.
ListenAddress 127.0.0.1
Port 2222

# Archivos de la práctica.
HostKey /esclusa/trabajo/servidor/clave_host
AuthorizedKeysFile /esclusa/trabajo/servidor/authorized_keys
PidFile /esclusa/trabajo/servidor/sshd.pid

# Anota también por qué rechaza una clave. Es solo para la práctica: DEBUG anota de más.
# Con VERBOSE queda la huella de cada clave que se presenta, y no el motivo.
LogLevel DEBUG

# Corre con un usuario común: no puede usar PAM ni comprobar contraseñas.
UsePAM no

# Quién puede entrar.
PubkeyAuthentication yes
PasswordAuthentication yes

# Solo para la práctica: acá vas a fallar a propósito muchas veces seguidas.
# En un servidor de verdad no pongas esta línea.
PerSourcePenalties no
```

The server's fingerprint, the permissions and what `ssh` asked the first time:

```text
$ ssh-keygen -lf trabajo/servidor/clave_host.pub
384 SHA256:3Wjr5ponrnQyY7+ghfl2G4AKbki0tsP3L/PSIyzS8FM esclusa (ECDSA)
$ ls -l trabajo
-rw------- 1 mantenimiento mantenimiento  266 Dec 23 20:46 cliente.conf
-rw------- 1 mantenimiento mantenimiento  196 Dec 23 20:46 perdida.txt
-rw------- 1 mantenimiento mantenimiento  643 Dec 23 20:46 renata
-rw------- 1 mantenimiento mantenimiento  212 Dec 23 20:46 renata.pub
drwx------ 3 mantenimiento mantenimiento 4096 Dec 23 20:46 servidor
-rw------- 1 mantenimiento mantenimiento  622 Dec 23 20:46 tablet-a
-rw------- 1 mantenimiento mantenimiento  226 Dec 23 20:46 tablet-a.pub
-rw------- 1 mantenimiento mantenimiento  622 Dec 23 20:46 tablet-b
-rw------- 1 mantenimiento mantenimiento  226 Dec 23 20:46 tablet-b.pub
$ ssh -F trabajo/cliente.conf -i trabajo/renata esclusa
The authenticity of host '[127.0.0.1]:2222 ([127.0.0.1]:2222)' can't be established.
ECDSA key fingerprint is SHA256:3Wjr5ponrnQyY7+ghfl2G4AKbki0tsP3L/PSIyzS8FM.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? 
Enter passphrase for key 'trabajo/renata': 
```

Inside the session, `echo $SSH_CONNECTION` shows this, and outside, an empty line:

```text
127.0.0.1 52614 127.0.0.1 2222
```

The second time it only asked `Enter passphrase for key`. The methods, and the signatures this `ssh` knows:

```text
$ ssh -v … | grep 'kex: …'
debug1: kex: algorithm: mlkem768x25519-sha256
debug1: kex: host key algorithm: ecdsa-sha2-nistp384
$ ssh -Q key-sig
ssh-ed25519
ssh-ed25519-cert-v01@openssh.com
sk-ssh-ed25519@openssh.com
sk-ssh-ed25519-cert-v01@openssh.com
ecdsa-sha2-nistp256
ecdsa-sha2-nistp256-cert-v01@openssh.com
ecdsa-sha2-nistp384
ecdsa-sha2-nistp384-cert-v01@openssh.com
ecdsa-sha2-nistp521
ecdsa-sha2-nistp521-cert-v01@openssh.com
sk-ecdsa-sha2-nistp256@openssh.com
sk-ecdsa-sha2-nistp256-cert-v01@openssh.com
webauthn-sk-ecdsa-sha2-nistp256@openssh.com
ssh-rsa
ssh-rsa-cert-v01@openssh.com
rsa-sha2-256
rsa-sha2-256-cert-v01@openssh.com
rsa-sha2-512
rsa-sha2-512-cert-v01@openssh.com
```

### Output B: the sign's key

Row A, no options:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa 'echo hola'
hola
$ ssh -F trabajo/cliente.conf -i trabajo/cartel -W 127.0.0.1:2222 esclusa < /dev/null
SSH-2.0-OpenSSH_10.0p2 Debian-7+deb13u4
```

Row B, `command` only. The line starts with `command="bash /esclusa/nivel.sh"`:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa 'echo hola'
Nivel del canal: 2,14 m. La esclusa funciona.
$ ssh -F trabajo/cliente.conf -i trabajo/cartel -W 127.0.0.1:2222 esclusa < /dev/null
SSH-2.0-OpenSSH_10.0p2 Debian-7+deb13u4
```

Row C, `restrict` only:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa 'echo hola'
hola
$ ssh -F trabajo/cliente.conf -i trabajo/cartel -W 127.0.0.1:2222 esclusa < /dev/null
channel 0: open failed: administratively prohibited: open failed
stdio forwarding failed
```

Row D, both:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa 'echo hola'
Nivel del canal: 2,14 m. La esclusa funciona.
$ ssh -F trabajo/cliente.conf -i trabajo/cartel -W 127.0.0.1:2222 esclusa < /dev/null
channel 0: open failed: administratively prohibited: open failed
stdio forwarding failed
```

With `-t`, from a terminal:

```text
$ ssh -t -F trabajo/cliente.conf -i trabajo/cartel esclusa
PTY allocation request failed on channel 0
```

With yesterday's date, and the server's log:

```text
$ ssh -F trabajo/cliente.conf -o BatchMode=yes -i trabajo/cartel esclusa
mantenimiento@127.0.0.1: Permission denied (publickey,password,keyboard-interactive).
$ grep expired trabajo/servidor/registro.txt | tail -n 1
debug1: /esclusa/trabajo/servidor/authorized_keys:4: entry expired at 2026-12-22T00:00:00
```

With the date 30 days from now:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa
Nivel del canal: 2,14 m. La esclusa funciona.
```

### Output C: close the password

Step 1. The client that only offers a password, before changing anything:

```text
$ ssh … -o PreferredAuthentications=password …
mantenimiento@127.0.0.1's password: 
mantenimiento@127.0.0.1: Permission denied (publickey,password,keyboard-interactive).
```

Step 2. What applies:

```text
pubkeyauthentication yes
passwordauthentication yes
kbdinteractiveauthentication yes
```

Step 4. After setting `PasswordAuthentication no` in `sshd_config` and reloading:

```text
pubkeyauthentication yes
passwordauthentication yes
kbdinteractiveauthentication yes
```

Step 5. The first line of `sshd_config` includes the files in `sshd_config.d`. There is one, `10-instalacion.conf`. The main one is in full in output A:

```text
# Lo dejó el programa que instaló el equipo.
PasswordAuthentication yes
```

Step 6. After fixing it and reloading, what applies and the same client. This time it asked nothing:

```text
pubkeyauthentication yes
passwordauthentication no
kbdinteractiveauthentication yes
$ ssh … -o PreferredAuthentications=password …
mantenimiento@127.0.0.1: Permission denied (publickey,keyboard-interactive).
```

With the missing line:

```text
pubkeyauthentication yes
passwordauthentication no
kbdinteractiveauthentication no
$ ssh … -o PreferredAuthentications=password …
mantenimiento@127.0.0.1: Permission denied (publickey).
```

Step 7. The open session went on answering after every reload. A new connection from Renata:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/renata esclusa 'echo adentro'
adentro
```

### Output D: a lost tablet

The notice, which says that one of the two tablets was lost and gives its key's fingerprint, and the authorized keys:

```text
$ cat trabajo/perdida.txt
Aviso de pérdida (ficticio). Se perdió una tablet de mantenimiento.
La otra se sigue usando todos los días. La huella de la clave perdida es:
SHA256:YwqehOppRlFvFFn/DkXDOc4vZH3bHacdpBQA8WzYh8E
$ ssh-keygen -lf trabajo/servidor/authorized_keys
384 SHA256:YwqehOppRlFvFFn/DkXDOc4vZH3bHacdpBQA8WzYh8E tablet-mantenimiento (ECDSA)
384 SHA256:rlvFLKc8RYlJrBJGWTbQxNvo5d8Ehc/efRmhwCirbwg tablet-mantenimiento (ECDSA)
384 SHA256:U5C135seiXpRHjQpXOIPbM/Vod4s/19zOf151IsM4k4 renata (ECDSA)
384 SHA256:0ckOwgucD2+fSjykEeJBAA+qzMsAj1CKA/CKvlVXFmA cartel (ECDSA)
```

The lost one is `tablet-b`. `tty`, in its session, says `/dev/pts/0`. After deleting its line:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/tablet-b esclusa 'echo adentro'
mantenimiento@127.0.0.1: Permission denied (publickey).
$ ssh -F trabajo/cliente.conf -i trabajo/tablet-a esclusa 'echo adentro'
adentro
```

The session that was open went on answering. The processes, with their number in front:

```text
46 sshd: /usr/sbin/sshd -f /esclusa/trabajo/servidor/sshd_config -E /esclusa/trabajo/servidor/registro.txt [listener] 0 of 10-100 startups
5732 sshd-session: mantenimiento [priv]
5734 sshd-session: mantenimiento@pts/0
```

It closed with `kill` and the number on the last row. What the log says about the lost fingerprint, the session that was left open and the rejection:

```text
Accepted publickey for mantenimiento from 127.0.0.1 port 58766 ssh2: ECDSA SHA256:YwqehOppRlFvFFn/DkXDOc4vZH3bHacdpBQA8WzYh8E
Failed publickey for mantenimiento from 127.0.0.1 port 56614 ssh2: ECDSA SHA256:YwqehOppRlFvFFn/DkXDOc4vZH3bHacdpBQA8WzYh8E
```

And the checker, at the end:

```text
$ bash check.sh
bien     solo se entra con clave
bien     la clave de renata
bien     la tablet perdida no entra
bien     la otra tablet sigue entrando
bien     el cartel solo consulta el nivel
bien     el cartel no tiene terminal ni reenvíos
bien     el cartel vence dentro de 31 días como mucho
bien     no queda una vuelta atrás pendiente
Todo coincide: 8 puntos
```

> **Source:** the format of `authorized_keys`, from [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html), and §9.2.1 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.remote-login.html), by Raphaël Hertzog and Roland Mas, CC BY-SA 3.0. Both are linked. The lab, the cases and the output are our own.
