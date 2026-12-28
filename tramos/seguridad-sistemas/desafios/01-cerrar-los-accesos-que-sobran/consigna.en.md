---
original: 23d5b9afb086
---

A circus school has a machine that lets in more people than it should. You compare what was decided with what is there, decide ten logins, and write how it has to end up and in which order to change it. If you close too much, someone cannot work or the nightly backup is lost.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** The box office uses PAM, from class 2, to go deeper: in part 2 you can skip a, b, c, d and k. Do everything else.
-->

- **Help allowed: documentation.** The readings of classes 1 to 5 and the manual pages they link to are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. You do not need a virtual machine. **Do not run these commands on a machine you use:** they close access.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. The names are in Spanish. The machine is called `carpa` (big top) and runs Debian 13. Today is Monday, February 1, 2027, and it is 10:00. You administer it remotely, with the `odile` account. All times and dates are in UTC, including those in what was decided.

### What was decided

| Account | What it has to be able to do | How it gets in |
| --- | --- | --- |
| `odile` | Administer the whole machine | SSH, with its key |
| `ciro` | Two things with someone else's permissions: restart `anuncios.service` (the announcements) and correct `/srv/circo/funciones.txt` (the shows). Nothing else | SSH, with its key |
| `mabel` | Work with its spreadsheets, in `/srv/circo/cuotas` (the fees) | SSH, with its key |
| `tadea` | Upload routines. Teaches until February 28, **inclusive** | SSH, with its key |
| `anuncios` | Run the `anuncios` service | Nowhere |
| `respaldo` (backup) | Hand over the backup that the office computer asks for every night, at 2:00. Nothing else | SSH, with the office's key |

Also:

- **SSH takes keys only.** Nobody gets in over SSH with a password.
- **Passwords are still needed.** `sudo` asks for them, and so does the box office program, where Ciro and Mabel serve.
- Whatever is not on this list gets closed.

### What is there

In the listings, `…` is a cut of ours. The commands were run today, as root.

**A. The accounts.** The seven that do not come with the system. `P` is a usable password and `L`, a locked one.

| Account | UID | Shell | `passwd -S` | `Account expires` | Other groups |
| --- | --- | --- | --- | --- | --- |
| `odile` | 1000 | `/bin/bash` | `P` | `never` | `sudo` |
| `ciro` | 1001 | `/bin/bash` | `P` | `never` | `sudo` |
| `mabel` | 1002 | `/bin/bash` | `P` | `never` | — |
| `lauti` | 1003 | `/bin/bash` | `L` | `never` | — |
| `tadea` | 1004 | `/bin/bash` | `P` | `Feb 28, 2027` | — |
| `respaldo` | 995 | `/bin/bash` | `L` | `never` | — |
| `anuncios` | 996 | `/usr/sbin/nologin` | `L` | `never` | — |

Lauti helped with the machine and left the school in December.

**B. The keys.** The lines of each `authorized_keys` and, in the last column, the fingerprint `ssh-keygen -lf` gives. The accounts that are not listed, and root, do not have that file.

| Account | Line | Fingerprint |
| --- | --- | --- |
| `odile` | `ecdsa-sha2-nistp384 AAAA…k1 odile` | `SHA256:Qd7w…` |
| `ciro` | `ecdsa-sha2-nistp384 AAAA…k2 ciro` | `SHA256:m2Zr…` |
| `lauti` | `ecdsa-sha2-nistp384 AAAA…k3 lauti` | `SHA256:h3Lx…` |
| `tadea` | `ecdsa-sha2-nistp384 AAAA…k4 tadea` | `SHA256:V9bn…` |
| `respaldo` | `command="/usr/local/sbin/copiar" ecdsa-sha2-nistp384 AAAA…k5 oficina` | `SHA256:p8Vd…` |
| `respaldo` | `ecdsa-sha2-nistp384 AAAA…k3 oficina-2` | `SHA256:h3Lx…` |

`oficina` is the office and `copiar`, the program that hands over the backup. Mabel has already sent you a public key, `ecdsa-sha2-nistp384 AAAA…k6 mabel`. You compared the fingerprint over the phone and it matches. It still has to be installed.

**C. SSH.** What `sshd -T` answers and the files it comes from. There are no `Match` blocks.

```text
$ sshd -T | grep -E '^(password|kbdinteractive|pubkey)authentication|^permitrootlogin'
permitrootlogin without-password
pubkeyauthentication yes
passwordauthentication yes
kbdinteractiveauthentication yes

/etc/ssh/sshd_config.d/05-instalacion.conf
    PasswordAuthentication yes

/etc/ssh/sshd_config.d/50-odile.conf
    PasswordAuthentication no
    KbdInteractiveAuthentication yes

/etc/ssh/sshd_config
    Include /etc/ssh/sshd_config.d/*.conf
    KbdInteractiveAuthentication no
    UsePAM yes
```

**D. sudo.** There is the rule Debian ships, `%sudo ALL=(ALL:ALL) ALL`, and this file:

```text
/etc/sudoers.d/circo
    ciro  ALL=(root) /usr/bin/systemctl restart anuncios*
    ciro  ALL=(root) /usr/bin/vim /srv/circo/funciones.txt
    lauti ALL=(root) NOPASSWD: /usr/bin/systemctl restart anuncios.service
```

`funciones.txt` belongs to `anuncios`, with `-rw-r--r--` permissions. The `/srv/circo` folder belongs to root, with `drwxr-xr-x` permissions.

**E. The sessions.** The ones open right now, besides yours, and four lines from the SSH log. The nightly backup takes ten minutes.

```text
USER      PID   STARTED        COMMAND
lauti     2214  Jan 29 18:40   sshd-session: lauti@pts/1
respaldo  3311  Jan 31 23:10   sshd-session: respaldo@pts/2
mabel     3706  Feb 01 08:55   sshd-session: mabel@pts/3

Jan 29 18:40:12  Accepted publickey for lauti from 203.0.113.9 port 51822 ssh2: ECDSA SHA256:h3Lx…
Jan 31 23:10:45  Accepted publickey for respaldo from 203.0.113.9 port 52290 ssh2: ECDSA SHA256:h3Lx…
Feb 01 02:00:03  Accepted publickey for respaldo from 192.0.2.30 port 40118 ssh2: ECDSA SHA256:p8Vd…
Feb 01 08:55:31  Accepted password for mabel from 198.51.100.14 port 49907 ssh2
```

**F. Files.** The only setuid program that no package ships, and what Lauti has outside the home folder. There are no scheduled tasks of Lauti's.

```text
-rwsr-xr-x root  root   /usr/local/bin/aforo       counted the audience; Lauti left it and it is no longer used
-rw-r--r-- lauti lauti  /srv/circo/vestuario.txt   list of costume sizes; Mabel looks things up in it
```

## What you have to do

### 1. What departs from what was decided

**a.** For each of the seven accounts: can someone get in **over SSH today** with the password? And with a key? Fourteen answers, yes or no.

**b.** Everything that departs from what was decided, each thing with the fact that shows it. Each listing, from A to F, has at least one.

### 2. Ten logins

**The box office** is a program with its own PAM service. It asks both questions, `auth` and, if that goes well, `account`. Any account on `carpa` that is still valid can use it:

```text
1  auth     required       pam_faillock.so preauth deny=4 unlock_time=900
2  auth     sufficient     pam_unix.so
3  auth     [default=die]  pam_faillock.so authfail deny=4 unlock_time=900
4  auth     required       pam_deny.so
5  account  required       pam_faillock.so
6  account  sufficient     pam_permit.so
7  account  required       pam_unix.so
```

`pam_permit.so` always says yes. The numbers are not in the file.

**The enrollment panel** is at `https://inscripciones.circo.example`. Mabel gets in with a password and a 30-second TOTP code. Odile gets in with a passkey. The panel accepts the code of the current step and that of the previous one, only once. From a passkey it requires `webauthn.get`, the challenge of that login, the origin `https://inscripciones.circo.example`, the RP ID `inscripciones.circo.example`, presence, verification, ES384 and a signature that passes.

For each login, decide **whether it gets in** and **what decides it**: the line number in the box office; in the panel, the check.

| | What arrives |
| --- | --- |
| a | Box office: `ciro`, right password, no failures recorded |
| b | Box office: someone tries `lauti` with the password Lauti used to have. No failures recorded |
| c | Box office: `odile`, right password, one minute after four wrong passwords in a row |
| d | Box office: on March 3, with the `tadea` account already expired, its right password. No failures recorded |
| e | Panel: Odile's passkey, with flags 13. Everything else is as expected |
| f | Panel: Odile's passkey, with flags 9. Everything else is as expected |
| g | Panel: Odile's passkey, with origin `https://inscripciones.circo.example:9443`. Everything else is as expected |
| h | Panel: a code Mabel's phone showed from 10:00:30 to 10:00:59. It arrives at 10:01:24 and nobody had used it |
| i | Panel: the same code as in h, from another computer, at 10:01:27 |
| j | Panel: a code Mabel's phone showed from 10:05:00 to 10:05:29. It arrives at 10:06:02 and nobody had used it |

And answer two questions:

- **k.** One of the four box office logins gives a result it should not give. What would you change in the file?
- **l.** Mabel types the password and the code into a fake copy of the panel, and whoever set it up passes them on to the real one right away. Why does it get in? Mabel moves to a passkey, but the panel leaves a button that says “Not working? Use a code”. What did that fix and what did it not?

### 3. How it has to end up

Write the final state. The lines are enough, the command is not needed:

- **a.** The `authorized_keys` of the seven accounts: which lines stay, with their options.
- **b.** The sudo rules and the groups.
- **c.** SSH: which values stay and in which file you change them.
- **d.** The accounts: which ones get closed, which ones expire and on what day. Which passwords stay usable.
- **e.** What you do with `aforo` and with `vestuario.txt`.

Any solution that meets what was decided is fine.

### 4. In which order, and how you test it

- **a.** The steps, numbered. You get in remotely too: write what you do so you are not shut out and so you can go back.
- **b.** At least eight tests for after the change, with the account you use and what you expect to see: four that have to work and four that have to fail.
- **c.** Something your tests do not prove.

## What you submit

A single text with the four numbered parts.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the answers, a final state that meets the table, a possible order and how to decide whether yours works too.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment and says what each objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **Access over SSH:** look in C at whether that way is open, and in A and B at whether the account can use it.
   - **A login:** go through the list from the top until the line or the check that decides it.
   - **A sudo rule:** look for a command that matches it and should not go through.
   - **The final state:** pick two accounts from the table and follow them in what you wrote. Can they do anything extra? Are they missing something?
   - **The order:** after each step, ask yourself who cannot get in.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact for each.<!-- con-niveles  In the essential version all four count, without what you skipped.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has the results inside, and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all four parts in a single message.<!-- con-niveles  In the essential version, leave out what you skipped.-->
- **For each objective it answers** “achieved” or “not yet”, with a specific fact.<!-- con-niveles  What you skipped in the essential version goes as “not applicable”.--> If something is missing, it names it and gives you a hint, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can misread a rule, make up a requirement or call something achieved when it is not. Do not believe it without looking:

- **If it says someone is shut out,** ask which step or which line shuts them out, and follow it yourself.
- **If it says a sudo rule hands over too much,** ask for a command that matches it and should not go through.
- **If it disputes a login,** ask for the line or the check that decides it.
- **Do not run a command it gives you on a machine you use.** This challenge does not need it.
- **If it says “achieved”,** check one fact yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not see how someone gets in with a locked password.** The password is one way in, not the account. Go back to [reading 2 of class 1](../../clases/01-cada-cuenta/lectura-2.en.md).
- **Two SSH files say different things.** Look at which one is read first. Go back to [reading 3 of class 4](../../clases/04-claves-de-ssh/lectura-3.en.md).
- **You do not know which PAM line decides.** Go from top to bottom and stop where one of them ends it. Go back to [reading 1 of class 2](../../clases/02-pam/lectura-1.en.md).
- **The flags do not add up.** They are a sum of signals. Go back to [reading 2 of class 3](../../clases/03-segundo-factor/lectura-2.en.md).
- **Your sudo rule looks exact and you are not sure.** Ask it the three questions in [reading 2 of class 5](../../clases/05-un-permiso-prestado/lectura-2.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part you are stuck on.

> **Source:** the case, the accounts, the keys and the listings are our own. The standard for TOTP codes is [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html), §5.2, and the one for passkeys, [Web Authentication, Level 3](https://www.w3.org/TR/webauthn-3/), §7.2; they are only linked. That a model can state something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
