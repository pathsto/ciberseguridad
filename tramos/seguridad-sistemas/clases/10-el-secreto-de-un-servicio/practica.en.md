---
original: 9667e53dfca9
---
# The turnos key, from one place to another

The practice adds up to 165 minutes in six parts. You can stop at the end of any of them: the “To resume” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for getting the result handed to you. In part 6, **no help**. Everything is free and needs no account.

**Before checking,** write what you expect to see. **Afterward,** compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

**Choose a path** and write it down:

- **With a virtual machine:** one of your own, with Debian 13 and an account that can use `sudo`. You do everything. Don't use a machine from work or one someone else uses.
- **With saved output:** you write the same unit file and the same predictions, and where it says “run” you read the output named there, at the end of the practice. It's real output from this lab. Next to each result write “read,” not “run.”

Don't open the saved output before writing your prediction.

The key is made up and opens nothing outside your machine. Treat it as if it were real anyway: in your notes write `k1` or `k2`, never the key.

**If something fails** and the instructions didn't warn you, don't go on to the next step. Write down the command and the message, and look at “If something fails” in the README. At any time, `sudo bash vivero.sh borrar` removes what the lab created and you can start again.

## 1. Reading and getting ready (30 min)

1. In [System and Service Credentials](https://systemd.io/CREDENTIALS/), in English, read the introduction and “Configuring per-Service Credentials.” Write down in your own words:
   - two reasons why an environment variable is problematic;
   - when the service receives the credential, and whether it can change while it runs;
   - what `SetCredential=` is for and what it isn't for.
2. In the [OWASP secrets guide](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), in English, read §2.7, “Secret Lifecycle.” Write down the five stages and, next to each one, who would do it at the nursery: the service, systemd, whoever issues the key or a person.
3. If you have a virtual machine, take a snapshot (a copy of its state, to go back to). Then install what's missing:

   ```sh
   sudo apt install python3 curl git
   ```

4. Get the lab inside the virtual machine and go into its folder. `tar` unpacks and `cd` changes folder:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/10-el-secreto-de-un-servicio
   ```

   With saved output, download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) on your computer and open that same folder.
5. Read `vivero.sh` before running it: it's going to run as root. Then:

   ```sh
   sudo bash vivero.sh crear
   curl -i http://127.0.0.1/
   ```

   `curl -i` sends a request and shows the response code: it has to be 200, with the schedule and the moisture. With saved output, create the copy you're going to edit yourself: in a terminal, `mkdir -p trabajo && cp -n turnos.service trabajo/`. In yours, where the key would go it says `CLAVE-DE-HUMEDAD` (moisture key).

The script creates three accounts without a password. `turnos` is the service's. `visita` (visitor) has no special permission. `soporte` (support) is in the group `systemd-journal`, which reads the whole log.

**To resume:** save your notes from the two readings.

## 2. Where it can be seen (40 min)

1. Read `turnos.py` as far as the function `pedir_humedad`. Which three places can it take the key from, and in what order? What does `--detalle` do?
2. Copy this table and fill it in with your prediction, `yes` or `no`, before searching for anything. The unit file is the one the script installed, with the key in the arguments:

   | Place | Does `visita` see it? | Does `soporte` see it? |
   | --- | --- | --- |
   | The process's arguments | | |
   | The process's environment | | |
   | The unit file | | |
   | What systemd answers | | |
   | The `turnos` log | | |
   | The Git history | | |

3. Search for it with the account `visita`, one command per place. The first one saves the process number, to use it in the two that follow:

   ```sh
   pid=$(systemctl show -P MainPID turnos)
   sudo -u visita ps -ww -o user,args -p $pid
   sudo -u visita cat /proc/$pid/environ
   sudo -u visita systemctl cat turnos
   sudo -u visita systemctl show turnos -p ExecStart -p Environment
   sudo -u visita journalctl -u turnos -n 3 -o cat --no-pager
   ```

   In `ps`, `-ww` keeps it from cutting the line short and `-o user,args` asks for the account and the command. `/proc/$pid/environ` is the process's environment. `systemctl cat` shows the unit file, and `systemctl show`, what systemd has loaded. In `journalctl`, `-u` chooses the service, `-n 3` asks for the last three lines and `-o cat`, only the message. With saved output: **output A**.
4. Repeat the last one with `soporte` instead of `visita`. What changed, and why?
5. Git is left. The folder `/srv/vivero-quintral/unidades` is a repository with the nursery's unit files:

   ```sh
   sudo git -C /srv/vivero-quintral/unidades log --oneline
   sudo git -C /srv/vivero-quintral/unidades show HEAD:turnos.service
   sudo git -C /srv/vivero-quintral/unidades log -p -S viv_
   ```

   `-C` says which folder to work in. `log --oneline` lists the commits. `show HEAD:turnos.service` shows the file as it is in the latest one. `log -p -S viv_` looks for the commits that added or removed that text, with their changes. `q` closes the screen. Which ones have the key? With saved output: **output B**.
6. Now all together. `buscar.py` (search) does the same search with four accounts and says `k1` where it finds it, without showing it. The README explains each line. Run it and compare with your table:

   ```sh
   sudo python3 buscar.py | tee trabajo/tabla-1.txt
   ```

   `tee` shows the output and also saves it. With saved output: **output C**.
7. **To the environment.** In `trabajo/turnos.service`, with an editor such as `nano`, remove `--clave` and what follows it, and add above `ExecStart=` a line `Environment=TURNOS_CLAVE=` with the key pasted at the end. Predict which lines of the table will change. Then install it, send a request and search again:

   ```sh
   sudo install -m 644 trabajo/turnos.service /etc/systemd/system/turnos.service
   sudo systemctl daemon-reload
   sudo systemctl restart turnos
   curl -i --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1/
   sudo python3 buscar.py | tee trabajo/tabla-2.txt
   diff trabajo/tabla-1.txt trabajo/tabla-2.txt
   ```

   `install -m 644` copies the file with those permissions. `daemon-reload` asks systemd to read the unit files again. `--retry` and `--retry-connrefused` make `curl` keep trying for a few seconds: `restart` finishes before `turnos` opens the port. If it warns that it will retry, wait: the last answer is the one that counts. `diff` shows only the lines that changed: with `<` the ones from before and with `>` the current ones. With saved output: **output D**.
8. Someone suggests closing off the unit file with `sudo chmod 600`. Write which lines would change and which wouldn't, and read **output E**. It's saved output for those with a virtual machine too.

**To resume:** save both tables. If you restarted the virtual machine, `turnos` starts with the last unit file you copied.

## 3. Delivering it with LoadCredential (35 min)

1. Create the folder and an empty file that only root reads. Then paste into it the key that's in your unit file:

   ```sh
   sudo install -d -m 700 /etc/turnos
   sudo install -m 600 /dev/null /etc/turnos/clave-humedad
   sudo nano /etc/turnos/clave-humedad
   sudo ls -l /etc/turnos
   ```

   `install -d` creates a folder. `/dev/null` is a file that's always empty: copying it leaves an empty one with the permissions already set. Why are the permissions created before writing the key, and not after? And why wasn't it done with `echo` and the key in the command?
2. In `trabajo/turnos.service`, remove the line `Environment=` and add the one that delivers the credential. The program looks for it under the name `clave-humedad`. Also decide what to do with `--detalle`, and write why.
3. Before installing it, make the prediction table with eight lines: the six from before, the key's file and the copy systemd leaves for the service. The columns are the four accounts.
4. Install it with the same commands as in part 2, step 7, up to `curl`. It has to answer 200. Look at where it took the key from and search again:

   ```sh
   sudo journalctl -u turnos -n 3 -o cat --no-pager
   sudo python3 buscar.py | tee trabajo/tabla-3.txt
   ```

   With saved output: `bash check.sh archivo`, if you have Python 3, reads your unit file without running it. Then, **output F**.
5. With `visita`, test the two new places and the unit file as it ended up:

   ```sh
   sudo -u visita cat /etc/turnos/clave-humedad
   sudo -u visita cat /run/credentials/turnos.service/clave-humedad
   sudo -u visita systemctl cat turnos
   ```

   What does `visita` find out about the key with the last one? Is it enough to read it?
6. In `tabla-3.txt`, in which places does `k1` still appear for an account that shouldn't see it? Which of your changes could have taken it out of there?
7. There's another copy that `buscar.py` doesn't look at, because you made it. Where was the key while you were working?

**To resume:** save `trabajo/turnos.service` and `trabajo/tabla-3.txt`.

## 4. Rotating it (25 min)

`emisor.py` plays whoever issues the keys for `humedad`. It calls them `k1`, `k2`, and never shows them.

1. See what there is, issue a new one and test both. `probar` (test) sends a request with the key from a file:

   ```sh
   sudo python3 emisor.py lista
   sudo python3 emisor.py emitir /etc/turnos/clave-humedad.nueva
   sudo python3 emisor.py probar /etc/turnos/clave-humedad
   sudo python3 emisor.py probar /etc/turnos/clave-humedad.nueva
   ```

   Before the third and the fourth, write what you expect from each. With saved output, for this whole part: **output G**, one command at a time.
2. Put the new one in the previous one's place. `mv` changes the name:

   ```sh
   sudo mv /etc/turnos/clave-humedad /etc/turnos/clave-humedad.vieja
   sudo mv /etc/turnos/clave-humedad.nueva /etc/turnos/clave-humedad
   ```

3. Without restarting, predict which one `turnos` is going to ask with. Check it. The second command shows the last line from `humedad`, which writes down the key's name:

   ```sh
   curl -s http://127.0.0.1/
   sudo journalctl -u humedad -n 1 -o cat --no-pager
   ```

4. Run `sudo systemctl restart turnos`, wait a few seconds and repeat both commands. If the first one doesn't show the schedule, repeat it before looking at the log.
5. Withdraw the previous one and run **the two tests of the rotation**. First write which code you expect in each:

   ```sh
   sudo python3 emisor.py retirar k1
   sudo python3 emisor.py probar /etc/turnos/clave-humedad.vieja
   curl -i http://127.0.0.1/
   ```

6. If you had withdrawn `k1` before step 4, what would `turnos` have answered? Write it and read **output H**, also if you have a virtual machine.
7. Search one last time and delete the old one:

   ```sh
   sudo python3 buscar.py | tee trabajo/tabla-4.txt
   sudo rm /etc/turnos/clave-humedad.vieja
   ```

   With saved output: **output I**. The parentheses mark a withdrawn key.

**To resume:** save `trabajo/tabla-4.txt` and the result of the two tests.

## 5. What each thing fixed (15 min)

1. Put together the table you take with you: the eight places, and which key an account that shouldn't have was seeing in `tabla-1.txt` and in `tabla-4.txt`.
2. In the log and in the history the table hardly changed. Why doesn't it matter the same way anymore? Answer in two sentences why deleting the key from the file wasn't enough.
3. What would have happened with `k2` if you had left `--detalle`?
4. Write down what you expect and run `sudo bash check.sh`. It restarts `turnos`, repeats the search and tests `k1`. With saved output you already used `bash check.sh archivo`: which of all this can't it check?
5. Copy `trabajo` outside the virtual machine and clean up with `sudo bash vivero.sh borrar`.

**To resume:** save your table and what `check.sh` said.

## 6. The buoy (20 min)

**No help.** On paper. Fictional case. A sailing club has a buoy that measures the wind. Two services ask it for data with **the same key**, `k7`: `tablero`, which shows it on a screen, and `alarma`, which gives a warning over the radio when it's time to return to port. Today is Saturday, there are sailboats on the water and wind is expected. This is what's known:

```ini
# tablero.service
[Service]
User=tablero
LoadCredential=clave-boya:/etc/boya/clave
ExecStart=/usr/bin/python3 /opt/tablero.py

# alarma.service
[Service]
User=alarma
EnvironmentFile=/etc/boya/entorno
ExecStart=/usr/bin/python3 /opt/alarma.py
```

- `/etc/boya` has the permissions `drwx------`, owned by root;
- `alarma.py` calls another program, `emitir-radio`, to talk over the radio;
- on Thursday someone emailed `/etc/boya/entorno` to three people, to ask for help;
- with `k7` you can read the wind and nothing else. The buoy accepts several keys at once;
- the buoy's log writes down the key's name and not the address of whoever asks. Since Thursday it shows nothing odd.

1. Who may have `k7` today? Make the list and say where each one comes from.
2. “The log shows nothing odd: nobody used it.” What do you answer?
3. Do you withdraw `k7` right now or overlap? Decide it with two facts from the case and write the steps in order, with what you look at before each one.
4. Which tests close the rotation? There are more than two.
5. What would you change later, calmly, in the `alarma` unit file and in the way keys are handed out?
6. Which fact in the case, if it were different, would turn your answer to step 3 around?

## Saved output

It's from a run of the lab on Debian 13, with systemd 257, inside a container. It was run as root, so the administration commands appear without `sudo`. On your machine you'll see another key, other numbers and other dates.

### Output A: the search by hand

```text
$ sudo -u visita ps -ww -o user,args -p 190
USER     COMMAND
turnos   /usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_7197ac512c68918cb326e9aa3266e7f1

$ sudo -u visita cat /proc/190/environ
cat: /proc/190/environ: Permission denied
(salida: 1)

$ sudo -u visita systemctl cat turnos
# /etc/systemd/system/turnos.service
[Unit]
Description=Turnos de riego de Vivero Quintral
After=humedad.service

[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
PrivateTmp=yes
StateDirectory=turnos
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_7197ac512c68918cb326e9aa3266e7f1

[Install]
WantedBy=multi-user.target

$ sudo -u visita systemctl show turnos -p ExecStart -p Environment
ExecStart={ path=/usr/bin/python3 ; argv[]=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_7197ac512c68918cb326e9aa3266e7f1 ; ignore_errors=no ; start_time=[Wed 2026-12-23 21:05:40 UTC] ; stop_time=[n/a] ; pid=190 ; code=(null) ; status=0/0 }
Environment=

$ sudo -u visita journalctl -u turnos -n 3 -o cat --no-pager
No journal files were opened due to insufficient permissions.
(salida: 1)

$ journalctl -u turnos -n 3 -o cat --no-pager
turnos: pido http://127.0.0.1:8640/humedad con la clave viv_7197ac512c68918cb326e9aa3266e7f1
turnos: pido http://127.0.0.1:8640/humedad con la clave viv_7197ac512c68918cb326e9aa3266e7f1
turnos: pido http://127.0.0.1:8640/humedad con la clave viv_7197ac512c68918cb326e9aa3266e7f1

$ id soporte
uid=994(soporte) gid=994(soporte) groups=994(soporte),999(systemd-journal)
```

The second-to-last command is the log, seen by root. `soporte` sees the same lines: the last one shows that it's in the `systemd-journal` group.

### Output B: the Git history

```text
$ git -C /srv/vivero-quintral/unidades log --oneline
cfead1a Saco la clave de la unidad
bd83ca0 Unidad de turnos

$ git -C /srv/vivero-quintral/unidades show HEAD:turnos.service
[Unit]
Description=Turnos de riego de Vivero Quintral
After=humedad.service

[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
PrivateTmp=yes
StateDirectory=turnos
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave CLAVE-DE-HUMEDAD

[Install]
WantedBy=multi-user.target

$ git -C /srv/vivero-quintral/unidades log -p -S viv_
commit cfead1aea79c8e8dd618f60f5161a5655c8a278a
Author: Rocío <rocio@vivero.example>
Date:   Wed Dec 23 21:05:40 2026 +0000

    Saco la clave de la unidad

diff --git a/turnos.service b/turnos.service
index 75c8eb9..1f2405b 100644
--- a/turnos.service
+++ b/turnos.service
@@ -10,7 +10,7 @@ NoNewPrivileges=yes
 ProtectSystem=strict
 PrivateTmp=yes
 StateDirectory=turnos
-ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_7197ac512c68918cb326e9aa3266e7f1
+ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave CLAVE-DE-HUMEDAD
 
 [Install]
 WantedBy=multi-user.target

commit bd83ca032693905c8942b9f23f1aa182e43672cc
Author: Rocío <rocio@vivero.example>
Date:   Wed Dec 23 21:05:40 2026 +0000

    Unidad de turnos

diff --git a/turnos.service b/turnos.service
new file mode 100644
index 0000000..75c8eb9
--- /dev/null
+++ b/turnos.service
@@ -0,0 +1,16 @@
+[Unit]
+Description=Turnos de riego de Vivero Quintral
+After=humedad.service
+
+[Service]
+User=turnos
+AmbientCapabilities=CAP_NET_BIND_SERVICE
+CapabilityBoundingSet=CAP_NET_BIND_SERVICE
+NoNewPrivileges=yes
+ProtectSystem=strict
+PrivateTmp=yes
+StateDirectory=turnos
+ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_7197ac512c68918cb326e9aa3266e7f1
+
+[Install]
+WantedBy=multi-user.target
```

### Output C: the search, with the key in the arguments

```text
$ python3 buscar.py
            visita      soporte     turnos      root
argumentos  k1          k1          k1          k1
entorno     no          no          no          no
unidad      k1          k1          k1          k1
systemd     k1          k1          k1          k1
registro    no          k1          no          k1
historial   k1          k1          k1          k1
archivo     no          no          no          no
credencial  no          no          no          no
```

### Output D: with the key in the environment

```text
$ sudo -u visita systemctl show turnos -p ExecStart -p Environment
ExecStart={ path=/usr/bin/python3 ; argv[]=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle ; ignore_errors=no ; start_time=[Wed 2026-12-23 21:05:42 UTC] ; stop_time=[n/a] ; pid=394 ; code=(null) ; status=0/0 }
Environment=TURNOS_CLAVE=viv_7197ac512c68918cb326e9aa3266e7f1

$ python3 buscar.py
            visita      soporte     turnos      root
argumentos  no          no          no          no
entorno     no          no          k1          k1
unidad      k1          k1          k1          k1
systemd     k1          k1          k1          k1
registro    no          k1          no          k1
historial   k1          k1          k1          k1
archivo     no          no          no          no
credencial  no          no          no          no
```

### Output E: the unit file with `chmod 600`

```text
$ python3 buscar.py
            visita      soporte     turnos      root
argumentos  no          no          no          no
entorno     no          no          k1          k1
unidad      no          no          no          k1
systemd     k1          k1          k1          k1
registro    no          k1          no          k1
historial   k1          k1          k1          k1
archivo     no          no          no          no
credencial  no          no          no          no
```

### Output F: with LoadCredential

```text
$ ls -l /etc/turnos
total 4
-rw------- 1 root root 37 Dec 23 21:05 clave-humedad

$ curl -si http://127.0.0.1/
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.13.5
Date: Wed, 23 Dec 2026 21:05:48 GMT
Content-Type: text/plain; charset=utf-8
Content-Length: 111

dia;sector;hora
lunes;almacigos;08:00
miercoles;frutales;07:30
viernes;almacigos;08:00
Humedad del suelo: 41 %

$ journalctl -u turnos -n 3 -o cat --no-pager
Started turnos.service - Turnos de riego de Vivero Quintral.
turnos: tomé la clave de la credencial de systemd
turnos: atiendo en 127.0.0.1:80

$ python3 buscar.py
            visita      soporte     turnos      root
argumentos  no          no          no          no
entorno     no          no          no          no
unidad      no          no          no          no
systemd     no          no          no          no
registro    no          k1          no          k1
historial   k1          k1          k1          k1
archivo     no          no          no          k1
credencial  no          no          k1          k1

$ sudo -u visita cat /etc/turnos/clave-humedad
cat: /etc/turnos/clave-humedad: Permission denied
(salida: 1)

$ sudo -u visita cat /run/credentials/turnos.service/clave-humedad
cat: /run/credentials/turnos.service/clave-humedad: Permission denied
(salida: 1)

$ sudo -u visita grep LoadCredential /etc/systemd/system/turnos.service
LoadCredential=clave-humedad:/etc/turnos/clave-humedad

$ ls -la /run/credentials/turnos.service
total 4
dr-xr-x---+ 2 root root 60 Dec 23 21:05 .
drwxr-xr-x  3 root root 60 Dec 23 21:05 ..
-r--r-----+ 1 root root 37 Dec 23 21:05 clave-humedad
```

The `+` on the last two lines tells you there's an extra permission, apart from the ones you can see: it's the one that lets the account `turnos` in.

### Output G: the rotation, in order

```text
$ python3 emisor.py lista
k1  vigente

$ python3 emisor.py emitir /etc/turnos/clave-humedad.nueva
k2 emitida y guardada en /etc/turnos/clave-humedad.nueva. No la muestro.

$ python3 emisor.py probar /etc/turnos/clave-humedad
200: la aceptan

$ python3 emisor.py probar /etc/turnos/clave-humedad.nueva
200: la aceptan

$ mv /etc/turnos/clave-humedad /etc/turnos/clave-humedad.vieja

$ mv /etc/turnos/clave-humedad.nueva /etc/turnos/clave-humedad

$ curl -s http://127.0.0.1/
dia;sector;hora
lunes;almacigos;08:00
miercoles;frutales;07:30
viernes;almacigos;08:00
Humedad del suelo: 41 %

$ journalctl -u humedad -n 1 -o cat --no-pager
humedad: 200, clave k1

$ systemctl restart turnos

$ curl -s http://127.0.0.1/
dia;sector;hora
lunes;almacigos;08:00
miercoles;frutales;07:30
viernes;almacigos;08:00
Humedad del suelo: 41 %

$ journalctl -u humedad -n 1 -o cat --no-pager
humedad: 200, clave k2

$ python3 emisor.py retirar k1
k1 retirada.

$ python3 emisor.py probar /etc/turnos/clave-humedad.vieja
401: la rechazan

$ curl -si http://127.0.0.1/
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.13.5
Date: Wed, 23 Dec 2026 21:05:52 GMT
Content-Type: text/plain; charset=utf-8
Content-Length: 111

dia;sector;hora
lunes;almacigos;08:00
miercoles;frutales;07:30
viernes;almacigos;08:00
Humedad del suelo: 41 %
```

### Output H: withdrawing before restarting

It's from another round: `turnos` was using `k2`, and `k2` was withdrawn without delivering another one.

```text
$ python3 emisor.py retirar k2
k2 retirada.

$ curl -si http://127.0.0.1/
HTTP/1.0 502 Bad Gateway
Server: BaseHTTP/0.6 Python/3.13.5
Date: Wed, 23 Dec 2026 21:05:55 GMT
Content-Type: text/plain; charset=utf-8
Content-Length: 41

No pude pedir la humedad: contestó 401.

$ journalctl -u humedad -n 1 -o cat --no-pager
humedad: 401, clave k2, retirada
```

Then the file with the new key was put in place, without restarting, and it kept answering 502. After restarting it, it went back to 200.

### Output I: the search after rotating

```text
$ python3 buscar.py
            visita      soporte     turnos      root
argumentos  no          no          no          no
entorno     no          no          no          no
unidad      no          no          no          no
systemd     no          no          no          no
registro    no          (k1)        no          (k1)
historial   (k1)        (k1)        (k1)        (k1)
archivo     no          no          no          (k1) k2
credencial  no          no          k2          k2
```
