---
original: cf6bab7c10a8
---

# Cases to validate yourself in Systems security and identity

Two cases, each with its variant. All of them are **fictional** and none comes from the classes: they mix what you saw throughout the stage. No case tells you which class applies. Choosing it is part of the work.

**They are solved on paper.** You do not need to open a terminal, `sudo` or a virtual machine. The machines, the people and the outputs are made up: the outputs are cut down, and we wrote them for the case. The [README](README.md) says what we checked on a real Debian and what we did not. The addresses are reserved for documentation.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes, without searching and without help**, in writing or out loud while recording yourself. The questions go in order: answer each one before reading what follows. Question 2 names the fixes, so reading it early answers question 1 for you. Allow between 70 and 100 minutes to answer and about 25 to compare; this is an estimate, not a limit. You can take a break after question 2.
2. **Write down your confidence.** Before comparing, rate each question from 1 (very little) to 5 (a lot).
3. **Compare and tick.** In “To compare”, first read only the fact for question 2. Stop there and write whether you were right, why, and what that fact does not show. Then read the rest and tick the [checklist](lista.md) with your sentence next to each box.
4. **Another day, the variant.** Without looking at the earlier work, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. Different things drifted, and in different places: do not expect the same answer.

If a criterion stays at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.md) is optional: a text to paste into your own assistant, which gives you a practice oral exam with new cases and does not decide whether you passed.

Each case has six questions, one per criterion on the checklist. First, a machine that drifted from its access table. Then a log, two tokens, a decision about permissions and two questions from earlier stages. Anything you need that was not covered in the classes is explained in the case.

**What holds for all four cases**

- **The machines** run Debian 13. The table is what is planned. Something **drifted** if an output shows that it does not meet its row; if it breaks more than one, naming one is enough. Whatever the row leaves open can change without drifting. Take it as checked that whoever administers can do everything with `sudo`.
- **The probe** is a test command that runs with the same account and the same isolation options as the service. It shows what a program in that place could do.
- **The log.** It is complete in whatever the rules ask to record, and nobody changed it. The times are from the machine's clock, unless the case says otherwise. In audit lines the date is month/day/year.
- **Two labels for each sentence.** *It shows it*: the lines in the case, alone or together, are enough to state it. *It does not show it*: they are not enough, or they say the opposite.
- **The tokens.** Each one's signature has already been checked with the expected issuer's key, and it is fine. `exp` is the time from which it is no longer accepted. A token is accepted only if every check the case names is met.

---

## Case A · The alfajor factory

It is December 1. A factory that makes alfajores, filled biscuits, has a machine, `dulce`, with the service `pedidos` (“orders”). This service asks another one, `deposito` (“warehouse”), for data, using a key.

| Who or what | What is planned |
|---|---|
| Noelia | Logs in with her SSH key. Administers: can do everything with `sudo` |
| Bastián | Logs in with his key. With `sudo` he can restart `pedidos.service` and nothing else |
| Rufina | Logs in with her key. Can do nothing with `sudo` |
| Edgar | Left on November 27. Has no way to log in |
| All accounts | Nobody logs in with a password, whether by typing it or by answering prompts |
| `pedidos` | Runs as its own account. Reads `/srv/alfajores` and does not write there. Writes to `/var/lib/pedidos`. Does not read `/srv/sueldos` (“salaries”) |
| Key for `deposito` | `k5` works. `k4` is retired |
| Backup | Scheduled once a day, between 1:00 and 5:00. The exact time is left open |

Noelia logged in with her key and collected these outputs with `sudo`. Bastián logged in with his that same morning.

```text
S1  sshd -T, three lines
    pubkeyauthentication yes · passwordauthentication no · kbdinteractiveauthentication no

S2  passwd -S edgar                     edgar L 2026-11-27 0 99999 7 -1
    chage -l edgar                      Account expires : never
    /home/edgar/.ssh/authorized_keys    ecdsa-sha2-nistp384 AAAA…hQ== edgar@portatil

S3  sudo -l -U bastian                  (root) /usr/bin/systemctl restart pedidos*

S4  systemctl cat pedidos.service
    [Service]
    User=pedidos
    StateDirectory=pedidos
    StateDirectoryMode=0750
    ProtectSystem=strict
    NoNewPrivileges=yes
    ExecStart=/usr/bin/python3 /srv/alfajores/pedidos.py

S5  Probe for pedidos
    read /srv/alfajores/pedidos.csv        yes
    read /srv/sueldos/noviembre.csv        yes
    write to /srv/alfajores                no
    write to /var/lib/pedidos              yes

S6  Request to deposito                 with k5: 200 · with k4: 401

S7  Backup                              today: OnCalendar=*-*-* 03:40:00
                                        noted in October: 02:15:00
```

In `sshd`, whatever is not shown is as Debian ships it. In the `sudo` rule, `*` accepts any text, spaces included. `sshd` and `pedidos` were restarted yesterday, with these same files.

1. **What drifted.** **Three** things drifted. For each one: which row it breaks, which output shows it and what could happen because of it. Then say what changed without drifting, and which row cannot be checked from these outputs, with the command you would use to look at it. Also write a minimal fix for each one. **Do it before reading on: question 2 names them.**
2. **The fix and what you expect.** Noelia applies the fixes in two goes:
   - **At 11:00** she runs `usermod -e 1 edgar`. In the `pedidos` unit she adds `InaccessiblePaths=/srv/sueldos` and runs `systemctl daemon-reload`. She restarts nothing and does not touch the `sudo` rule.
   - **At 12:00** she changes Bastián's rule to `/usr/bin/systemctl restart pedidos.service` and restarts `pedidos`.

   Write what you expect in each test at 11:10 and at 12:10, and why:
   - P1: Edgar tries to log in with his key.
   - P2: does `sudo` allow Bastián `systemctl restart pedidos.service`? `sudo` is asked, without running anything.
   - P3: and `systemctl restart pedidos.service ssh.service`?
   - P4: Noelia, as `root`, lists `/srv/sueldos` as the running `pedidos` process sees it.
   - P5: `pedidos` answers a request.

   What else would you test again before calling it finished?

**The log.** It is December 3 and everything above is already fixed. There is an audit rule on `/srv/sueldos` that records what is opened for writing and changes of permissions: `-p wa`. The account numbers are 1000 for `noelia`, 1001 for `bastian` and 1002 for `rufina`.

```text
R1  type=LOGIN msg=audit(12/03/26 16:02:10.114:210) : pid=2210 uid=root
      old-auid=unset auid=noelia old-ses=4294967295 ses=14 res=yes
R2  type=USER_CMD msg=audit(12/03/26 16:05:31.420:233) : pid=2290 uid=noelia auid=noelia ses=14
      msg='cwd=/home/noelia cmd=tee -a /srv/sueldos/noviembre.csv exe=/usr/bin/sudo res=success'
R3  type=PATH msg=audit(12/03/26 16:05:31.460:236) : item=0 name=/srv/sueldos/noviembre.csv
    type=SYSCALL msg=audit(12/03/26 16:05:31.460:236) : syscall=openat success=yes
      a2=O_WRONLY|O_CREAT|O_APPEND pid=2293 auid=noelia uid=root ses=14 comm=tee exe=/usr/bin/tee
R4  journal, 16:20:02
      SYSLOG_IDENTIFIER=sudo  _COMM=logger  _UID=1002
      MESSAGE=noelia : PWD=/home/noelia ; USER=root ; COMMAND=/usr/bin/rm /srv/sueldos/octubre.csv
R5  stat, run at 18:00
      /srv/sueldos/noviembre.csv   Modify: 2026-12-03 09:12:44
```

3. **What it shows.** Classify each sentence as “it shows it” or “it does not show it” and quote the line and the field. For the ones it does not, say which line contradicts it or what is missing.
   - a) “From session 14, opened with the account `noelia`, someone asked with `sudo` to run `tee -a` on `noviembre.csv`.”
   - b) “At 16:05 a line was added to `noviembre.csv`.”
   - c) “The process that opened `noviembre.csv` for writing ran as `root`, and came from a session of `noelia`.”
   - d) “At 16:20, Noelia asked with `sudo` to delete `octubre.csv`.”
   - e) “That afternoon nobody read `noviembre.csv`.”

**The tokens.** Rufina signs in to the application `vales` (“vouchers”) with the account she has at the factory's provider. It is 10:20:00. `vales` checks the issuer, that `vales` is among the audiences, the expiry with no leeway at all and the nonce it generated for that attempt. It also trusts `turnos` (“shifts”), another application of the factory. Two identity tokens arrive, in two different attempts:

```text
        T1                              T2
iss     https://entrada.dulce.test      https://entrada.dulce.test
sub     rufina-08                       rufina-08
aud     ["vales", "turnos"]             vales
azp     vales                           vales
exp     10:20:30                        10:34:00
nonce   n-71-q8                         n-64-c2

Each one's attempt had stored    n-71-q8 (T1)     n-72-w5 (T2)
```

4. **Two tokens.** Is each one accepted? Name the field that decides the rejection, and say what looks odd about the other but is not enough to reject it. Then say two things the accepted token does not say.
5. **A decision about permissions.** Rufina has to read `/var/lib/pedidos/errores.txt` (“errors”), without changing it. In that folder there is also `clientes.csv` (“customers”), which she must not read. Rufina is not in the group `pedidos`. She has a password, which only `sudo` asks her for. The table will be updated with whatever is decided. There are three proposals:

   ```text
   drwxr-x---  pedidos pedidos  /var/lib/pedidos
   -rw-r-----  pedidos pedidos  /var/lib/pedidos/errores.txt
   -rw-r-----  pedidos pedidos  /var/lib/pedidos/clientes.csv
   ```

   - Bastián: add Rufina to the group `sudo`.
   - Edgar had left a rule in writing, which nobody added to `sudo`: `rufina ALL=(root) /usr/bin/less /var/lib/pedidos/errores.txt`. With `less` open you can view another file (`:e`) and run a command (`!`).
   - Noelia: `rufina ALL=(pedidos) /usr/bin/cat /var/lib/pedidos/errores.txt`.

   What does each one achieve and what does it leave too open? Choose one or write your own. Give one test that has to pass and one that has to fail.
6. **Two earlier stages.** **(a)** From *Computer architecture and operating systems*: someone proposes leaving `errores.txt` at `-rw-r--r--` and touching nothing else. Could Rufina read it, without `sudo`? Which permission decides? **(b)** From *Introduction to security*: defence in depth combines preventing, detecting and responding. Which layer is the expiry of Edgar's account, and which is the audit rule? Which layer is missing if nobody knows what to do when a line turns up that they did not expect?

### To compare (A)

**Fact for question 2.**

```text
                                              11:10            12:10
P1  Edgar, with his key                       refused          refused
P2  Bastián, restart pedidos.service          allowed          allowed
P3  Bastián, restart pedidos.service and ssh  allowed          not allowed
P4  /srv/sueldos, as the process sees it      noviembre.csv    nothing
P5  pedidos answers                           yes              yes
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **What drifted.**
  - **Edgar (S2).** The `L` says the password is locked, and nothing else. The account does not expire, his key is still in the file and `sshd` accepts keys (S1). He can get in.
  - **Bastián's rule (S3).** The `*` at the end also accepts a space and another name: `restart pedidos.service ssh.service`. He can restart other services.
  - **`pedidos` and the salaries (S5).** The probe could read `noviembre.csv`. `ProtectSystem=strict` (S4) prevents writing, not reading.
  - **Changed without drifting:** the time of the backup (S7). 3:40 is within what the row leaves open.
  - **Not checked:** Rufina's row. No output shows whether she gets in or what she can do with `sudo`. You look with `sudo -l -U rufina` and by asking her to log in with her key. Classes 1, 5, 6 and 15.
- **The fix.** Expire Edgar's account. Removing his key from `authorized_keys` also works, and doing both is better. Write the full name in the rule, without `*`. Prevent the reading with `InaccessiblePaths=/srv/sueldos` and restart the service. Taking away the `pedidos` account's read permission on that folder also counts.
- **What you expect in each round.**
  - **P1:** the expiry is checked at login, so it takes effect at once.
  - **P2 and P3:** the old rule allowed both. The new one allows only the first. Looking only at P2 would not have shown the change.
  - **P4:** at 11:10, the unit's file already says something else and the process is the earlier one. `daemon-reload` rereads the unit; the process starts living with that rule when it restarts.
  - **They do not show** that Edgar has no open session or program left running from before: the expiry does not cut those off. You look with `ps -u edgar`. Nor do they say anything about Rufina's row.
  - **Before finishing** you test the whole table, including what was not touched: that Noelia and Bastián still get in, that `pedidos` still writes to its folder and that `k4` still does not work. Classes 1, 5, 6 and 15.
- **What the log shows.**
  - **a)** It shows it. R1 ties session 14 to `auid=noelia`. R2 has `ses=14` and the `cmd`.
  - **b)** It does not show it. R3 shows that it was **opened** for writing. Opening is not changing: `tee -a` with nothing to add opens it all the same. And R5 says the last modification was at 09:12.
  - **c)** It shows it. In R3, `uid=root` says which account it ran as, and `auid=noelia` with `ses=14`, which session it came from.
  - **d)** It does not show it. R4 looks like it comes from `sudo`, but `SYSLOG_IDENTIFIER` and `MESSAGE` are chosen by whoever writes. The fields with `_` are set by the journal: it was `logger`, from account 1002, `rufina`. Nor does it prove that Rufina wrote it in person.
  - **e)** It does not show it. The rule is `-p wa`: reads are not recorded. Having no lines says nothing.
  - Class 11.
- **Two tokens.** **T1 is accepted.** It expires in 30 seconds and names two audiences, and neither rules it out: it has not expired yet, `vales` is on the list and it trusts `turnos`. **T2 is rejected because of the nonce**: it has `n-64-c2` and that attempt had stored `n-72-w5`. It is the answer to another attempt, even though everything else is fine. T1 **does not say** what Rufina can do in `vales`: the application decides that. Nor that Rufina is at the keyboard in person. Class 13.
- **A decision about permissions.** The group `sudo` gives her everything. The rule with `less` lets her read the file, and also open any other or run a command as `root`. Noelia's is enough: it runs a program that only shows, with that exact file and as the account `pedidos`, not `root`. Adding her to the group `pedidos` would let her read `clientes.csv` too. **It has to pass:** `sudo -u pedidos /usr/bin/cat /var/lib/pedidos/errores.txt`. **It has to fail:** the same with `clientes.csv`. Another solution that gives only that counts: for example, an ACL that gives her `x` on the folder and read on that file, or a copy in a folder she can read, if you say who makes it. Class 5.
- **Two earlier stages.** **(a)** No. Rufina is not the owner and is not in the group, so on the folder she gets the permissions for others: `---`. Without `x` on the folder she does not reach the file, whatever the file says. Architecture, class 9. **(b)** The expiry prevents: it stops the login. The audit rule detects: it lets you see that something happened. Responding is missing: who looks, what they do first and whom they tell. Introduction to security, class 14.

---

## Case A2 · Variant (another day)

It is December 9. A glassware workshop has a machine, `copa`, with the service `catalogo`. This service asks another one, `stock`, what is available, using a key that starts with `cri_`.

| Who or what | What is planned |
|---|---|
| Samuel | Logs in with his SSH key. Administers: can do everything with `sudo` |
| Yamila | Logs in with her key. With `sudo` she can edit `/etc/catalogo/precios.conf`, through `sudoedit`, and nothing else |
| Otto | Logs in with his key. Can do nothing with `sudo`. Reads the machine's log, to report if something fails |
| Perla | Worked there until December 4. Has no way to log in and has nothing left running |
| SSH keys | Each person has only one: the one with the fingerprint Samuel noted |
| `catalogo` | Runs as its own account |
| Key for `stock` | The service and Samuel know it, nobody else |
| Log | Whatever is more than 60 days old is deleted. A shorter period is left open |

Samuel logged in with his key and collected these outputs with `sudo`. Yamila and Otto logged in with theirs that same morning.

```text
S1  sshd -T, three lines
    pubkeyauthentication yes · passwordauthentication no · kbdinteractiveauthentication no

S2  chage -l perla                      Account expires : Dec 05, 2026
    perla's authorized_keys             1 line
    ps -u perla -o pid,lstart,args      4417  Thu Dec  3 18:20:11 2026  python3 /home/perla/subir.py

S3  sudo -l -U yamila                   (ALL : ALL) ALL
                                        (root) sudoedit /etc/catalogo/precios.conf
    sudo -l -U otto                     User otto is not allowed to run sudo on copa.

S4  authorized_keys, how many lines     samuel: 1 · yamila: 1 · otto: 1

S5  systemctl cat catalogo.service
    [Service]
    User=catalogo
    LoadCredential=stock:/etc/catalogo/stock.clave
    Environment=NIVEL=detalle
    SyslogIdentifier=catalogo
    ExecStart=/usr/bin/python3 /opt/catalogo/catalogo.py

S6  journalctl -u catalogo, run as the account otto, the last line
    Dec 09 08:00:02 copa catalogo[812]: asking stock for copas.csv with the key cri_7Hq2…

S7  Log                                 today: MaxRetentionSec=45day
                                        noted in October: 30day
```

The `(ALL : ALL) ALL` in S3 comes from the group `sudo`. With `NIVEL=detalle` (“level=detail”), `catalogo` writes each whole request to the log. Without that option, it writes only if there was an error, and does not include the key. `stock` accepts the key `c7`, which is the one seen in S6. Samuel can issue another, `c8`, and retire either of them. `catalogo` was restarted yesterday, with this same unit.

1. **What drifted.** **Three** things drifted. For each one: which row it breaks, which output shows it and what could happen because of it. Then say what changed without drifting, and which row cannot be checked from these outputs, with the command you would use to look at it. Also write a minimal fix for each one. **Do it before reading on: question 2 names them.**
2. **The fix and what you expect.** Samuel applies the fixes in two goes:
   - **At 15:00** he removes Yamila from the group `sudo`. He removes `NIVEL=detalle` from the unit, runs `systemctl daemon-reload` and restarts `catalogo`.
   - **At 16:00** he issues `c8`, delivers it to `catalogo`, restarts it and retires `c7`. Then he stops Perla's processes.

   Write what you expect in each test at 15:10 and at 16:10, and why:
   - P1: Yamila logs in again and asks for `sudo systemctl stop catalogo`.
   - P2: Yamila edits `precios.conf` with `sudoedit`.
   - P3: Otto searches for `cri_` in all of the stored log of `catalogo`.
   - P4: Samuel makes a request to `stock` with `c7`.
   - P5: `ps -u perla`.

   What else would you test again before calling it finished?

**The log.** It is December 11 and everything above is already fixed. An AI agent, `agente-copas`, also works on `copa` and runs as its own account. To touch the data it goes through a gate, which records each request: who is calling, on whose behalf (`sub`) and what it decided. An audit rule records each attempt to open `/srv/cristal/copas.csv` for writing, whether it succeeds or not.

```text
R1  gate    17:02:10  caller=agente-copas sub=otto act=agente-copas jti=c-36
              asks=stock:leer copas.csv       accepted
R2  gate    17:04:55  caller=agente-copas sub=otto act=agente-copas jti=c-36
              asks=stock:escribir copas.csv   rejected: permission
R3  type=PATH msg=audit(12/11/26 17:06:20.808:512) : item=0 name=/srv/cristal/copas.csv
    type=SYSCALL msg=audit(12/11/26 17:06:20.808:512) : syscall=openat success=no exit=EACCES
      a2=O_WRONLY|O_CREAT|O_TRUNC ppid=1 pid=5120 auid=unset uid=agente-copas ses=unset comm=python3
R4  the agent's message in the chat, 17:08:00
      Done: I updated copas.csv, as Otto asked me to.
R5  stat, run at 18:00
      /srv/cristal/copas.csv   Modify: 2026-12-11 11:30:05
```

In the permissions, `leer` is read and `escribir` is write.

3. **What it shows.** Classify each sentence as “it shows it” or “it does not show it” and quote the line and the field. For the ones it does not, say which line contradicts it or what is missing.
   - a) “The agent updated `copas.csv` that afternoon.”
   - b) “The gate accepted a read request made by `agente-copas` on behalf of `otto`.”
   - c) “A process with the account `agente-copas` tried to open `copas.csv` for writing, and the system did not let it.”
   - d) “The 17:06 attempt came from a session Otto opened on `copa`.”
   - e) “Otto asked the agent to change `copas.csv`.”

**The tokens.** It is 12:05:00. The `stock` gate checks the issuer, that `aud` is `stock`, the expiry with no leeway at all, that the caller is the one in `act` and that what is asked for is in `scope`. The issuer is the expected one in both, and the caller has already shown its own credential. Two requests arrive, both to **read** `copas.csv`:

```text
              T1                            T2
caller        agente-copas                  agente-envios
sub           otto                          samuel
act           agente-copas                  agente-copas
aud           stock                         stock
scope         stock:leer                    stock:leer stock:escribir
exp           12:06:00                      12:15:00
jti           c-40                          c-38
```

4. **Two tokens.** Is each one accepted? Name the field that decides the rejection, and say what looks odd about the other but is not enough to reject it. Then say two things the accepted token does not say.
5. **A decision about permissions.** `catalogo` has to read the photos in `/srv/cristal/fotos`, without changing them. Only Otto, who uploads them, is in the group `fotos`; new ones get the same group and the same permissions. Yamila does not have to see them. There are three proposals:

   ```text
   drwxr-x---  otto fotos  /srv/cristal/fotos
   -rw-r-----  otto fotos  /srv/cristal/fotos/copa-azul.jpg
   ```

   - Otto: `chmod -R o+rX /srv/cristal/fotos`, which gives read access to the other accounts.
   - Yamila: have `catalogo` run with `User=root`.
   - Samuel: add `SupplementaryGroups=fotos` to the unit, which adds that group only to this service.

   What does each one achieve and what does it leave too open? Choose one or write your own. Give one test that has to pass and one that has to fail.
6. **Two earlier stages.** **(a)** From *Computer architecture and operating systems*: someone proposes moving `catalogo` to a container on the same machine, “so it has its own kernel and a flaw in `copa`'s kernel does not matter to it”. What is wrong, and what would have to be used for it to have a kernel of its own? **(b)** From *Introduction to security*: Samuel deletes the customers' home addresses and stops asking for them, because they are not needed. He also takes out insurance that pays back part of what a leak costs. Which response to the risk of the addresses leaking is each one? What does the second one not fix?

### To compare (A2)

**Fact for question 2.**

```text
                                    15:10                      16:10
P1  Yamila, stop catalogo           not allowed                not allowed
P2  Yamila, sudoedit precios.conf   yes                        yes
P3  Otto searches for cri_          appears, up to 15:00       appears, up to 15:00
P4  stock, with c7                  200                        401
P5  ps -u perla                     4417, subir.py             nothing
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **What drifted.**
  - **Perla (S2).** The account expired and she no longer gets in, even though her key is still in the file. But `subir.py` has been running since December 3: the expiry is checked at login and does not cut off what was already there.
  - **Yamila (S3).** She has the right rule and, on top of it, `(ALL : ALL) ALL`. She can do everything as `root`. `sudo` rules add up: the small one does not shrink the big one.
  - **The key for `stock` (S5 and S6).** `NIVEL=detalle` writes it to the log, and Otto reads the log. Someone else knows it.
  - **Changed without drifting:** how long the log is kept (S7). With 45 days, whatever goes over 60 is deleted too.
  - **Not checked:** the row about SSH keys. S4 counts lines and does not say **which** key each one is. You look with `ssh-keygen -lf` on each file, and compare the fingerprint with the one noted. Classes 1, 4, 5, 10 and 15.
- **The fix.** Stop Perla's processes (`pkill -u perla`). Remove Yamila from the group that gives her everything. Remove `NIVEL=detalle` **and** change the key: what Otto already saw is not erased. If you only removed the option, half is missing.
- **What you expect in each round.**
  - **P1 and P2:** when she leaves the group the big permission goes and the small one stays.
  - **P3:** the old line is still there at both times. Since the restart no new ones are written. Removing the option does not erase what was written.
  - **P4:** at 15:10, the key that was seen **still works**. It stops working when `stock` retires it, not when `catalogo` starts using another.
  - **P5:** nothing done at 15:00 touched Perla.
  - **They do not show** that nobody used `c7` while it could be seen: you look for that in the log of `stock`. Nor that Yamila has no session open from before, which keeps the groups it started with. That is why P1 asks her to log in again.
  - **Before finishing** you test the whole table: that `c8` gives 200, that `catalogo` answers, that Otto still reads the log and that Perla still does not get in. Classes 1, 5, 10 and 15.
- **What the log shows.**
  - **a)** It does not show it. The agent says so (R4), and the other lines say the opposite: the gate rejected it (R2), the system did not let it open the file (R3) and the file has not changed since 11:30 (R5).
  - **b)** It shows it. In R1, `caller`, `sub` and `accepted`. It shows both: who acted and on whose behalf.
  - **c)** It shows it. In R3, `uid=agente-copas`, `a2=O_WRONLY|O_CREAT|O_TRUNC` and `success=no exit=EACCES`.
  - **d)** It does not show it. `auid=unset` and `ses=unset` say that process does not come from a person logging in. R3 does not name Otto either.
  - **e)** It does not show it. `sub=otto` says whose permission it acts with, not what he asked for. Only the agent's message claims it. The record of what Otto wrote is missing.
  - Classes 11 and 14.
- **Two tokens.** **T1 is accepted.** It has one minute left, and it has not expired yet. **T2 is rejected because of `act`**: the permission is for `agente-copas` and the caller is `agente-envios`. A token can be copied; that is why the gate also looks at the caller's credential. Having a larger `scope` does not save it. T1 **does not say** what Otto asked the agent in words, or that the agent will make good use of what it reads. Class 14.
- **A decision about permissions.** Otto's lets `catalogo` read, and also any account on the machine, Yamila included. Yamila's lets it read, and also gives it everything `root` can do, so a flaw in the service costs much more. Samuel's is enough: the service adds a group that has only read access. **It has to pass:** the `catalogo` probe reads `copa-azul.jpg`. **It has to fail:** the probe tries to write there, or Yamila tries to read. Adding the account `catalogo` to the group `fotos` gives a similar permission and also counts. Classes 1 and 6.
- **Two earlier stages.** **(a)** A container uses the kernel of the machine it runs on: a flaw in `copa`'s kernel matters to it all the same. Having another kernel takes a virtual machine. Even then it runs on `copa`: if the machine goes down, so does it. Architecture, class 10. **(b)** Deleting the addresses and no longer asking for them is **avoiding**: what is not stored does not leak. The insurance is **sharing**: part of the cost comes back. It also counts if you said it transfers that part. It does not prevent the leak or make the data private again. Introduction to security, class 3.

---

## Case B · The cable car

It is December 14. A cable car for tourists has a machine, `cumbre`. A wind sensor sends it readings over SSH, and the program `partes.py` puts together the daily report (`parte`).

| Who or what | What is planned |
|---|---|
| Leandro | Logs in with his SSH key. Administers: can do everything with `sudo` |
| Zoe and Fabio | Each logs in with their own key, the one with the noted fingerprint. The comment at the end is left open. They can do nothing with `sudo` |
| All accounts | Nobody logs in with a password, whether by typing it or by answering prompts |
| Account `viento` (“wind”) | It belongs to the sensor. Its key runs `/usr/local/bin/guardar-viento` and nothing else: no other command, no terminal, no forwarding |
| `partes.py` | Reads `/srv/cumbre/datos` and writes to `/srv/cumbre/partes`. AppArmor keeps it from reading `/srv/cumbre/legajos` (“personnel files”) |
| Service `tablero` | Runs with the library from the package `libvagon2`, version `2.4.1-3+deb13u2` or later, which fixes a flaw |

`libvagon2` is made up. Leandro logged in with his key and collected these outputs with `sudo`. Zoe and Fabio logged in with theirs that same morning, and today's report was written at 06:00.

```text
S1  The password options, in sshd's files
    /etc/ssh/sshd_config
       12  Include /etc/ssh/sshd_config.d/*.conf
       58  PasswordAuthentication no
       62  KbdInteractiveAuthentication no
    /etc/ssh/sshd_config.d/10-visita.conf
        1  PasswordAuthentication yes

S2  viento's authorized_keys
    command="/usr/local/bin/guardar-viento" ecdsa-sha2-nistp384 AAAA…Zw== sensor

S3  ssh-keygen -lf, today                     384 SHA256:p4Tn…  zoe@casa  · 384 SHA256:Lk9e…  fabio@base
    noted in October                          384 SHA256:p4Tn…  zoe@oficina · 384 SHA256:Lk9e…  fabio@base
    sudo -l -U zoe, sudo -l -U fabio          not allowed to run sudo on cumbre.

S4  aa-status, the profile for partes.py      partes, in the complain list
    journal, 06:00:03
      apparmor="ALLOWED" operation="open" profile="partes" name="/srv/cumbre/legajos/turnos.txt"
      comm="partes.py" requested_mask="r" denied_mask="r"

S5  /proc/$PID/maps for tablero, the library's line
    /usr/lib/x86_64-linux-gnu/libvagon.so.2.4.1
```

In `sshd`, whatever is not shown is as Debian ships it, which allows forwarding. `sshd` was restarted yesterday, with these same files. Zoe, Fabio and Leandro have a password set. The `partes` profile allows what the `partes.py` row says. If it cannot read a file in another folder, the program skips it and goes on. An AppArmor profile is the list of what a program can do: in **enforce**, whatever is not on the list is denied; in **complain**, it is logged and gets through.

1. **What drifted.** **Three** things drifted. For each one: which row it breaks, which output shows it and what could happen because of it. Then say what changed without drifting, and which row cannot be checked from these outputs, with the command you would use to look at it. Also write a minimal fix for each one. **Do it before reading on: question 2 names them.**
2. **The fix and what you expect.** Leandro applies the fixes in two goes:
   - **At 10:00** he changes `10-visita.conf` to say `PasswordAuthentication no`. He does not reload `sshd`. In `viento`'s key he adds `restrict,` before `command=`.
   - **At 11:00** he runs `systemctl reload ssh` and puts the `partes` profile in enforce mode.

   Write what you expect in each test at 10:10 and at 11:10, and why:
   - P1: what `sshd -T` says about `passwordauthentication`.
   - P2: Zoe tries to log in from a program that offers only the password.
   - P3: the sensor sends a reading.
   - P4: with the sensor's key, someone asks for a port forward.
   - P5: `partes.py` runs: does it read `legajos`? Does it write the report?

   What else would you test again before calling it finished?

**The log.** These lines are from that same morning, before the fixes. `base` is another machine, and nobody compared its clock with `cumbre`'s. The audit rule on `/srv/cumbre/legajos` records reads and writes. Fabio is account 1002.

```text
R1  cumbre, audit
    type=CONFIG_CHANGE msg=audit(12/14/26 09:30:00.120:61) : auid=leandro op=add_rule key=legajos res=yes
R2  cumbre, journal, 09:41:07
      _COMM=sshd-session  _EXE=/usr/lib/openssh/sshd-session  _UID=0
      MESSAGE=Accepted password for fabio from 198.51.100.40 port 51220 ssh2
R3  cumbre, audit
    type=LOGIN msg=audit(12/14/26 09:41:07.300:77) : pid=3310 uid=root old-auid=unset auid=fabio ses=9 res=yes
R4  cumbre, audit
    type=PATH msg=audit(12/14/26 09:43:30.515:84) : item=0 name=/srv/cumbre/legajos/zoe.txt
    type=SYSCALL msg=audit(12/14/26 09:43:30.515:84) : syscall=openat success=yes
      a2=O_RDONLY pid=3342 auid=fabio uid=fabio ses=9 comm=less exe=/usr/bin/less key=legajos
R5  cumbre, journal, 09:45:12
      SYSLOG_IDENTIFIER=permisos  _COMM=logger  _UID=1002
      MESSAGE=Leandro authorized fabio to read the personnel files
R6  base, journal, 09:40:50
      MESSAGE=Accepted publickey for fabio from 198.51.100.40 port 49810 ssh2
```

3. **What it shows.** Classify each sentence as “it shows it” or “it does not show it” and quote the line and the field. For the ones it does not, say which line contradicts it or what is missing.
   - a) “Before 09:30 that day nobody read the personnel files.”
   - b) “At 09:41, someone logged in to the account `fabio` on `cumbre` with a password.”
   - c) “Leandro had authorized that reading.”
   - d) “That person logged in to `base` first and to `cumbre` 17 seconds later.”
   - e) “A process with the account `fabio`, from session 9, opened `zoe.txt` to read it.”

**The tokens.** It is 09:00:00. The application `boletos` (“tickets”) receives identity tokens from the cable car's provider. It checks the issuer, the audience, the expiry with no leeway at all, that attempt's nonce and that `typ` is `JWT`, ignoring case. Two arrive, in two different attempts:

```text
        T1                               T2
typ     jwt                              JWT
iss     https://entrada.cumbre.test      https://entrada.cumbre.test
sub     zoe-15                           leandro-01
aud     boletos                          boletos
iat     08:59:58                         08:50:00
exp     09:04:58                         09:00:00
nonce   v-20-m7                          v-21-r4

Each one's attempt had stored    v-20-m7 (T1)     v-21-r4 (T2)
```

4. **Two tokens.** Is each one accepted? Name the field that decides the rejection, and say what looks odd about the other but is not enough to reject it. Then say two things the accepted token does not say.
5. **A decision about permissions.** The ticket office uses a Windows machine. Zoe was seasonal staff and is now permanent: she has to be able to modify `precios.xlsx` (“prices”) and Windows does not let her. She was added to `Boleteria` (ticket office) and nobody remembered to take her out of `Temporada` (seasonal). There are other people who are in both groups, and they must **not** modify it. This is the file's permission, in the order in which Windows reads it:

   ```text
   1  CUMBRE\Temporada         DENY   write, append and delete
   2  CUMBRE\Boleteria         ALLOW  modify
   3  BUILTIN\Administrators   ALLOW  full control
   ```

   - Fabio: add Zoe to `Administrators`.
   - Zoe: add an entry that says `CUMBRE\zoe ALLOW modify`, below the others.
   - Leandro: take Zoe out of `Temporada`, and have her sign out and sign in again.

   What does each one achieve and what does it leave too open? Choose one or write your own. Give one test that has to pass and one that has to fail.
6. **Two earlier stages.** **(a)** From *Computer architecture and operating systems*: someone wants to fix the password row with a one-line script, `echo 'PasswordAuthentication no' >> /etc/ssh/sshd_config.d/10-visita.conf`, and runs it **three times** on the file in S1. How many lines are there at the end, and which value does `sshd` take when it reloads? How would you write it so that repeating it gives the same result, and the right one? **(b)** From *Introduction to security*: confidentiality, integrity and availability. Which one is broken when `zoe.txt` is read by someone who should not? And which one is put at risk if, once passwords are closed, Leandro loses his key on the day something urgent has to be changed on `cumbre`?

### To compare (B)

**Fact for question 2.**

```text
                                 10:10          11:10
P1  sshd -T                      no             no
P2  Zoe, password only           gets in        refused
P3  the sensor sends a reading   saved          saved
P4  forwarding, sensor's key     refused        refused
P5  partes.py reads legajos      yes            no
    partes.py writes the report  yes            yes
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **What drifted.**
  - **Passwords (S1).** `sshd` keeps the **first** value it reads. The `Include` is on line 12, so `10-visita.conf` is read before the `no` on line 58. Logging in with a password is possible.
  - **The sensor's key (S2).** `command=` sets the command, but does not take away the rest. `restrict` is missing: whoever has that key can ask for a forward and reach other ports from `cumbre`.
  - **`partes.py` (S4).** The profile is in complain mode: it logs and lets through. `ALLOWED` with `denied_mask="r"` means it read the file, and that in enforce mode it could not have.
  - **Changed without drifting:** the comment on Zoe's key (S3). The fingerprint is the same, so the key is the same.
  - **Not checked:** the `tablero` row. S5 says which file it has open and, since it does not say `(deleted)`, that it is the one on disk today. It does not say which version it is. You look with `dpkg-query -W libvagon2`, and `dpkg -S` on that file confirms it belongs to that package. Classes 3, 4, 7, 9 and 15.
- **The fix.** Have `10-visita.conf` say `no`, or delete it, and reload. Put `restrict,command="…"`. Put the profile in enforce mode, after checking in the log that it will not cut off anything `partes.py` needs.
- **What you expect in each round.**
  - **P1 and P2:** `sshd -T` reads the **files**, and they already say `no`. The `sshd` that is serving read them yesterday and goes on with the earlier value until it is reloaded. That is why you also test by logging in.
  - **P3 and P4:** `authorized_keys` is read at each login, so `restrict` takes effect at once, without a reload.
  - **P5:** it changes only at 11:00, with enforce. That it still writes the report shows the profile did not cut off too much.
  - **They do not show** that nobody logged in with a password while it was possible, or who did. That is in the log. Nor do they say anything about `tablero`.
  - **Before finishing** you test the whole table: that Zoe and Fabio log in with their key, that logging in by answering prompts also fails and that the sensor's key still gives no other command. Classes 3, 4, 7 and 15.
- **What the log shows.**
  - **a)** It does not show it. R1 says the rule was added at 09:30. The audit log has nothing from before, whether it happened or not. And S4 shows a read at 06:00, the one by `partes.py`.
  - **b)** It shows it. In R2, `Accepted password for fabio`. The fields `_COMM`, `_EXE` and `_UID` say that `sshd` wrote it, and not another program. It does not say who typed the password.
  - **c)** It does not show it. In R5, `_COMM=logger` and `_UID=1002`: that text was written by something running as the account `fabio` itself. Something that comes from Leandro is missing.
  - **d)** It does not show it. The times in R2 and R6 come from two clocks nobody compared. With a difference of 17 seconds, the order may be the other one. Nor does it prove it is the same person.
  - **e)** It shows it. In R4, `uid=fabio`, `ses=9`, `a2=O_RDONLY` and `success=yes`.
  - Class 11.
- **Two tokens.** **T1 is accepted.** `typ` being in lower case does not rule it out, because the check ignores case. **T2 is rejected because of `exp`**: it expires at 09:00:00 and it is 09:00:00. From that time on it is no longer accepted. T1 **does not say** what Zoe can do in `boletos`. Nor whether her account at the provider was closed after 08:59:58. Class 13.
- **A decision about permissions.** With Fabio's, Zoe gets to control the whole machine, and entry 1 still stops her: she is in `Temporada`. With Zoe's she cannot either: Windows reads in order, and what entry 1 denies has already decided. Leandro's is enough: without `Temporada`, entry 1 does not apply to her, and entry 2 allows her. She has to sign in again because the groups are written into her token when the session starts. Deleting entry 1 would also let her, and with her the other people who are in both groups. **It has to pass:** Zoe signs in again and modifies the file. **It has to fail:** someone who is still in both groups tries. Class 8.
- **Two earlier stages.** **(a)** There are four: the `yes` from the start and three `no`. `sshd` takes the first, `yes`, so it did not even fix the row. You have to say how the file must **end up**, not what to add to it: with `>` instead of `>>`, there is a single line however many times it runs. Comparing first and writing only if it is different also counts. Architecture, class 14. **(b)** The reading breaks **confidentiality**. Leandro's situation puts **availability** at risk: the machine works and the person who has to use it cannot. That is why you test logging in with the key before closing the rest, and keep a way to recover. Introduction to security, class 1.

---

## Case B2 · Variant (another day)

It is December 18. An olive oil mill has a machine, `prensa` (“press”). The program `mezclas.py` works out the blends and runs as a service.

| Who or what | What is planned |
|---|---|
| Mirta | Logs in with her SSH key. Administers: can do everything with `sudo` |
| Hilario | Logs in with his key. Can do nothing with `sudo` or by any other path |
| Candela | Logs in with her key. With `sudo` she can run `/usr/local/bin/limpiar`, without arguments, and nothing else |
| All accounts | Nobody logs in with a password, whether by typing it or by answering prompts |
| `limpiar` (“clean up”) | Deletes the old spreadsheets in `/srv/almazara/viejos`. Only Candela runs it, with `sudo` |
| `mezclas.py` | AppArmor keeps it from reading `/srv/almazara/compradores` (“buyers”) |
| Package `libtolva1` | Installed at version `3.2.1-4+deb13u4` or later, which fixes a flaw |
| Service `etiquetas` (“labels”) | Uses `libtolva1`, and the running process has already taken the fixed version |

`libtolva1` is made up. Mirta logged in with her key and collected these outputs with `sudo`. Hilario and Candela logged in with theirs that same morning.

```text
S1  sshd -T, four lines
    pubkeyauthentication yes · passwordauthentication no
    kbdinteractiveauthentication yes · usepam yes

S2  sudo -l -U hilario                  User hilario is not allowed to run sudo on prensa.
    sudo -l -U candela                  (root) /usr/local/bin/limpiar ""

S3  ls -l /usr/local/bin/limpiar        -rwsr-xr-x 1 root root 14480 Dec  2 11:05 /usr/local/bin/limpiar
    ls -ld /srv/almazara/viejos         drwxr-xr-x 2 root root 4096 Dec 17 09:00 /srv/almazara/viejos

S4  systemctl cat mezclas.service, the line that starts the program
    ExecStart=/usr/bin/python3 /opt/almazara/mezclas.py
    /etc/apparmor.d/mezclas, the first line of the profile
    profile mezclas /opt/almazara/mezclas.py {
    aa-status, the profile for mezclas.py  mezclas, in the enforce list
    /proc/$PID/attr/current for the running process
    unconfined

S5  dpkg-query -W libtolva1, today      libtolva1  3.2.1-4+deb13u5
    noted in November                   libtolva1  3.2.1-4+deb13u4
```

`limpiar` is a compiled program, not a script. In `sudo`, `""` at the end means “without arguments”. `mezclas.py` starts with `#!/usr/bin/python3` and is executable. The ordinary permissions on `compradores` let the account it runs as read it, and the profile allows everything else it needs. An AppArmor profile is the list of what a program can do: in **enforce**, whatever is not on the list is denied. It applies when the path named in its first line is executed; `unconfined` is a process with no profile. Mirta, Hilario and Candela have a password set.

1. **What drifted.** **Three** things drifted. For each one: which row it breaks, which output shows it and what could happen because of it. Then say what changed without drifting, and which row cannot be checked from these outputs, with the command you would use to look at it. Also write a minimal fix for each one. **Do it before reading on: question 2 names them.**
2. **The fix and what you expect.** Mirta applies the fixes in two goes:
   - **At 08:00** she sets `KbdInteractiveAuthentication no` and runs `systemctl reload ssh`. In `mezclas.service` she changes the line to `ExecStart=/opt/almazara/mezclas.py` and runs `systemctl daemon-reload`. She does not restart the service.
   - **At 09:00** she restarts `mezclas` and runs `chmod u-s /usr/local/bin/limpiar`.

   Write what you expect in each test at 08:10 and at 09:10, and why:
   - P1: Hilario tries to log in with his password, by answering prompts.
   - P2: Hilario runs `limpiar`, without `sudo`. Is the old spreadsheet left in the folder for the test deleted?
   - P3: Candela runs `sudo limpiar`, with another old spreadsheet.
   - P4: what `/proc/$PID/attr/current` says for the `mezclas` process.
   - P5: can `mezclas.py` read `compradores`?

   What else would you test again before calling it finished?

**The log.** It is December 21. The office uses a Windows machine, `oficina`. Lines R1 to R4 are from its security log: 4625 is a sign-in that failed and 4624, one that succeeded. R5 is from `despacho` (“dispatch”), a made-up application that runs on that same machine, records each **change** to a batch (`lote`) and does not record lookups.

```text
R1  07:58:11  4625  Account For Which Logon Failed: mirta    Source: 192.0.2.61   Logon Type: 3
R2  07:58:20  4625  Account For Which Logon Failed: mirta    Source: 192.0.2.61   Logon Type: 3
R3  07:58:34  4624  Subject: -              Logon ID: 0x0
                    New Logon: candela      Logon ID: 0x7A41C
                    Source: 192.0.2.61      Logon Type: 3
R4  08:02:00  4624  Subject: OFICINA$       Logon ID: 0x3E7
                    New Logon: hilario      Logon ID: 0x81B20
                    Source: 127.0.0.1       Logon Type: 2
R5  08:05:12  despacho  batch 218  destination: “Rosario” -> “Mendoza”   Logon ID: 0x7A41C
```

3. **What it shows.** Classify each sentence as “it shows it” or “it does not show it” and quote the line and the field. For the ones it does not, say which line contradicts it or what is missing.
   - a) “Session `0x81B20` was opened with the account `hilario`, not with `OFICINA$`.”
   - b) “Mirta got her password wrong twice.”
   - c) “From `192.0.2.61` there were two failed attempts to sign in with the account `mirta`.”
   - d) “That morning Hilario did not look at batch 218.”
   - e) “The destination of batch 218 was changed from a session opened with the account `candela`.”

**The tokens.** It is 15:10:00. The `lotes` gate checks the issuer, that `aud` is `lotes`, the expiry with no leeway at all, that the caller is the one in `act` (or the one in `sub`, if there is no `act`), that what is asked for is in `scope` and that the `jti` is not on its list of retired ones. Today the list has `m-12` and `m-17`. The issuer is the expected one in both, and the caller has already shown its own credential. Two requests arrive, both to **read** batch 220:

```text
              T1                            T2
caller        etiquetas                     agente-prensa
sub           etiquetas                     mirta
act           (none)                        agente-prensa
aud           lotes                         lotes
scope         lotes:leer                    lotes:leer
exp           15:20:00                      15:25:00
jti           m-21                          m-17
```

4. **Two tokens.** Is each one accepted? Name the field that decides the rejection, and say what looks odd about the other but is not enough to reject it. Then say two things the accepted token does not say.
5. **A decision about permissions.** The mill has a directory with Kerberos, with MIT's KDC. It is 11:00 and Hilario stops working there. He had signed in at 09:00: he has a TGT and a ticket for the service `planillas` (“spreadsheets”), and both expire at 19:00. He has to stop reading `planillas` **now**, and Candela and Mirta have to go on working with the tickets they already have. On each request `planillas` reads its own list of who may use it.

   In Kerberos, the **KDC** issues the tickets. The **TGT** is used to ask for others without typing the password again, and each service opens the tickets it receives with its own key, without asking the KDC. `-allow_tix` tells the KDC not to give that account a new TGT.

   There are three proposals:
   - Candela: `modify_principal -allow_tix hilario`, and nothing else.
   - Hilario: change the key of the service `planillas` and delete the old one, and nothing else.
   - Mirta: take Hilario off the `planillas` list and also run `modify_principal -allow_tix hilario`.

   What does each one achieve and what does it leave too open, or not closed? Choose one or write your own. Give one test that has to pass and one that has to fail.
6. **Two earlier stages.** **(a)** From *Computer architecture and operating systems*: once the `s` has been removed, Hilario runs `rm /srv/almazara/viejos/2025.csv`. The file is `-rw-rw-rw-` and belongs to `root`, and the folder, `drwxr-xr-x root root`. Can he delete it? Can he change what it says? Which permission decides each thing? **(b)** From *Introduction to security*, with STRIDE: someone finds out Hilario's password and logs in with it. Then, from that account, they get something to run as `root` thanks to the `s` on `limpiar`. Which category is each step, and why are they not the same?

### To compare (B2)

**Fact for question 2.**

```text
                                            08:10          09:10
P1  Hilario, answering prompts              refused        refused
P2  Hilario, limpiar                        deletes it     does not delete it
P3  Candela, sudo limpiar                   deletes it     deletes it
P4  the mezclas process                     unconfined     mezclas (enforce)
P5  mezclas.py reads compradores            yes            no
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **What drifted.**
  - **Passwords (S1).** `passwordauthentication no` closes one of the two doors. With `kbdinteractiveauthentication yes` and PAM, `sshd` asks the question and accepts the same password.
  - **`limpiar` (S3).** The `s` in place of the owner's `x`, with `root` as the owner, makes it run as `root` whoever launches it. Any account can execute it, so Hilario deletes too. `sudo -l` does not show it, because it does not go through `sudo`.
  - **`mezclas.py` (S4).** The profile is loaded and in enforce mode, and it is not applied: it is chosen by the program that is executed, which here is `/usr/bin/python3`. The process says `unconfined`. It can read `compradores`.
  - **Changed without drifting:** the package version (S5). `deb13u5` is later than `deb13u4`, and the row allows it.
  - **Not checked:** the `etiquetas` row. S5 says what is **installed**. A process that started earlier goes on with the old library. You look in `/proc/$PID/maps`: if it says `(deleted)`, it has to be restarted. Classes 3, 5, 7, 9 and 15.
- **The fix.** `KbdInteractiveAuthentication no` and reload. Remove the `s`: Candela does not need it, because `sudo` already gives her `root`. Start the program through its own path, and restart. `AppArmorProfile=mezclas` in the unit also counts.
- **What you expect in each round.**
  - **P1:** it was already reloaded, so it takes effect by 08:10.
  - **P2 and P3:** nothing changed in `limpiar` until 09:00. Afterwards it still works with `sudo`, and that is the planned row.
  - **P4 and P5:** at 08:10 the process is the earlier one, without a profile. Changing the unit does not change what is already running.
  - **They do not show** that Hilario or another account has not used `limpiar` since December 2, or that no other program with the `s` is left. You look for that with `find / -xdev -perm /6000`. Nor do they say anything about `etiquetas`.
  - **Before finishing** you test the whole table: that each person logs in with their key, that `sudo limpiar` with an argument fails and that `mezclas.py` still does its calculation. Classes 3, 5, 7 and 15.
- **What the log shows.**
  - **a)** It shows it. In R4, `New Logon` has `hilario` and `0x81B20`. `Subject` says who asked to open the session, which is the machine itself.
  - **b)** It does not show it. R1 and R2 say which **account** was tried, not who was at the keyboard. Something that places Mirta there is missing.
  - **c)** It shows it. R1 and R2: the 4625, the account and `Source`.
  - **d)** It does not show it. `despacho` does not record lookups. Having no lines says nothing.
  - **e)** It shows it. R5 and R3 have the same `Logon ID`, `0x7A41C`, and in R3 that session is `candela`'s. That it was Candela in person, no: from that same address another account had been tried earlier.
  - Class 11.
- **Two tokens.** **T1 is accepted.** Having no `act` does not rule it out: it is a service acting on its own, and the caller is the one in `sub`. **T2 is rejected because of `jti`**: `m-17` is on the list of retired ones, even though it has not expired and everything else matches. T1 **does not say** that `etiquetas` is healthy or that nobody else controls it. Nor what it will use the data for. Class 14.
- **A decision about permissions.** Candela's keeps Hilario from asking for a new TGT, and nothing else: the one he has goes on working until 19:00, and so does the ticket for `planillas`. Hilario's makes every ticket for `planillas` useless, Candela's and Mirta's included. And with the TGT he has, he can ask for another. Mirta's is enough: `planillas` looks at its list on each request, so the cut is immediate and only for him; `-allow_tix` closes what comes next. **It has to pass:** Candela reads `planillas` with the ticket she already had. **It has to fail:** Hilario asks for `planillas` with the ticket he already had. Trying a `kinit` is not enough. Class 12.
- **Two earlier stages.** **(a)** He cannot delete it: deleting changes the folder's list, and there he gets `r-x`, without `w`. He can change what it says, because for that the file's permission counts, `rw-`. Architecture, class 9. **(b)** Logging in with someone else's password is *spoofing*: it uses another person's identity. Running something as `root` is *elevation of privilege*: with the account they already have, they get more permission than they should. Introduction to security, class 11.
