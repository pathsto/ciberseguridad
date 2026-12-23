---
original: 46d0a73cedee
---
# A reference solution

**What was run and what wasn’t.** Parts 1, 2, 3 and 5 were run in a temporary folder, without `sudo`, with Bash 5.2.37 and GNU coreutils 9.5, and again with Bash 3.2.57 and the macOS tools: they give the same codes, and only the wording of some `cp` and `chmod` messages changes. `nginx`, `systemctl` and `curl` are the imitator’s. In the outputs, the folder appears as `/tmp/otra`. **Nothing was run with apt, nginx or systemd, and no second virtual machine was set up**: what’s said about it is a deduction. If your output says something else, yours counts: write it down and look for the cause.

## 1. What a code says

`$?` holds the last command’s code, and it changes with each one that runs, an `echo` included. The Missing Semester says that a 0 “usually” means everything went well, and that the code is also used to decide whether to run another command, with `&&` and `||`. The ones that run without looking are the last two, with `;`. `false || echo …` also goes on after a failure, but because it looked at it.

| Case | Message | `salida:` | Did any line of the script run? |
| --- | --- | --- | --- |
| a | `falta /tmp/nada/srv/ferreteria/precios…` | 1 | Yes: it looked and stopped |
| b | The usage | 2 | Yes, only the check on the arguments |
| c | `./2-sito.sh: No such file or directory` | 127 | No |
| d | `./copia.sh: Permission denied` | 126 | No |
| e | The one in `a`, and `sigue` | 0 | Yes |
| f | The one in `a`, without `sigue` | 1 | Yes |

**The one that lies is `e`:** that 0 belongs to `echo "sigue"`. 2 exited with 1 and nobody wrote it down. In `f`, `echo` didn’t run and `$?` was still 2’s.

**The 1 instead of the 127.** Bash returned 127 to 3, which is who had called `nginx`. The line says `nginx -t || exit 1`, and the script exited with 1. The number was lost; the message keeps the three things you need: which script, which line and what was missing.

## 2. The other machine

| Case | Who stops and what it says | Code | Cause | Where it’s corrected |
| --- | --- | --- | --- | --- |
| a | 2: `falta …/srv/ferreteria/precios` | 1 | The folder came from class 9 | In the sheet, with its command |
| b | 2: `falta …/etc/nginx/sites-available` | 1 | 1 wasn’t run. It was already missing in `a`, and the message didn’t say so | In the sheet’s order |
| c | 3: `curl: (7) Failed to connect…` and `no entrega lista.txt` | 1 | Nobody wrote the site: 3 loaded the sample one | In the order |
| d | 2 exits with 0. 3: `curl: (22) … 403` and `no entrega lista.txt` | 1 | `ferreteria` is set to 700: www-data can’t pass. Also, the list is missing | Permissions and list, in the sheet and in 0 |
| e | 3, the same as in `d` | 1 | The same permissions. The list is there now | Same |
| f | Nobody: `listo` and `martillo 9800` | 0 | — | — |
| g | Nobody: `listo`. The request shows `lunes 9 h` | 0 | `agenda` answers, the first in alphabetical order | In 0, and by comparing the contents at the end |

3’s output in case `d`:

```text
$ OTRA=/tmp/otra PATH="/tmp/imita:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
[nginx -t]
[systemctl is-enabled --quiet nginx]
[systemctl reload-or-restart nginx]
curl: (22) The requested URL returned error: 403
./3-servicio.sh: 127.0.0.1:8080 no entrega lista.txt
salida: 1
```

- **`d` and `e` give the same thing, and they aren’t the same.** In `d` two things are missing and the 403 shows only the first one along the path: to know that the list isn’t there, you’d have to be able to pass. If you’d corrected only the folders, the 403 would have turned into a 404. You tell them apart by looking at the path, with `ls -l` or `namei -l`, not by running 3 again.
- **`g` exits with 0.** It checked that 8080 delivers something called `lista.txt`. It didn’t check from which site. With nginx, `nginx -t` would have written the `conflicting server name` warning and exited with 0 (a deduction, from its source code); the imitator doesn’t.
- **Class 14’s sheet** warned about the folder, the list and the permissions, about the order and about the free port. It didn’t say which command puts the first three in place, or how to check the last one.

## 3. Correct and start from scratch

```bash
#!/bin/bash
# 0-requisitos.sh: looks at what the other three need and none of them creates.
# Changes nothing. Usage: 0-requisitos.sh RAIZ PUERTO   (the same as in 2-sitio.sh)
# Exits with 0 if it found nothing missing, 1 if something is, 2 if called wrongly.

if [ "$#" -ne 2 ] || [[ "$1" != /* ]]; then
  echo "Uso: $0 RAIZ PUERTO (RAIZ empieza con /)" >&2
  exit 2
fi
raiz="${1%/}"
puerto="$2"
if [ -z "$puerto" ] || [[ "$puerto" == *[!0-9]* ]] ||
  ! [ "$puerto" -ge 1 ] || ! [ "$puerto" -le 65535 ]; then
  echo "$0: el puerto va de 1 a 65535" >&2
  exit 2
fi

datos="$raiz/srv/ferreteria/precios"
activos="$raiz/etc/nginx/sites-enabled"
faltas=0
falta() {
  echo "falta: $1" >&2
  faltas=1
}
# otros PATH PERMISSION: does the class of the other accounts have that permission?
otros() {
  [ -n "$(find "$1" -prune -perm "-$2" 2>/dev/null)" ]
}

# Marta's data, and whether www-data can get to read them
if [ ! -f "$datos/lista.txt" ]; then
  falta "$datos/lista.txt, o no la puedo ver"
else
  for carpeta in "$raiz/srv" "$raiz/srv/ferreteria" "$datos"; do
    otros "$carpeta" 001 || falta "la x para las demás cuentas en $carpeta"
  done
  otros "$datos/lista.txt" 004 || falta "la r para las demás cuentas en $datos/lista.txt"
fi

# Another active site with the same address and the same port
for otro in "$activos"/*; do
  if [ -f "$otro" ] && [ "$otro" != "$activos/ferreteria" ] &&
    grep -Eq "127\.0\.0\.1:$puerto([^0-9]|\$)" "$otro"; then
    falta "un puerto sin usar: $otro ya nombra 127.0.0.1:$puerto"
  fi
done

if [ "$faltas" -ne 0 ]; then
  echo "$0: no cambié nada" >&2
  exit 1
fi
echo "listo: no encontré faltas"
```

`falta: la x para las demás cuentas en…` means “missing: the x for the other accounts on…”; `la r`, the same for the `r`; and `un puerto sin usar: … ya nombra…`, “an unused port: … already names….” The function `falta` writes what’s missing and notes it in `faltas`; `otros` asks whether the other accounts have a permission.

On `/tmp/otra` as it was left in `g`, and then with one thing missing at a time:

```text
$ ./0-requisitos.sh /tmp/otra 8080; echo "salida: $?"
falta: un puerto sin usar: /tmp/otra/etc/nginx/sites-enabled/agenda ya nombra 127.0.0.1:8080
./0-requisitos.sh: no cambié nada
salida: 1
```

| Change | What it names | Code |
| --- | --- | --- |
| Without the `agenda` link | `listo: no encontré faltas` | 0 |
| `precios` set to 700 | `la x para las demás cuentas en …/precios` | 1 |
| The list set to 600 | `la r para las demás cuentas en …/lista.txt` | 1 |
| Without the list | `…/lista.txt, o no la puedo ver` | 1 |
| Empty port, `" 8080"` | `el puerto va de 1 a 65535` | 2 |

And with what was there in case `e`, the three missing things together:

```text
falta: la x para las demás cuentas en /tmp/otra/srv/ferreteria
falta: la x para las demás cuentas en /tmp/otra/srv/ferreteria/precios
falta: la r para las demás cuentas en /tmp/otra/srv/ferreteria/precios/lista.txt
./0-requisitos.sh: no cambié nada
```

2 and 3 needed several runs to show the same. Its limits:

- It looks at the permissions of “the other accounts,” which is the class that applies to `www-data` if it isn’t the owner or in the group. With other owners it may warn too much.
- It may warn because of a commented-out line, and it doesn’t find a port taken by **another program**: `sudo ss -ltnp` shows that. I didn’t put it in the script because on the second run the one that has the port is nginx, and you have to be able to tell them apart. That’s why the sheet asks for it, the first time and before 0.
- Finding nothing missing doesn’t prove there’s nothing else: it goes over the ones we’ve already learned. The next one gets added here.

**What changes in `ORDEN.md`.** The rest stays the same:

```text
Before starting, on a new machine
- Debian 13 with no desktop, with network and an account that can use sudo.
  When installing, don't tick "web server".
- The four scripts and Marta's list, copied to a folder of your own.
  If they arrive without execute permission: chmod u+x *.sh
- Marta provides the list. From that folder:
    sudo mkdir -p /srv/ferreteria/precios
    sudo cp lista.txt /srv/ferreteria/precios/lista.txt
    sudo chmod 751 /srv/ferreteria
    sudo chmod 755 /srv/ferreteria/precios
    sudo chmod 644 /srv/ferreteria/precios/lista.txt

To rehearse, without sudo and without touching the server
1. The practice's imitator, in /tmp/imita under its three names. The new machine:
     mkdir -p /tmp/otra/etc /tmp/otra/srv
     chmod 755 /tmp/otra /tmp/otra/srv
2. A test list, in a separate folder so as not to overwrite Marta's:
     mkdir -p ~/ensayo; cp *.sh ~/ensayo; cd ~/ensayo
     echo "martillo 9800" > lista.txt
   Then the same five commands for the list, without sudo and with /tmp/otra in front
   of the paths that start with /srv.
3. ./0-requisitos.sh /tmp/otra 8080
4. Instead of 1:
     mkdir -p /tmp/otra/etc/nginx/sites-available /tmp/otra/etc/nginx/sites-enabled
     echo "server {
         listen 80;
         root /var/www/html;
     }" > /tmp/otra/etc/nginx/sites-available/default
     ln -s /tmp/otra/etc/nginx/sites-available/default /tmp/otra/etc/nginx/sites-enabled/default
5. ./2-sitio.sh /tmp/otra 8080
6. OTRA=/tmp/otra PATH="/tmp/imita:$PATH" ./3-servicio.sh 8080
7. OTRA=/tmp/otra PATH="/tmp/imita:$PATH" curl -fsS http://127.0.0.1:8080/lista.txt | cmp - lista.txt
   It writes nothing: it's the same list.

Order on the server, from your own folder and not from ~/ensayo,
one at a time and looking at the code
First time only, before anything else: sudo ss -ltnp doesn't show 8080.
On later runs, nginx is the one that has it.
0. sudo ./0-requisitos.sh / 8080
1. sudo ./1-paquetes.sh
2. sudo ./2-sitio.sh / 8080
3. sudo ./3-servicio.sh 8080       with the same port as 0 and 2

What you expect at the end
- All four exit with 0.                                  [0, 2 and 3, seen in the rehearsal]
- curl -s http://127.0.0.1:8080/lista.txt | cmp - lista.txt
  writes nothing: it's Marta's list.                     [still to be checked]
- ss -ltn doesn't show port 80.                          [still to be checked]
```

The commands for the list could also go in a script of their own. That’s defensible: they’re repeated the same way on every machine. What isn’t a good idea is for a script to **make up** the list.

**Starting from scratch**, with that sheet, 0, 2 and 3 exited with 0 and `cmp` wrote nothing: the request delivered `martillo 9800`, the same as the test list. The hash of the site’s file starts with `a3dba4b84748`, as in classes 13 and 14. It proves that, with the same port, 2 wrote the same thing in another folder. It proves nothing about the links, the permissions, the list or nginx: the hash is of a single file.

## 4. Two machines that aren’t the same

**1. The groups.**

- **They belong to each machine:** `hostname`, `hosts`, `machine-id`, `fstab`, which names its partitions, and the accounts’ files, which have other passwords.
- **The first one had extras:** `strace` and the other programs, `sueldos.txt` (the salaries), `stock.txt`, `pedidos` and class 9’s accounts. They aren’t needed to publish the list, and it’s better for the salaries not to be on a server that doesn’t use them.
- **They change the result:** `apache2`, with its service and port 80.
- **The doubtful one: the owner.** With 751, 755 and 644, `www-data` reads just the same whether it belongs to marta or to root: today it doesn’t change what’s published. But if Marta has to edit the list, on the second one she can’t. It depends on what it’s being set up for, and you have to ask.
- **The `nginx.service` link:** the text changes and the result doesn’t; on Debian 13 both paths lead to the same file. According to the code, installing the package creates it towards `/lib` and `systemctl enable`, towards `/usr/lib`. On the first one it was redone by hand in class 13; on the second, the installation’s was left. It fits best in the first group: it comes from each machine’s history.

**2. The report.** The evidence supports that all four got to the end and that 8080 delivers a `lista.txt`. “The same,” no: the comparison shows a second web server, open on every address, that isn’t on the first one. None of the four scripts looks at that.

**3. The line** is `Not attempting to start NGINX, port 80 is already in use.` The package writes it and finishes well: it got installed, which is what it was asked for. 1 repeats that 0. Then 3 starts nginx, which no longer uses 80, and everything looks normal.

**4. Its not appearing** means that the file is on both with the same contents, the same permissions and the same owner, or that it’s on neither. 2’s `cambiado` rules out the second.

**5. No.** `etc-contenido.txt` looks at `/etc`, and `permisos.txt` doesn’t say what’s inside. The two lists may have different prices and the comparison would give the same. What’s missing is `cksum /srv/ferreteria/precios/lista.txt` on each one, or comparing each one with Marta’s original.

**6. What to change, in order.** First the sheet: “don’t tick web server” when installing, and look at `ss -ltn` at the end. Then, start from scratch from an installation without apache2. The scripts can stay the same. Removing apache2 by hand fixes this machine; it’s useful if that’s the one that will be used, and it doesn’t replace the test. It’s also defensible for 0 to check that 80 is free, only before the first time.

## 5. Iván’s opening hours

**What failed.** The `cp`. The script builds the source’s name from the machine’s: on `recepcion` it looks for `recepcion.txt`, and on `recepcion-2`, for `recepcion-2.txt`, which nobody created. It exited with 0 because no step stops it and the last command is an `echo`, which always works.

**What you see.** **Old** opening hours, or at least not the ones he meant to publish. `cp` copied nothing and yet `chmod` didn’t complain and nginx gives 200: there was already a `horarios.txt` in that place. Whose it is and from when can’t be known from this record. It’s worse than a 404, because nobody finds out.

**The three sentences.**

1. “It complained because it was already there”: false. The message names the **source**, not the destination, and says it doesn’t exist. `cp` replaces a destination that’s already there, without warning.
2. “It exited with 0 and gives 200, so it’s published”: it doesn’t follow. The 0 is the `echo`’s. The 200 says there’s a file with that name.
3. “I’ll name the new machine `recepcion`”: it would make the script work, and that’s why it’s misleading. It leaves two machines with the same name and the problem intact for the next one. It’s correcting the machine instead of the step.

**The fix.** The source becomes a parameter, each step stops, and at the end they’re compared:

```bash
#!/bin/bash
# publicar.sh: puts an opening-hours file in the folder nginx publishes.
# Usage: publicar.sh RAIZ ORIGEN
if [ "$#" -ne 2 ] || [[ "$1" != /* ]]; then
  echo "Uso: $0 RAIZ ORIGEN (RAIZ empieza con /)" >&2
  exit 2
fi
raiz="${1%/}"
origen="$2"
destino="$raiz/srv/turnos/publico/horarios.txt"
if [ ! -f "$origen" ]; then
  echo "$0: falta $origen, o no lo puedo ver. No cambié nada." >&2
  exit 1
fi
mkdir -p "$raiz/srv/turnos/publico" || exit 1
cp "$origen" "$destino" || exit 1
chmod 644 "$destino" || exit 1
cmp "$origen" "$destino" || exit 1
echo "listo: $destino es igual a $origen"
```

It’s used like this: `sudo ./publicar.sh / /home/ivan/horarios/recepcion.txt`. `cmp` exits with 0 if the two files are the same. That shows that the published file is the chosen one; to know whether it’s March’s you have to open it. You also need to request it on 8082 and compare it. Leaving the name fixed, `recepcion.txt`, is valid too, if the file is always the same one: what it can’t do is depend on the machine. The fix is the minimum: it doesn’t look at whether the destination is a link, as 2 does.

In our own test, with a source that doesn’t exist it exits with 1 and doesn’t touch what was there; with one that does, it exits with 0 and the two end up the same.

**The shortest test on the first machine.** Putting a `hostname` that writes `otra-maquina` first in `PATH`, as with the imitator, and running it on `/tmp/otra`, empty. `cp` looks for `otra-maquina.txt`, doesn’t find it, and the script says `listo` and exits with 0. It shows both things, what it depends on and that it doesn’t stop, without moving any file that’s in use. Reading it helps too: `hostname` and `/home/ivan` are two pieces of one machine’s data written inside it.

**Why not call it without arguments or with `/`.** In both cases the root ends up empty and the destination is the real `/srv`.

> **Source:** `-prune` and `-perm`, from [find(1)](https://manpages.debian.org/trixie/findutils/find.1.en.html); the 126 and the 127, from [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html); what the package does if 80 is taken, from [nginx.postinst](https://sources.debian.org/src/nginx/1.26.3-3+deb13u12/debian/nginx.postinst/); where the `nginx.service` link leads, from [deb-systemd-helper](https://sources.debian.org/src/init-system-helpers/1.69~deb13u1/script/deb-systemd-helper/), in Debian 13, and from [install.c](https://github.com/systemd/systemd/blob/v257/src/shared/install.c), in systemd 257; the two-sites warning, from [ngx_http.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/http/ngx_http.c); the paragraph about the codes, from “Shell Scripting” in [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), CC BY-NC-SA 4.0. All of that is only linked. The scripts, the outputs and the reasoning are our own.
