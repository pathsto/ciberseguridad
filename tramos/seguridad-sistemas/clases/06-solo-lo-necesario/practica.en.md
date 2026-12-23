---
original: 50b6a48b7464
---
# The watering schedule service, line by line

The practice adds up to 175 minutes in seven parts. You can stop after finishing any of them: the “To pick up again” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn't.

**Choose a route** and note it down:

- **With a virtual machine:** one of your own, with Debian 13 and an account that can use `sudo`. You do everything. Don't use a machine from work or one someone else uses.
- **With saved output:** you write the same unit file and the same predictions, and where it says “run” you read the output named there, at the end of the practice or in the `ejemplo` folder. It's real output from this lab. Next to each result note “read”, not “ran”.

Don't open the saved output before writing your prediction.

**If something fails** and the instructions don't warn you about it, don't go on to the next step. Note down the command and the message, and look at “If something fails” in the README. At any point, `sudo bash vivero.sh borrar` removes what the lab created and you can start over.

## 1. Read and get ready (35 min)

1. In [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html), use your browser's search and read the entry for each of these: `DynamicUser=`, `CapabilityBoundingSet=`, `NoNewPrivileges=`, `ProtectSystem=` and `InaccessiblePaths=`. It's a very long page: don't read all of it. Note down in your own words:
   - which restrictions come with `DynamicUser=`;
   - which folders `ProtectSystem=strict` leaves out, and which directives make exceptions for others;
   - what happens with a path that has a hyphen in front;
   - what it recommends combining these restrictions with, and why.
2. If you have a virtual machine, take a snapshot of it (a copy of its state, to go back to). Then install what's missing:

   ```sh
   sudo apt install python3 curl
   ```

3. Get the lab inside the virtual machine and go into its folder. `tar` unpacks and `cd` changes folder:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/06-solo-lo-necesario
   ```

   With saved output, download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) on your computer and open that same folder.
4. Read `vivero.sh` before running it: it's going to run as root. Then:

   ```sh
   sudo bash vivero.sh crear
   ```

   With saved output, make the copy you're going to edit yourself: create a `trabajo` folder inside the lab's folder and copy `turnos.service` into it. In a terminal, `mkdir -p trabajo && cp -n turnos.service trabajo/`.

**To pick up again:** save your notes from the reading.

## 2. Is it needed? (15 min)

Fictional case. `servicios.csv` is Irupé's list, with the machine's in-house services and what each one is for.

1. Run the three commands and look for the nursery's services among the system's:

   ```sh
   systemctl list-units --type=service --state=running
   systemctl list-unit-files --type=service --state=enabled
   sudo ss -ltnp
   ```

   They're long lists: `q` closes the one that opens full screen. With saved output: **output A**.
2. For `etiquetas`, gather four facts and write next to each one what it tells you: `systemctl cat etiquetas`, `sudo journalctl -u etiquetas`, `systemctl list-dependencies --reverse etiquetas` and its line in `servicios.csv`. Which of the four decides?
3. Copy this table and fill it in with your prediction, `yes` or `no`, before running anything:

   | After | Is it running now? (`is-active`) | Does it start with the machine? (`is-enabled`) |
   | --- | --- | --- |
   | `sudo systemctl stop etiquetas` | | |
   | `sudo systemctl start etiquetas` and then `sudo systemctl disable etiquetas` | | |
   | `sudo systemctl disable --now etiquetas` | | |

4. Run the three rows in order and, after each one, `systemctl is-active etiquetas` and `systemctl is-enabled etiquetas`. With saved output: **output B**.
5. Which port is no longer listed in `sudo ss -ltnp`? Note down the command that undoes it all, in case someone complains.

**To pick up again:** save the table and your reason for disabling it.

## 3. What `turnos` can do today (25 min)

1. Read `turnos.py` and its unit file, `turnos.service`. Write the table of what it needs: what it reads, where it writes and which port it opens.
2. Check that it answers, and look at which account it runs as and what it noted down. `curl -i` sends a request and shows the response code:

   ```sh
   curl -i http://127.0.0.1/
   ps -o user,pid,args -C python3
   sudo cat /var/lib/turnos/consultas.txt
   ```

   With saved output: **output G**.

3. Read `sonda.py`, the probe. It tries twelve things and shows `sí` (yes) or `no`, with the reason; the README says what each line is. The first three are what `turnos` needs. The six in the middle, what it doesn't. The last three are to be looked at separately. The lab put three things there for the test:
   - `/srv/vivero-quintral/comun`, a folder where anyone can write;
   - `/srv/vivero-quintral/pagos`, which belongs to another task and was left open to every account;
   - `/tmp/aviso-de-otro-programa.txt`, which `sonda.sh` creates and deletes on each run.
4. Write down what you expect on each line with the unit file as it is. Then run the probe. `tee` shows the output and also saves it:

   ```sh
   sudo bash sonda.sh | tee trabajo/paso-0.txt
   ```

   With saved output: `ejemplo/paso-0.txt`.
5. How many of the six things it doesn't need can it do? Does `turnos.py` do any of them? So what are you looking at?

**To pick up again:** save the table of what it needs and `trabajo/paso-0.txt`.

## 4. An account and a permission (35 min)

At each step you add **one** line below `[Service]` in `trabajo/turnos.service`, with an editor, for example `nano trabajo/turnos.service`. Then you always repeat the same thing:

```sh
sudo install -m 644 trabajo/turnos.service /etc/systemd/system/turnos.service
sudo systemctl daemon-reload
sudo systemctl restart turnos
systemctl status turnos --no-pager
curl -i --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1/
sudo bash sonda.sh | tee trabajo/paso-1.txt
diff trabajo/paso-0.txt trabajo/paso-1.txt
```

`install -m 644` copies the file with those permissions. `daemon-reload` asks systemd to read the unit files again. On each round add one to the numbers in the last two commands: `diff` shows only what changed. Lines with `<` are from before and those with `>`, from now.

The `--retry` options make `curl` keep trying for a few seconds, because `restart` finishes before `turnos` opens the port. The last answer is the one that counts. In the steps where the service has to fail, that is expected too: if it didn't start, `curl` warns that it is retrying and ends by saying it couldn't connect (`Failed to connect`); if it started and answers with a 500 error, it shows the same answer several times.

With saved output, write the line in your file, note down the prediction and compare `ejemplo/paso-0.txt` with `ejemplo/paso-1.txt`, and so on. **Output C** shows what the service answers in the first three steps.

Keep this table. The third and fourth columns go in **before** running:

| Step | Line | Will it answer? | Which lines of the probe will change? | What happened |
| --- | --- | --- | --- | --- |
| 1 | `User=turnos` | | | |
| 2 | `AmbientCapabilities=CAP_NET_BIND_SERVICE` | | | |
| 3 | `StateDirectory=turnos` | | | |
| 4 | `CapabilityBoundingSet=CAP_NET_BIND_SERVICE` | | | |
| 5 | `NoNewPrivileges=yes` | | | |

1. Before step 1, create the account: a system one, with no home folder and with a shell that doesn't open any terminal.

   ```sh
   sudo useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin turnos
   ```

2. **Steps 1 and 2.** Here the service is expected to stop working. Don't fix it any other way: look in `sudo journalctl -u turnos -n 20` for the line that says what it's missing, and note down whether `restart` told you. In step 1 there's one reason in view and another that only appears in step 2.
3. **Step 3.** It has to answer again. Look at `ls -l /var/lib/turnos`: who owns the file root had created now? With saved output: **output G**.
4. **Steps 4 and 5.** The service answers the same as before. How do you know the line did something? Write down which change in the probe shows it. Why doesn't step 4 alone stop `subir-a-root`?

**To pick up again:** save the table, `trabajo/turnos.service` and the probe output. If you restarted the virtual machine, `turnos` starts with the last unit file you copied.

## 5. Narrowing what it sees (30 min)

Go on with the same method and the same table:

| Step | Line |
| --- | --- |
| 6 | `ProtectSystem=strict` |
| 7 | `PrivateTmp=yes` |
| 8 | `InaccessiblePaths=/srv/vivero-quintral/pagos` |

1. **Step 6.** Before running it, write down what you expect from `escribir-comun`, `leer-pagos` and `leer-passwd`. Then also look at the reason next to each `no`. Which one changed its reason without changing its answer?
2. **Steps 7 and 8.** For each one, note down both sides: what it can no longer do and how you checked that it still does its job. With saved output, the side that works is in **output G**.
3. **What it still reads.** Read-only stops writing. With the unit file from step 8, which common files does it still read? The probe shows one. Look for another two in `/etc` that any account can open, with `ls -l /etc`, and write down why you expect `turnos` to read them. With saved output, choose them from these three lines of `ls -l /etc`:

   ```text
   -rw-r--r-- 1 root root       5 Nov  8 20:20 debian_version
   -rw-r----- 1 root shadow   432 Dec 23 20:53 gshadow
   -rw-r--r-- 1 root root      13 Dec 23 20:53 hostname
   ```

4. **The hyphen trap.** Without touching your file: if you had written `/srv/vivero-quintral/pago`, without the `s`, what would happen on starting? And with `-/srv/vivero-quintral/pago`? Write both answers and read **output D**. It's saved output for those with a virtual machine too.
5. Correcting the permissions of `pagos` is also the right thing to do, and whoever uses it has to decide. Which problem does that fix and which one does your line fix?

**To pick up again:** save the complete table and `trabajo/paso-8.txt`.

## 6. What's missing (15 min)

1. Run `systemd-analyze security turnos --no-pager`. With saved output: **output E**. The `✗` marks are restrictions the unit doesn't have. Choose **one** that `turnos` can accept, according to your table of what it needs. If in doubt, `ProtectHome=yes` works: the nursery doesn't keep anything for `turnos` in `/home`.
2. Add it as step 9, with its prediction and its two sides. If the probe has no test for the one you chose, write down what you'd have to try in order to test it. With saved output, use `ProtectHome=yes` and `ejemplo/paso-9.txt`.
3. The score went down. Read **output F**: two unit files with the same score. What can one do that the other can't? What does that tell you about the number?
4. Note down what you expect and run `sudo bash check.sh`. It starts `turnos` again with your unit file, sends it a request and runs the probe. With saved output, `bash check.sh archivo`, if you have Python 3: it reads your file, without running it.
5. Copy `trabajo` out of the virtual machine and clean up with `sudo bash vivero.sh borrar`.

**To pick up again:** save your final unit file and what `check.sh` said.

## 7. The tide station (20 min)

**No help.** On paper. Fictional case. At a small port, the service `mareas` works out the height of the water. It had a unit file that ran as root. Someone copied the one for `turnos`, changed the names, and took out and added what seemed right to them:

```ini
[Service]
User=mareas
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
InaccessiblePaths=-/srv/mareas/contrato
ExecStart=/usr/bin/python3 /opt/mareas.py
```

What's known about the service:

- it listens on port 8080;
- it reads `/home/estacion/lecturas` (the readings), which any account can read;
- it reads `/tmp/viento.csv` (the wind), which another program leaves every hour;
- it writes in `/srv/mareas/informes` (the reports), which belongs to the account `mareas`;
- it has no business in `/srv/mareas/contratos` (the contracts), which was left open to every account.

1. Which things it needs stop working, and which line breaks each one?
2. Which line gives a permission that isn't needed? Which line seems to protect something and doesn't?
3. Write the corrected unit file. If there's more than one way to fix something, choose one and say what it leaves open.
4. Which tests would you do, on both sides?
5. Why did copying a unit file that works for another service fail in two opposite ways?

## Saved output

Outputs A to F come from a run of the lab on Debian 13, with systemd 257, inside a container. That is why there are few system services and the machine is called `32c027f95a82`. In a virtual machine you will see more services, and other numbers and dates. The nursery's programs write their messages in Spanish.

### Output A: the services

```text
$ systemctl list-units --type=service --state=running --no-pager
  UNIT                     LOAD   ACTIVE SUB     DESCRIPTION
  etiquetas.service        loaded active running Etiquetas de Vivero Quintral
  getty@tty1.service       loaded active running Getty on tty1
  getty@tty2.service       loaded active running Getty on tty2
  getty@tty3.service       loaded active running Getty on tty3
  getty@tty4.service       loaded active running Getty on tty4
  getty@tty5.service       loaded active running Getty on tty5
  getty@tty6.service       loaded active running Getty on tty6
  systemd-journald.service loaded active running Journal Service
  turnos.service           loaded active running Turnos de riego de Vivero Quintral

Legend: LOAD   → Reflects whether the unit definition was properly loaded.
        ACTIVE → The high-level unit activation state, i.e. generalization of SUB.
        SUB    → The low-level unit activation state, values depend on unit type.

9 loaded units listed.

$ systemctl list-unit-files --type=service --state=enabled --no-pager
UNIT FILE              STATE   PRESET
etiquetas.service      enabled enabled
getty@.service         enabled enabled
systemd-pstore.service enabled enabled
turnos.service         enabled enabled

4 unit files listed.

$ ss -ltnp
State        Recv-Q       Send-Q             Local Address:Port             Peer Address:Port       Process
LISTEN       0            128                    127.0.0.1:8631                  0.0.0.0:*           users:(("python3",pid=156,fd=3))
LISTEN       0            5                      127.0.0.1:80                    0.0.0.0:*           users:(("python3",pid=155,fd=3))

$ systemctl cat etiquetas
# /etc/systemd/system/etiquetas.service
[Unit]
Description=Etiquetas de Vivero Quintral

[Service]
User=nobody
ExecStart=/usr/bin/python3 /opt/vivero-quintral/etiquetas.py

[Install]
WantedBy=multi-user.target

$ journalctl -u etiquetas --no-pager -o cat
/etc/systemd/system/etiquetas.service:5: Special user nobody configured, this is not safe!
Started etiquetas.service - Etiquetas de Vivero Quintral.
etiquetas: espero pedidos para la impresora

$ systemctl list-dependencies --reverse etiquetas --no-pager
etiquetas.service
● └─multi-user.target
●   └─graphical.target
```

The warning `Special user nobody configured` comes from systemd: `etiquetas` uses the `nobody` account, which several programs share. It does not change whether the service is needed.

### Output B: `stop`, `disable` and `disable --now`

```text
$ systemctl stop etiquetas
$ systemctl is-active etiquetas
inactive
$ systemctl is-enabled etiquetas
enabled

$ systemctl start etiquetas
$ systemctl disable etiquetas
Removed '/etc/systemd/system/multi-user.target.wants/etiquetas.service'.
$ systemctl is-active etiquetas
active
$ systemctl is-enabled etiquetas
disabled

$ systemctl disable --now etiquetas
Removed '/etc/systemd/system/multi-user.target.wants/etiquetas.service'.
$ systemctl is-active etiquetas
inactive
$ systemctl is-enabled etiquetas
disabled
$ ss -ltnp
State        Recv-Q       Send-Q             Local Address:Port             Peer Address:Port       Process
LISTEN       0            5                      127.0.0.1:80                    0.0.0.0:*           users:(("python3",pid=238,fd=3))
```

### Output C: what it answers in steps 1 to 3

Step 1, with `User=turnos`. `restart` showed no error. The program says it couldn't open port 80:

```text
$ systemctl status turnos --no-pager
× turnos.service - Turnos de riego de Vivero Quintral
     Loaded: loaded (/etc/systemd/system/turnos.service; enabled; preset: enabled)
     Active: failed (Result: exit-code) since Wed 2026-12-23 20:34:58 UTC; 970ms ago
   Duration: 45ms
 Invocation: 7393a1d3f9204daf81ecca699cd30739
    Process: 445 ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py (code=exited, status=1/FAILURE)
   Main PID: 445 (code=exited, status=1/FAILURE)
   Mem peak: 8.5M
        CPU: 41ms

Dec 23 20:34:58 32c027f95a82 systemd[1]: Started turnos.service - Turnos de riego de Vivero Quintral.
Dec 23 20:34:58 32c027f95a82 python3[445]: turnos: no pude abrir el puerto 80: [Errno 13] Permission denied
Dec 23 20:34:58 32c027f95a82 systemd[1]: turnos.service: Main process exited, code=exited, status=1/FAILURE
Dec 23 20:34:58 32c027f95a82 systemd[1]: turnos.service: Failed with result 'exit-code'.
```

Step 2, with `AmbientCapabilities=`. First the request, sent only once and without `--retry`, which says it couldn't be served and the reason is in the log; then the log:

```text
$ curl -i http://127.0.0.1/
HTTP/1.0 500 Internal Server Error
Server: BaseHTTP/0.6 Python/3.13.5
Date: Wed, 23 Dec 2026 20:35:03 GMT
Content-Type: text/plain; charset=utf-8
Content-Length: 59

No pude atender el pedido. El motivo está en el registro.

turnos: atiendo en 127.0.0.1:80
turnos: no pude atender: [Errno 13] Permission denied: '/var/lib/turnos/consultas.txt'
127.0.0.1 - - [23/Dec/2026 20:35:02] "GET / HTTP/1.1" 500 -
```

Step 3, with `StateDirectory=`: the same request returned 200 and the schedule.

### Output D: a mistyped path

Without the hyphen, `/srv/vivero-quintral/pago`:

```text
$ systemctl status turnos --no-pager
× turnos.service - Turnos de riego de Vivero Quintral
     Loaded: loaded (/etc/systemd/system/turnos.service; enabled; preset: enabled)
     Active: failed (Result: exit-code) since Wed 2026-12-23 20:35:30 UTC; 1s ago
   Duration: 13ms
 Invocation: c715229d29d6411ca4f60e0b054b687f
    Process: 1868 ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py (code=exited, status=226/NAMESPACE)
   Main PID: 1868 (code=exited, status=226/NAMESPACE)
   Mem peak: 2.2M
        CPU: 7ms

Dec 23 20:35:29 32c027f95a82 systemd[1]: Started turnos.service - Turnos de riego de Vivero Quintral.
Dec 23 20:35:30 32c027f95a82 (python3)[1868]: turnos.service: Failed to set up mount namespacing: /srv/vivero-quintral/pago: No such file or directory
Dec 23 20:35:30 32c027f95a82 (python3)[1868]: turnos.service: Failed at step NAMESPACE spawning /usr/bin/python3: No such file or directory
Dec 23 20:35:30 32c027f95a82 systemd[1]: turnos.service: Main process exited, code=exited, status=226/NAMESPACE
Dec 23 20:35:30 32c027f95a82 systemd[1]: turnos.service: Failed with result 'exit-code'.
```

With the hyphen. The last line comes from the probe:

```text
InaccessiblePaths=-/srv/vivero-quintral/pago
$ systemctl is-active turnos
active
leer-pagos        sí
```

### Output E: `systemd-analyze security` with the unit file from step 8

The lines for `SystemCallFilter=`, `RestrictNamespaces=` and `RestrictAddressFamilies=`, all marked `✗`, and those for `CapabilityBoundingSet=~` are left out. The ones marked `✓` are already covered.

```text
$ systemd-analyze security --no-pager turnos.service
  NAME                                                        DESCRIPTION                                                        EXPOSURE
✗ RemoveIPC=                                                  Service user may leave SysV IPC objects around                          0.1
✗ RootDirectory=/RootImage=                                   Service runs within the host's root directory                           0.1
✓ User=/DynamicUser=                                          Service runs under a static non-root user identity
✓ NoNewPrivileges=                                            Service processes cannot acquire new privileges
✗ AmbientCapabilities=                                        Service process receives ambient capabilities                           0.1
✗ PrivateDevices=                                             Service potentially has access to hardware devices                      0.2
✗ ProtectClock=                                               Service may write to the hardware clock or system clock                 0.2
✗ ProtectKernelLogs=                                          Service may read from or write to the kernel log ring buffer            0.2
✗ ProtectControlGroups=                                       Service may modify the control group file system                        0.2
✗ ProtectKernelModules=                                       Service may load or read kernel modules                                 0.2
✗ SystemCallArchitectures=                                    Service may execute system calls with all ABIs                          0.2
✗ MemoryDenyWriteExecute=                                     Service may create writable executable memory mappings                  0.1
✗ RestrictSUIDSGID=                                           Service may create SUID/SGID files                                      0.2
✗ ProtectHostname=                                            Service may change system host/domainname                               0.1
✗ LockPersonality=                                            Service may change ABI personality                                      0.1
✗ ProtectKernelTunables=                                      Service may alter kernel tunables                                       0.2
✗ RestrictRealtime=                                           Service may acquire realtime scheduling                                 0.1
✓ ProtectSystem=                                              Service has strict read-only access to the OS file hierarchy
✓ SupplementaryGroups=                                        Service has no supplementary groups
✗ DeviceAllow=                                                Service has no device ACL                                               0.2
✓ PrivateTmp=                                                 Service has no access to other software's temporary files
✗ ProtectProc=                                                Service has full access to process tree (/proc hidepid=)                0.2
✗ ProcSubset=                                                 Service has full access to non-process /proc files (/proc subset=)      0.1
✗ ProtectHome=                                                Service has full access to home directories                             0.2
✗ PrivateNetwork=                                             Service has access to the host's network                                0.5
✗ PrivateUsers=                                               Service has access to other users                                       0.2
✓ KeyringMode=                                                Service doesn't share key material with other services
✓ Delegate=                                                   Service does not maintain its own delegated control group subtree
✗ IPAddressDeny=                                              Service does not define an IP address allow list                        0.2
✓ NotifyAccess=                                               Service child processes cannot alter service state
✓ PrivateMounts=                                              Service cannot install system mounts
✗ UMask=                                                      Files created by service are world-readable by default                  0.1

→ Overall exposure level for turnos.service: 6.2 MEDIUM :-|
```

### Output F: two unit files and their scores

The unit file from step 8, and one line from its probe:

```text
→ Overall exposure level for turnos.service: 6.2 MEDIUM :-|
escribir-comun    no   Read-only file system
```

The same unit file, with `ReadWritePaths=/srv/vivero-quintral/comun`:

```text
→ Overall exposure level for turnos.service: 6.2 MEDIUM :-|
escribir-comun    sí
```

### Output G: the service, outside the probe

It comes from another run, the same as the first. As it came, `turnos` answers 200 with the schedule. It runs as root and the file belongs to root:

```text
$ ps -o user,pid,args -C python3
USER         PID COMMAND
root         243 /usr/bin/python3 /opt/vivero-quintral/turnos.py
$ ls -l /var/lib/turnos
total 4
-rw-r--r-- 1 root root 40 Dec 23 20:53 consultas.txt
$ cat /var/lib/turnos/consultas.txt
2026-12-23T20:53:36
2026-12-23T20:53:37
```

After step 3:

```text
$ ls -l /var/lib/turnos
total 4
-rw-r--r-- 1 turnos turnos 80 Dec 23 20:53 consultas.txt
```

In each of steps 4 to 9, the same request returned 200.
