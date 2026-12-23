---
original: ed2fa1354276
---
# The same setup, on another machine

**Help allowed: documentation** in parts 1 to 4: the class texts, `man bash`, `man find` and your notes from classes 13 and 14. It’s for looking up how something is written, not for getting the finished diagnosis. In part 5, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Where to work.** Write down which one you chose:

- **In a folder:** any terminal with Bash, on Linux, on macOS or on Windows with [WSL](https://learn.microsoft.com/en-us/windows/wsl/install). The second machine is a folder, `/tmp/otra`. All five parts can be done in full, without a virtual machine and without `sudo`. Installing WSL needs administrator permissions; if you don’t have them, use the on-paper route.
- **In a folder and on a second virtual machine:** the same, and at the end the “On the second virtual machine” section. It adds about 90 minutes, almost all of it installing Debian, not counting the time to type the scripts if you have no way to move them; it’s an estimate, not a measurement. You can leave it for another day.
- **On paper:** you write the predictions, the scripts and the sheet by hand, and where it says “run” you compare with the outputs in the solution. Parts 4 and 5 bring their own records and are done entirely on paper. Write “predicted,” not “run.”

**What you start with.** `1-paquetes.sh`, `2-sitio.sh`, `3-servicio.sh` and `ORDEN.md`, from class 14, in `~/montaje`. If you’re missing them or yours give other messages, use the ones in that class’s solution: the outputs in this one are theirs. Don’t change them.

**The rehearsal rule.** Everything outside the “On the second virtual machine” section is run **without `sudo` and with `/tmp/otra`, never with `/`**. `1-paquetes.sh` isn’t rehearsed, and `3-servicio.sh` is always run with the imitator from part 2 in front.

**If something fails and it wasn’t what your prediction said, don’t go on.** Write down the command, the code and the message. To start over: `rm -r /tmp/otra`, with the path written in full, and the steps again.

**The messages.** The scripts write in Spanish; yours can write in English. These are the ones you’ll see: `Uso` (usage), `falta` (missing), `o no la puedo ver` (or I can’t see it), `No cambié nada` (I changed nothing), `cambiado` (changed), `quitado` (removed), `igual` (same), `no entrega` (doesn’t deliver), `listo` (done), `no encontré faltas` (I found nothing missing), `sigue` (it goes on), `salida` (exit code) and `el puerto va de 1 a 65535` (the port goes from 1 to 65535). `RAIZ` is the root and `PUERTO`, the port.

**If you do it in two sessions,** stop after part 2, or after part 3 if you’d rather finish all the terminal work in one go.

## 1. What a code says (25 min)

1. **Before opening anything**, write from memory what `$?` holds, what a 0 means and when it changes.
2. In [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), from The Missing Semester, find in “Shell Scripting” the paragraph that starts with “Commands will often return output” and the six examples with `true` and `false` that follow. What does it say the code is for, besides looking at it? In which of the six examples does the second command run without looking at how the first one ended?
3. **The table, before trying.** For each command, which message you expect, what number `salida:` will show and whether any line of the script ran. `/tmp/nada` doesn’t exist: don’t create it.

   | Case | Command, from `~/montaje` |
   | --- | --- |
   | a | `./2-sitio.sh /tmp/nada 8080; echo "salida: $?"` |
   | b | `./2-sitio.sh /tmp/nada; echo "salida: $?"` |
   | c | `./2-sito.sh /tmp/nada 8080; echo "salida: $?"`, with the name misspelled |
   | d | First, `cp 2-sitio.sh copia.sh` and `chmod a-x copia.sh`. Then, `./copia.sh /tmp/nada 8080; echo "salida: $?"` |
   | e | `./2-sitio.sh /tmp/nada 8080; echo "sigue"; echo "salida: $?"` |
   | f | `./2-sitio.sh /tmp/nada 8080 && echo "sigue"; echo "salida: $?"` |

4. Check each row and delete `copia.sh`. In which one does the number lie if you read it as “2’s result”?
5. This output is from our own test, on a machine without nginx: `./3-servicio.sh: line 17: nginx: command not found`, and the script exited with 1. Why 1 and not 127? Which part of the output says at which step it failed?

**To pick up later:** save the table.

## 2. The other machine, in a folder (50 min)

**A freshly installed machine** has `/etc` and `/srv`, and nothing of Marta’s:

```sh
mkdir -p /tmp/otra/etc /tmp/otra/srv
chmod 755 /tmp/otra /tmp/otra/srv
```

**The imitator.** Class 14’s doubles always answered yes. Here you need something that looks at the folder. Create `/tmp/imita` and save this file as `/tmp/imita/nginx`. Copy it as it is. You don’t need to type it by hand or understand how it’s made inside: the four things explained below are enough.

```bash
#!/bin/bash
# Imitates a few answers from nginx, systemctl and curl on the folder $OTRA.
# Save it three times, under those three names. It isn't nginx: it doesn't check the syntax.
nombre="$(basename "$0")"
if [ ! -d "$OTRA/etc/nginx/sites-enabled" ]; then
  echo "$nombre: OTRA=$OTRA has no etc/nginx/sites-enabled" >&2
  exit 1
fi
if [ "$nombre" != curl ]; then
  echo "[$nombre $*]"
  # Reload: copy what's written, in alphabetical order, to what's loaded
  if [ "$1" = reload-or-restart ]; then
    cat "$OTRA"/etc/nginx/sites-enabled/* > "$OTRA/cargado" || exit 1
  fi
  exit 0
fi

# curl: the last argument is the address, http://127.0.0.1:PORT/FILE
direccion="${!#}"
resto="${direccion#http://127.0.0.1:}"
puerto="${resto%%/*}"
# The folder published by the first loaded site with that port
carpeta="$(awk -v busco="127.0.0.1:$puerto;" '
  $1 == "listen" { es = ($2 == busco) }
  $1 == "root" && es { sub(";", "", $2); print $2; exit }' "$OTRA/cargado" 2>/dev/null)"
if [ -z "$carpeta" ]; then
  echo "curl: (7) Failed to connect to 127.0.0.1 port $puerto" >&2
  exit 7
fi
error() {
  echo "curl: (22) The requested URL returned error: $1" >&2
  exit 22
}
# The path, folder by folder, with the other accounts' permissions
ruta="$OTRA"
IFS=/ read -r -a partes <<< "${carpeta#/}/${resto#*/}"
for parte in "${partes[@]}"; do
  [ -d "$ruta" ] && [ "$ruta" != "$OTRA" ] &&
    [ -z "$(find "$ruta" -prune -perm -001)" ] && error 403
  ruta="$ruta/$parte"
  [ -e "$ruta" ] || error 404
done
[ -n "$(find "$ruta" -prune -perm -004)" ] || error 403
case " $* " in *" -o /dev/null "*) ;; *) cat "$ruta" ;; esac
```

Give it execute permission and copy it under the other two names:

```sh
chmod u+x /tmp/imita/nginx
cp /tmp/imita/nginx /tmp/imita/systemctl
cp /tmp/imita/nginx /tmp/imita/curl
```

It imitates four things from class 13 and reading 3: what’s written gets loaded on reload; with two sites on the same port, the first in alphabetical order answers; if the file is missing, a 404, and if the other accounts can’t get to it, a 403. **It isn’t nginx:** it doesn’t check the syntax, it doesn’t warn about anything and it doesn’t open any port. It also answers right away; the real `curl`, the way 3 calls it, keeps trying for a few seconds if nobody answers on the port. You use it like this, on the same line:

```sh
OTRA=/tmp/otra PATH="/tmp/imita:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
OTRA=/tmp/otra PATH="/tmp/imita:$PATH" curl -fsS http://127.0.0.1:8080/lista.txt; echo "salida: $?"
```

**The table, before trying.** One row per case and four columns: which script stops and with what message, with what code, **what the cause is** and where you’d correct it. The cases go in order, one right after the other, always with port 8080:

| Case | Preparation | What you run |
| --- | --- | --- |
| a | The machine just created | 2 |
| b | `(umask 077; mkdir -p /tmp/otra/srv/ferreteria/precios)` | 2 |
| c | What the nginx package would leave installed: the commands are below | 3, **before** 2 |
| d | Nothing else | 2 and then 3 |
| e | `(umask 077; echo "martillo 9800" > /tmp/otra/srv/ferreteria/precios/lista.txt)` | 3 |
| f | `chmod 751` on `ferreteria`, `chmod 755` on `precios` and `chmod 644` on `lista.txt` | 3, and then the request with `curl` |
| g | Another site that was already there: the commands are below | 2, 3 and the request with `curl` |

`umask` decides which permissions a newly created thing does **not** get, as in class 9. With 077, the group and the other accounts get none: there are machines set up that way. The parentheses make it apply only to that command.

For case `c`:

```sh
mkdir -p /tmp/otra/etc/nginx/sites-available /tmp/otra/etc/nginx/sites-enabled
echo "server {
    listen 80;
    root /var/www/html;
}" > /tmp/otra/etc/nginx/sites-available/default
ln -s /tmp/otra/etc/nginx/sites-available/default /tmp/otra/etc/nginx/sites-enabled/default
```

For case `g`:

```sh
mkdir -p /tmp/otra/srv/agenda
echo "lunes 9 h" > /tmp/otra/srv/agenda/lista.txt
chmod 755 /tmp/otra/srv/agenda
chmod 644 /tmp/otra/srv/agenda/lista.txt
echo "server {
    listen 127.0.0.1:8080;
    root /srv/agenda;
}" > /tmp/otra/etc/nginx/sites-available/agenda
ln -s /tmp/otra/etc/nginx/sites-available/agenda /tmp/otra/etc/nginx/sites-enabled/agenda
```

1. Fill in the whole table and then check each row.
2. In cases `d` and `e` the code and the message are the same. Is the cause the same too? What would you look at to tell them apart?
3. In case `g`, what code did 3 give? Write what it checked and what it didn’t.
4. Compare your `ORDEN.md` with the table. Mark which cases it warned about and which it didn’t, and where it warned **without saying how**.

**To pick up later:** save the table with predictions and results, and a copy of the imitator in `~/montaje`. After a reboot, `/tmp` may be empty. If that happened, create the machine again and repeat in order the preparations from `b` to `g` and, after `c`’s, 2.

## 3. Correct and start from scratch (50 min)

1. **Write `~/montaje/0-requisitos.sh`.** It looks at what the other three need and none of them creates. It has to do this:
   - it receives `RAIZ` and `PUERTO`, and checks them the same way as 2: if they’re wrong, it exits with 2;
   - **it changes nothing**;
   - it checks that `lista.txt` exists in `srv/ferreteria/precios`, under the root; that the other accounts can pass through `srv`, `ferreteria` and `precios`, and that they can read the list;
   - it checks that no other file in `sites-enabled` names `127.0.0.1:PUERTO`;
   - if something is missing, it says so on standard error, keeps looking at the rest and at the end exits with 1. If it found nothing missing, it says so and exits with 0.

   It doesn’t have to find a port taken by **another program**: it looks at files, not at open ports. Write in the sheet how you’d check it the first time.

   Hints. `find "$ruta" -prune -perm -001` writes the path if the other accounts have the `x`, and nothing if they don’t; with `-004`, the same for the `r`. `-prune` keeps it from going into the folder. `for otro in "$activos"/*` goes through a folder’s files. Check it with `bash -n` and give it `chmod u+x`.
2. **Test it on `/tmp/otra` as it was left** in case `g`: what does it have to say? Then change one thing at a time, putting each one back before going on: take `agenda` out of `sites-enabled`; set `precios` to 700; set the list to 600; move the list somewhere else. Write down beforehand which missing thing it will name. Try an empty port and one with a space in front too.
3. **Correct `ORDEN.md`.** Someone who never saw the first machine has to be able to follow it: how the scripts arrive and with which permission; which commands put the folder, the list and their permissions in place; when 0 is run; and what to look at in the end to know that the list is Marta’s. Mark whatever belongs to the virtual machine and you haven’t tested.
4. **Start from scratch.** `rm -r /tmp/otra`, and the freshly installed machine again. Follow only the rehearsal part of your sheet. Instead of 1, case `c`’s commands. It counts if the others exit with 0, the request delivers the test list, `martillo 9800`, and **you did nothing that wasn’t written**. If you had to, add it and start again.
5. **Compare the two machines.** Get the hash of the site’s file in `/tmp/otra` with `sha256sum`, or `shasum -a 256` on macOS, and compare it with the one from class 14’s rehearsal or with the one shown in class 13, `a3dba4b84748`. What does it prove if they match? What doesn’t it?

**To pick up later:** save the four scripts and the sheet, with a copy outside `/tmp`.

## 4. Two machines that aren’t the same (30 min)

On paper, for every route. Fictional case. The nephew finished setting up the second machine, `ferreteria-2`. **Sample record**, put together for the case from the documentation and the contents of Debian 13’s packages. None of these lines is a machine’s output.

```text
$ sudo ./0-requisitos.sh / 8080; echo "salida: $?"
listo: no encontré faltas
salida: 0
$ sudo ./1-paquetes.sh; echo "salida: $?"
(shortened)
Not attempting to start NGINX, port 80 is already in use.
(shortened)
listo: nginx y curl instalados
salida: 0
$ sudo ./2-sitio.sh / 8080; echo "salida: $?"
(cambiado, cambiado, quitado)
salida: 0
$ sudo ./3-servicio.sh 8080; echo "salida: $?"
(shortened)
listo: 127.0.0.1:8080 entrega lista.txt
salida: 0
```

Then he compared the two machines’ five pictures: `<` is the first one and `>`, the second. It’s shortened: the parentheses say which lines are summed up, and one with no effect may be missing.

```text
$ diff -r primera segunda
paquetes.txt
< ii  strace (version)
  (and other programs installed in earlier classes)
> ii  apache2 (version)
  (and other packages apache2 brings along)
arranque.txt
> apache2.service
puertos.txt
> *:80
etc-contenido.txt
  with a different hash on each: /etc/hostname, /etc/hosts, /etc/machine-id,
  /etc/fstab, /etc/passwd, /etc/group, /etc/shadow
  (and others about the accounts)
> (hash)  /etc/apache2/apache2.conf
  (and others in /etc/apache2)
permisos.txt
< lrwxrwxrwx root root (…)/multi-user.target.wants/nginx.service /usr/lib/systemd/system/nginx.service
> lrwxrwxrwx root root (…)/multi-user.target.wants/nginx.service /lib/systemd/system/nginx.service
< drwxr-x--x marta ferreteria /srv/ferreteria
> drwxr-x--x root root /srv/ferreteria
< drwxr-xr-x marta ferreteria /srv/ferreteria/precios
> drwxr-xr-x root root /srv/ferreteria/precios
< -rw------- marta ferreteria /srv/ferreteria/sueldos.txt
  (and stock.txt and pedidos, from class 9, also only on the first one)
< -rw-r--r-- marta ferreteria /srv/ferreteria/precios/lista.txt
> -rw-r--r-- root root /srv/ferreteria/precios/lista.txt
  (and others in /etc/apache2)
```

apache2 is another web server. When installing the second machine, the nephew left the “web server” option ticked. `*:80` means port 80 on every address. In the lines that start with `l`, a link, the last thing is where it leads.

1. Put each difference into one of reading 3’s three groups and justify the one you hesitated over most.
2. The nephew’s report says: “All four scripts exited with 0, so the second one ended up the same as the first.” Write what this evidence supports and what it doesn’t.
3. Which line in the outputs was already warning about port 80, and why did 1 exit with 0 all the same?
4. `/etc/nginx/sites-available/ferreteria` doesn’t appear in the comparison. What does that tell you?
5. Can you know whether both publish the same prices? If not, which command would you add?
6. Decide what you’d change in the sheet, in the scripts and on the second machine, and in what order.

**To pick up later:** save the six answers.

## 5. Iván’s opening hours (25 min)

**No help.** Fictional case. Iván has a script that publishes the opening hours of Nora’s medical office. On the machine `recepcion` (“reception”) it worked all year:

```bash
#!/bin/bash
# publicar.sh: puts today's opening hours in the folder nginx publishes.
# Usage: publicar.sh RAIZ
raiz="${1%/}"
origen="/home/ivan/horarios/$(hostname).txt"
destino="$raiz/srv/turnos/publico/horarios.txt"
mkdir -p "$raiz/srv/turnos/publico"
cp "$origen" "$destino"
chmod 644 "$destino"
echo "listo: horarios publicados"
```

`hostname` writes the machine’s name. Iván set up another machine, `recepcion-2`, with the same site on 8082, and copied his whole folder `/home/ivan/horarios`. This is his record for Monday, March 2:

```text
$ sudo ./publicar.sh /; echo "salida: $?"
cp: cannot stat '/home/ivan/horarios/recepcion-2.txt': No such file or directory
listo: horarios publicados
salida: 0
$ curl -i http://127.0.0.1:8082/horarios.txt
HTTP/1.1 200 OK
(shortened)
```

(`listo: horarios publicados` means “done: opening hours published.”) And his three sentences: “`cp` complained because the file was already there. It exited with 0 and the page gives 200, so March’s opening hours are published. Still, so it doesn’t bother me, I’m going to name the new machine `recepcion`.”

Hand in, on paper first:

- which step failed, what the cause is and why the script exited with 0;
- what someone who opens the page sees, and what the 200 tells you about what was in that folder **before** Monday;
- a verdict on each of the three sentences;
- the corrected script, and which check would show that it published March’s;
- the shortest test that would have found the problem on the first machine, without setting up another.

If you have a terminal, run your tests with `/tmp/otra`, without `sudo`. Never call it without arguments or with `/`: by reading it, explain why.

**To pick up later:** save your verdict before opening the solution.

## On the second virtual machine (separate, about 90 minutes)

**This section wasn’t run on Debian 13 with apt, nginx and systemd.** If your output is different, yours counts: write it down. Here, and only here, you use `sudo` and `/`.

**How much it needs.** Debian’s installation guide recommends, with no desktop, 1 GB of memory (512 MB at the minimum) and 4 GB of disk. The memory is only taken while the machine is running. The disk, if you leave it “dynamically allocated,” starts small and grows with use up to that limit. Snapshots and the installation image take up space separately. First look at how much you have free, as in class 3.

**If it isn’t enough:**

- **Not enough memory:** turn off the first machine. The two don’t need to run at the same time; its pictures are already saved.
- **Not enough disk:** don’t delete the first machine or its snapshots to make room. Stay with the folder and part 4’s records: the practice is complete without this.

1. **Install Debian** as in class 3, with no desktop, under another name, for example `ferreteria-2`. Leave “web server” unticked. If you leave the root password empty, the guide says your account is allowed to use `sudo`; if not, work with `su -`, as in class 13, and with full paths. Don’t clone it from the first one. Leave the network as it comes (NAT) and don’t set up port forwarding.
2. **Bring the four scripts, the sheet and the list** to the new machine. Earlier classes don’t teach a method. If you already have one for moving files, use it. If not, type them with `nano`: the reference ones add up to about 160 lines, so allow extra time. Compare each one’s `cksum` number with your copy’s: if it differs, there’s a typing mistake. Write down how they got there: that’s a step too.
3. **Turn it off and take a snapshot**, “freshly installed.” Turn it on and take the picture `0-nueva` with class 13’s five commands.
4. **Follow your sheet, without straying from it.** One script at a time, each with `; echo "salida: $?"`. Write down beforehand what you expect.
5. **When something fails**, which is likely: write down the code, the message and the cause; correct the script or the sheet **outside** this machine; go back to the snapshot and start from scratch. Going back loses what was done afterwards: that’s why the corrections go outside.
6. **When a whole run comes out with nothing fixed by hand**, request the list with `curl -s http://127.0.0.1:8080/lista.txt | cmp - PATH-TO-YOUR-COPY`; `cmp` writes nothing if they’re the same. Reboot with `sudo reboot`, check `systemctl is-active nginx` and repeat the request.
7. **Take the picture `1-final`** and compare it with the first machine’s latest one. Classify the differences as in part 4.

**If something fails here:**

- **`sudo` says `command not found` and the file is there:** it’s missing the `x`; `chmod u+x`.
- **1:** without a network, check in the virtual machine’s settings that the cable is connected. Don’t go on to 2 until it exits with 0.
- **2:** read which path it names. If it says `No cambié nada`, a requirement is missing.
- **3:** if `nginx -t` fails, correct what it points to. If `curl` fails, look at nginx’s error log, where it notes what it couldn’t do, with `sudo tail /var/log/nginx/error.log`, and `sudo ss -ltnp`.
- **To go back:** the snapshot. There’s nothing on this machine to look after, if the corrections are already outside.

Between 1 and 3, nginx listens on port 80 on every address: don’t stop there. When you finish, `ss -ltn` must not show 80.

> **Source:** [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), from The Missing Semester (MIT), is licensed CC BY-NC-SA 4.0: it’s only linked. How much memory and disk Debian needs, from [§3.4](https://www.debian.org/releases/trixie/amd64/ch03s04.en.html), and what “web server” installs and what happens with `sudo`, from [§6.3](https://www.debian.org/releases/trixie/amd64/ch06s03.en.html) of its installation guide; memory and the dynamic disk, from [Creating a New Virtual Machine](https://www.virtualbox.org/manual/topics/create-vm.html) and [Virtual Storage](https://www.virtualbox.org/manual/topics/storage.html), in the VirtualBox manual; the port 80 warning, from [nginx.postinst](https://sources.debian.org/src/nginx/1.26.3-3+deb13u12/debian/nginx.postinst/), in the Debian package. All of that is only linked. The cases, the scripts, the imitator and the records are our own. The `cp` message is from our own test in a folder, with another machine name.
