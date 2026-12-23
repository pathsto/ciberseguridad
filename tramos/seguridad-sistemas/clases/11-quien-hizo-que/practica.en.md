---
original: 6bdcdb6fbc92
---
# Reconstructing a change

The practice adds up to 175 minutes in six parts. You can stop after any of them, except between 1 and 2: “To pick up again” says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README, the manuals and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and write it down:

- **With a virtual machine:** one of yours, with Debian 13 and an account that can use `sudo`. You do everything. Don’t use a work machine or one that someone else uses: the lab creates two accounts, a sudo rule and logs with data about whoever uses the machine.
- **With saved logs:** you make the same predictions and the same timeline. Where it says “run”, you read the output named there, at the end of the practice. They’re real output from this lab. Next to each result write “read”, not “ran”.

Don’t open the saved output before writing your prediction.

**If something fails,** don’t go on to the next step. Write down the command and the message, and look at “If something fails” in the README. At any time, `sudo bash caso.sh borrar` removes what the lab created and you can start again.

## 1. Read and prepare (30 min)

1. Read “TRUSTED JOURNAL FIELDS” in [systemd.journal-fields(7)](https://manpages.debian.org/trixie/systemd/systemd.journal-fields.7.en.html), up to `_AUDIT_LOGINUID`. Write down who adds those fields and how you recognise them. What do `_UID`, `_EXE` and `_AUDIT_LOGINUID` say?
2. In [auditctl(8)](https://manpages.debian.org/trixie/auditd/auditctl.8.en.html) look for `auid`, `perm` and `--loginuid-immutable`. They’re three short paragraphs. What does the rule look at, according to `perm`: each write, or how the file was opened?
3. If you have a virtual machine, take a snapshot (a copy of its state, to go back to) and install what’s missing:

   ```sh
   sudo apt install auditd openssh-server sudo python3 wget
   ```

   `openssh-server` is the SSH server. You’ll use it to sign in from the same machine, at `127.0.0.1`, the address a machine uses to talk to itself.
4. Get the lab inside the virtual machine and go into its folder. `tar` unpacks and `cd` changes folder:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/11-quien-hizo-que
   ```

5. Read `caso.sh` before running it: it will run as root. Then:

   ```sh
   bash preparar.sh
   sudo bash caso.sh crear
   ```

   The second one creates the accounts `maia` and `bruno`, the sheet `/srv/fundicion/aleaciones.txt` and a rule that only lets maia add lines to it. It shows maia’s password: write it down, it isn’t stored.

   With saved logs: on your computer, download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), unpack it, go into the same folder with `cd` and run `bash preparar.sh muestra`. You need Bash and Python 3.

**To pick up again:** save your reading notes. Part 2 is best done in one go and without rebooting the machine.

## 2. Set the rule and produce the facts (30 min)

1. **Your own auid.** The kernel shows each process’s auid in `/proc/self/loginuid`. Predict the four numbers and then run:

   ```sh
   id -u
   cat /proc/self/loginuid; echo
   sudo cat /proc/self/loginuid; echo
   cat /proc/1/loginuid; echo
   ```

   `id -u` shows your account’s number, and `echo` only moves to the next line. Why isn’t the third one 0, if `sudo` runs as root? What does the last one mean? With saved logs: **output A**.
2. **The rule.** Nobody is watching the sheet yet. Add the rule and look at it:

   ```sh
   sudo auditctl -a always,exit -F arch=b64 -F path=/srv/fundicion/aleaciones.txt -F perm=wa -F key=aleaciones
   sudo auditctl -l
   ```

   | Part | What it asks for |
   | --- | --- |
   | `-a always,exit` | Add a rule that always records, when the system call ends |
   | `-F arch=b64` | Look at calls from 64-bit programs |
   | `-F path=…` | Only this file |
   | `-F perm=wa` | What opens it for writing (`w`) or changes its attributes (`a`) |
   | `-F key=aleaciones` | A label to search by later |

   `auditctl -l` shows the same rule with many call names added: that’s normal. The rule lasts until the machine reboots.
3. **Predict.** You’re going to do six things with maia’s account. Copy the table and write down in which log you expect to find them and with which auid. The names are the ones the lab’s file uses:

   | Name | Fact | Journal, audit or both? | Which auid? |
   | --- | --- | --- | --- |
   | `fallido` | A sign-in with the wrong password (failed) | | |
   | `ingreso` | A successful sign-in | | |
   | `sudo` | maia asks to add a line | | |
   | `cambio` | The sheet changes (change) | | |
   | `abrio` | maia repeats the command without sending it any line (opened) | | |
   | `falso` | maia sends a message that claims to be from `sudo` (fake) | | |

4. **Do them.** Sign in to your own machine over SSH. The first time it asks whether you recognise the server’s key: it’s your machine, answer `yes`. When it asks for the password, first type a wrong one and then the right one:

   ```sh
   ssh maia@127.0.0.1
   ```

   Now as maia, one command at a time. The first adds a line, and `sudo` will ask for maia’s password. The second sends nothing: `< /dev/null` is an empty input.

   ```sh
   echo 'campana grande: molde 9, fundida en julio' | sudo tee -a /srv/fundicion/aleaciones.txt
   sudo tee -a /srv/fundicion/aleaciones.txt < /dev/null
   ```

   Now the message that pretends to come from another program. `logger` writes to the log and `-t` chooses under which name. The second attempt goes further: it writes the fields in a file, three with an underscore among them, and sends them to the journal as they are:

   ```sh
   logger -t sudo 'bruno : TTY=pts/9 ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt'
   printf '%s\n' 'MESSAGE=bruno : otro aviso' SYSLOG_IDENTIFIER=sudo _COMM=sudo _UID=0 _AUDIT_LOGINUID=0 > falso.txt
   logger --journald=falso.txt
   exit
   ```

   With saved logs: **output B**.
5. Back in your account, copy the logs into `trabajo/`:

   ```sh
   sudo bash recolectar.sh
   ```

   Do it before shutting down: after a reboot, this copy is the one the checker uses.

**To pick up again:** save the `trabajo/` folder and your table with predictions.

## 3. The timeline (45 min)

1. Search the journal. `-b` limits it to this boot and `-t`, to the name each message claims to have:

   ```sh
   sudo journalctl -b -t sshd-session
   sudo journalctl -b -t sudo
   ```

   Your own `sudo` commands will show up too. The number in square brackets is the process’s. With saved logs: **output C**.
2. Search audit. `-i` turns numbers into names, `-k` searches by the rule’s label and `-m`, by record type:

   ```sh
   sudo ausearch -i -k aleaciones
   sudo ausearch -i --start boot -m LOGIN,USER_LOGIN,USER_CMD
   ```

   Each event starts with `----` and can have several lines. The event number comes after the colon: in `audit(12/23/26 10:00:00.120:9000)` it’s 9000. In each `SYSCALL` line look at `syscall`, `success`, `auid`, `uid`, `ses` and `comm`. With saved logs: **output D**.
3. There are two `tee` events, almost the same. Which one changed the sheet? Write whether you can decide it with audit alone. Then look at the last modification and the content:

   ```sh
   stat -c '%y' /srv/fundicion/aleaciones.txt
   cat /srv/fundicion/aleaciones.txt
   ```

   With saved logs: **output E**.
4. Complete `trabajo/linea.txt` with a text editor. For each fact put the source and the number, like `journal 9000` or `audit 9000`. Several facts ended up in more than one record: any one that shows it counts. The last three items come from the `SYSCALL` line of the change: `sesion` is the session, `ses`. Write only the value: `7`, not `ses=7`.
5. Write down which of the nine lines you have doubts about and then run:

   ```sh
   bash check.sh
   ```

   It compares your citations with the logs in `trabajo/`. It doesn’t give the answer: it says what to look at. `bien` means right and `revisar`, look again. When everything is right, it puts the facts in order of time.
6. There’s another `LOGIN` with maia’s auid and a different session number. Which program asked for it? How do you know the change didn’t come from that session?
7. Make a clean copy of the timeline in a table, one fact per row: time, what happened, source and number, auid, uid, and **what it doesn’t prove**. The last column can’t be left empty.

**To pick up again:** save `trabajo/`, your table and the output of `check.sh`.

## 4. The fake message and the copy elsewhere (25 min)

1. `journalctl -t sudo` brought messages about Bruno. Predict which of them this other search brings, and run it:

   ```sh
   sudo journalctl -b _COMM=sudo
   ```

2. Look at three cards. `_UID` keeps the messages sent by maia’s account, `-n 3` asks for the last three and `--output-fields`, only those fields:

   ```sh
   sudo journalctl -b -t sudo _UID="$(id -u maia)" -n 3 -o json-pretty --output-fields=MESSAGE,SYSLOG_IDENTIFIER,_COMM,_EXE,_UID,_AUDIT_LOGINUID,_PID
   ```

   Some fields starting with two underscores come too: they belong to the journal itself, for ordering. With saved logs: **output F**, for steps 1 and 2.
3. The first is from the real `sudo`; the other two are fake. Compare them and complete:

   | Field | Real | Fake with `-t` | Fake with `--journald` | Did maia choose it? |
   | --- | --- | --- | --- | --- |
   | `MESSAGE` | | | | |
   | `SYSLOG_IDENTIFIER` | | | | |
   | `_COMM` | | | | |
   | `_EXE` | | | | |
   | `_UID` | | | | |
   | `_AUDIT_LOGINUID` | | | | |

   If a field doesn’t appear, write “missing”. What happened to `_COMM=sudo`, `_UID=0` and `_AUDIT_LOGINUID=0`, which were in the file?
4. `_UID` isn’t enough to tell them apart. Why? Which field would you use, and how could that one be fooled too?
5. **On paper, without doing it.** Imagine that every record goes to another machine at the time, and that whoever signed in as maia gets **full root** as soon as the session opens, right after `ingreso`. That permission is no use on the other machine. For each of the six facts write what the local log is worth and what the copy is worth. Then answer: with the case’s `sudo` rule, did maia get that root?
6. If you’re done with the virtual machine, clean up: `sudo bash caso.sh borrar`. The logs stay.

**To pick up again:** save the table of fields and your answer about the copy.

## 5. Two Windows events (15 min)

The foundry’s office has a computer with Windows, `BADAJO`. These two events are **examples**: we wrote them for the class in the form Microsoft describes, cut down. They didn’t come from a machine.

```text
Event ID 4625    An account failed to log on.             23/09/2026 08:12:40
  Subject                         Security ID: NULL SID   Logon ID: 0x0
  Logon Type                      3
  Account For Which Logon Failed  Account Name: maia      Account Domain: BADAJO
  Failure Information             Status: 0xC000006D      Sub Status: 0xC000006A
  Network Information             Source Network Address: 192.0.2.17

Event ID 4624    An account was successfully logged on.   23/09/2026 08:12:58
  Subject                         Account Name: BADAJO$   Logon ID: 0x3E7
  Logon Type                      10
  New Logon                       Account Name: maia      Logon ID: 0x5F2A1C
  Process Information             Process Name: C:\Windows\System32\svchost.exe
  Network Information             Source Network Address: 192.0.2.17
```

Use Microsoft’s pages on [4624](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624) and [4625](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625) as reference: the table of logon types and the list of codes at the end.

1. Which account got in, and how? Who is `BADAJO$`?
2. What reason for the rejection does the `Sub Status` code give?
3. You want to know what else that session did. Which value would you look for in the other events, and which field in the lab does it correspond to? Why doesn’t the 4625 give you one?
4. The two addresses are the same. Write the strongest sentence that supports and one it doesn’t.

**To pick up again:** save the four answers.

## 6. The balloon club (30 min)

On paper and with **no help**, on both routes. Fictional case.

A hot-air balloon club keeps in `/srv/vuelos/autorizados.txt` who is allowed to take off. The machine is called `canasta` and has a single clock. Noemí (account 1001) and Ulises (1002) can use `sudo` for everything. A rule watches that file with `perm=wa` and the key `autorizados`. In the morning, the file has a name nobody expected. The facts were written for the class in the form of the lab’s logs, cut down.

| | Fact |
| --- | --- |
| A | Journal: `07:51:02 sshd-session[1902]: Failed password for noemi from 192.0.2.40`; `07:51:30 sshd-session[1907]: Accepted password for ulises from 192.0.2.40`. On both cards, `_COMM=sshd-session`. |
| B | Audit: `LOGIN 07:51:30…:801 pid=1907 old-auid=unset auid=ulises ses=14`. |
| C | Audit: `SYSCALL 07:58:12…:812 syscall=openat success=yes auid=ulises uid=root ses=14 comm=tee key=autorizados`. |
| D | `journalctl -t sudo`: `08:19:40 sudo[2210]: noemi : TTY=pts/0 ; USER=root ; COMMAND=/usr/bin/tee -a /srv/vuelos/autorizados.txt`. Its card: `_COMM=logger _UID=1002 _AUDIT_LOGINUID=1002 _AUDIT_SESSION=14`. |
| E | Audit: `SYSCALL 08:20:03…:845 syscall=openat success=yes auid=unset uid=root ses=unset ppid=1 comm=python3 key=autorizados`. |
| F | `stat` on the file: last modification, 08:20:03. The `tee` in fact C and the `python3` in E ended in the same second they opened the file. |
| G | Journal: `08:20:03 systemd[1]: Starting vuelos-sync.service`. The service runs `/usr/local/lib/vuelos/sync.py`, which belongs to the account `noemi`, was modified yesterday at 18:10 and isn’t watched. |

Someone wrote this report:

1. “Noemí made the change: their `sudo` is at 08:19:40 and the file changed 23 seconds later.”
2. “Event 845 has no auid: someone deleted that fact.”
3. “At 07:58, from Ulises’s session, a name was added: `success=yes`.”
4. “From a session of Ulises’s account, a message was sent in Noemí’s name.”
5. “The wrong password on Noemí’s account was typed by Ulises: it’s the same address.”

Hand in:

- a ruling on each point, with the fact that decides it: **it holds** if the facts show it; **it’s false** if a fact contradicts what it states or the reason it gives; **it isn’t enough** if it could be true and these facts don’t show it;
- the timeline, with the source of each fact;
- what made the last modification, and who you’d ask something before accusing anyone;
- what is missing: at least three things these facts can’t answer;
- one change in what is logged so that less is missing next time.

**To pick up again:** save your ruling before opening the solution.

## Saved output

This is real output from this lab, from 23 December 2026, on a virtual machine with Debian 13.8, systemd 257, auditd 4.0.2 and sudo 1.9.16p2. A program typed in the terminal what the practice asks for. On that machine the rule was set by a service, not by a person: that’s why the event that adds it has no auid. Whatever has `[...]` is shortened.

**Look at each one after writing your prediction.**

**Output A.** maia’s account is number 1000. In their session, and in process 1:

```text
maia@fundicion:~$ id -un; cat /proc/self/loginuid; echo
maia
1000
$ cat /proc/1/loginuid
4294967295
```

The `sudo cat` from step 1 isn’t in this run, because maia can’t ask for it. Predict it, and check it with the `auid` of the `tee` events in output D.

**Output B.**

```text
maia@127.0.0.1's password: 
Permission denied, please try again.
maia@127.0.0.1's password: 
[...]
maia@fundicion:~$ echo 'campana grande: molde 9, fundida en julio' | sudo tee -a /srv/fundicion/aleaciones.txt
[sudo] password for maia: 
campana grande: molde 9, fundida en julio
maia@fundicion:~$ sudo tee -a /srv/fundicion/aleaciones.txt < /dev/null
maia@fundicion:~$ logger -t sudo 'bruno : TTY=pts/9 ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt'
maia@fundicion:~$ cat falso.txt
MESSAGE=bruno : otro aviso
SYSLOG_IDENTIFIER=sudo
_COMM=sudo
_UID=0
_AUDIT_LOGINUID=0
maia@fundicion:~$ logger --journald=falso.txt
maia@fundicion:~$ exit
logout
Connection to 127.0.0.1 closed.
```

**Output C.**

```text
$ journalctl -b -t sshd-session
Dec 23 21:04:33 fundicion sshd-session[490]: pam_unix(sshd:auth): authentication failure; logname= uid=0 euid=0 tty=ssh ruser= rhost=127.0.0.1  user=maia
Dec 23 21:04:36 fundicion sshd-session[490]: Failed password for maia from 127.0.0.1 port 51042 ssh2
Dec 23 21:04:40 fundicion sshd-session[490]: Accepted password for maia from 127.0.0.1 port 51042 ssh2
Dec 23 21:04:40 fundicion sshd-session[490]: pam_unix(sshd:session): session opened for user maia(uid=1000) by maia(uid=0)
[...]
Dec 23 21:04:46 fundicion sshd-session[511]: Disconnected from user maia 127.0.0.1 port 51042
Dec 23 21:04:46 fundicion sshd-session[490]: pam_unix(sshd:session): session closed for user maia

$ journalctl -b -t sudo
Dec 23 21:04:44 fundicion sudo[519]:     maia : TTY=pts/1 ; PWD=/home/maia ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt
Dec 23 21:04:44 fundicion sudo[519]: pam_unix(sudo:session): session opened for user root(uid=0) by maia(uid=1000)
Dec 23 21:04:44 fundicion sudo[519]: pam_unix(sudo:session): session closed for user root
Dec 23 21:04:44 fundicion sudo[525]:     maia : TTY=pts/1 ; PWD=/home/maia ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt
Dec 23 21:04:44 fundicion sudo[525]: pam_unix(sudo:session): session opened for user root(uid=0) by maia(uid=1000)
Dec 23 21:04:44 fundicion sudo[525]: pam_unix(sudo:session): session closed for user root
Dec 23 21:04:45 fundicion sudo[529]: bruno : TTY=pts/9 ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt
Dec 23 21:04:45 fundicion sudo[531]: bruno : otro aviso
```

**Output D.** For each event, the lines the practice uses:

```text
$ ausearch -i -k aleaciones
----
type=CONFIG_CHANGE msg=audit(12/23/26 21:04:31.977:21) : auid=unset ses=unset subj=unconfined op=add_rule key=aleaciones list=exit res=yes 
----
type=PATH msg=audit(12/23/26 21:04:44.249:42) : item=0 name=/srv/fundicion/aleaciones.txt inode=7883 [...] nametype=NORMAL [...]
type=SYSCALL msg=audit(12/23/26 21:04:44.249:42) : arch=x86_64 syscall=openat success=yes exit=3 a0=AT_FDCWD a1=0x7ffe27d86e96 a2=O_WRONLY|O_CREAT|O_APPEND a3=0x1b6 items=1 ppid=523 pid=524 auid=maia uid=root [...] tty=pts2 ses=1 comm=tee exe=/usr/bin/tee subj=unconfined key=aleaciones 
----
type=PATH msg=audit(12/23/26 21:04:44.673:49) : item=0 name=/srv/fundicion/aleaciones.txt inode=7883 [...] nametype=NORMAL [...]
type=SYSCALL msg=audit(12/23/26 21:04:44.673:49) : arch=x86_64 syscall=openat success=yes exit=3 a0=AT_FDCWD a1=0x7ffe33fc6e96 a2=O_WRONLY|O_CREAT|O_APPEND a3=0x1b6 items=1 ppid=527 pid=528 auid=maia uid=root [...] tty=pts2 ses=1 comm=tee exe=/usr/bin/tee subj=unconfined key=aleaciones 

$ ausearch -i --start boot -m LOGIN,USER_LOGIN,USER_CMD
----
type=USER_LOGIN msg=audit(12/23/26 21:04:36.265:23) : pid=490 uid=root auid=unset ses=unset subj=unconfined msg='op=login acct=maia exe=/usr/lib/openssh/sshd-session hostname=? addr=127.0.0.1 terminal=sshd res=failed' 
----
type=SYSCALL msg=audit(12/23/26 21:04:40.433:27) : [...] pid=490 auid=maia uid=root [...] ses=1 comm=sshd-session exe=/usr/lib/openssh/sshd-session subj=unconfined key=(null) 
type=LOGIN msg=audit(12/23/26 21:04:40.433:27) : pid=490 uid=root subj=unconfined old-auid=unset auid=maia tty=(none) old-ses=4294967295 ses=1 res=yes 
----
type=SYSCALL msg=audit(12/23/26 21:04:40.965:31) : [...] pid=498 auid=maia uid=root [...] ses=2 comm=(systemd) exe=/usr/lib/systemd/systemd-executor subj=unconfined key=(null) 
type=LOGIN msg=audit(12/23/26 21:04:40.965:31) : pid=498 uid=root subj=unconfined old-auid=unset auid=maia tty=(none) old-ses=4294967295 ses=2 res=yes 
----
type=USER_LOGIN msg=audit(12/23/26 21:04:41.861:36) : pid=490 uid=root auid=maia ses=1 subj=unconfined msg='op=login id=maia exe=/usr/lib/openssh/sshd-session hostname=127.0.0.1 addr=127.0.0.1 terminal=/dev/pts/1 res=success' 
----
type=USER_CMD msg=audit(12/23/26 21:04:44.229:39) : pid=519 uid=maia auid=maia ses=1 subj=unconfined msg='cwd=/home/maia cmd=tee -a /srv/fundicion/aleaciones.txt exe=/usr/bin/sudo terminal=pts/1 res=success' 
----
type=USER_CMD msg=audit(12/23/26 21:04:44.653:46) : pid=525 uid=maia auid=maia ses=1 subj=unconfined msg='cwd=/home/maia cmd=tee -a /srv/fundicion/aleaciones.txt exe=/usr/bin/sudo terminal=pts/1 res=success' 
```

**Output E.**

```text
$ stat -c '%y' /srv/fundicion/aleaciones.txt
2026-12-23 21:04:44.253282533 +0000
$ cat /srv/fundicion/aleaciones.txt
campana chica: molde 4, fundida en mayo
campana mediana: molde 7, fundida en junio
campana grande: molde 9, fundida en julio
```

**Output F.** The search by `_COMM` and three cards, with the fields the practice asks for in the same order:

```text
$ journalctl -b _COMM=sudo
Dec 23 21:04:44 fundicion sudo[519]:     maia : TTY=pts/1 ; PWD=/home/maia ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt
Dec 23 21:04:44 fundicion sudo[519]: pam_unix(sudo:session): session opened for user root(uid=0) by maia(uid=1000)
Dec 23 21:04:44 fundicion sudo[519]: pam_unix(sudo:session): session closed for user root
Dec 23 21:04:44 fundicion sudo[525]:     maia : TTY=pts/1 ; PWD=/home/maia ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt
Dec 23 21:04:44 fundicion sudo[525]: pam_unix(sudo:session): session opened for user root(uid=0) by maia(uid=1000)
Dec 23 21:04:44 fundicion sudo[525]: pam_unix(sudo:session): session closed for user root

{
	"MESSAGE" : "pam_unix(sudo:session): session closed for user root",
	"SYSLOG_IDENTIFIER" : "sudo",
	"_COMM" : "sudo",
	"_EXE" : "/usr/bin/sudo",
	"_UID" : "1000",
	"_AUDIT_LOGINUID" : "1000",
	"_PID" : "525"
}
{
	"MESSAGE" : "bruno : TTY=pts/9 ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt",
	"SYSLOG_IDENTIFIER" : "sudo",
	"_COMM" : "logger",
	"_UID" : "1000",
	"_PID" : "529"
}
{
	"MESSAGE" : "bruno : otro aviso",
	"SYSLOG_IDENTIFIER" : "sudo",
	"_COMM" : "logger",
	"_UID" : "1000",
	"_PID" : "531"
}
```

In other runs of the same lab, one of the fake cards or both also brought `_AUDIT_LOGINUID`, with the value 1000.
