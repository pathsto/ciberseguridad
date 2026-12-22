---
original: 2f1bc50d7c06
---
# A reference solution

**What was run and what wasn’t.** `2-sitio.sh`, the doubles and `turnos.sh` were run in `/tmp/ensayo`, with Bash 5.2.37 and GNU coreutils 9.5, and again with macOS’s Bash 3.2.57 and tools: they give the same codes and some messages change. `3-servicio.sh` was run with doubles, and also with the real `curl` against a closed port. **Nothing was run with apt, nginx or systemd, or on a virtual machine**: what’s said about the server is a deduction. If your output says something else, yours counts: write it down and look for the cause.

## 1. What changes and what doesn’t

With `/tmp/ensayo 8080`, `$1` is `/tmp/ensayo`, `$2` is `8080` and `$#` is 2. With `"" 8080`, `$1` is empty and `$#` is **also 2**: an empty argument counts. Counting arguments isn’t enough to know whether they’re any good.

`mcd` receives the folder in `$1`, just like a script. The quotes keep a name with spaces from being split in two. It uses `mkdir -p`, so the second time it gives no error and goes into the folder that was already there.

| Data | What it is | Why |
| --- | --- | --- |
| The port | Parameter | It has already changed once and it may be taken |
| `127.0.0.1` | Decision, written as a fixed value | Changing it would open the server to other machines: it’s better for it not to be one more argument |
| The `precios` folder and the name `ferreteria` | Fixed value | It’s this script’s site |
| `lista.txt` | Requirement | It’s Marta’s data: the script doesn’t make it up |
| 644 permissions | Fixed value | They don’t depend on who runs it |
| nginx installed | Requirement of 2, result of 1 | That’s why there’s an order |
| Deactivating `default` | Decision, carried out by the script | It’s explained in the sheet |

You can also defend making the published folder a parameter, if the script were going to serve several sites. Today there’s one.

## 2. The site’s script

```bash
#!/bin/bash
# 2-sitio.sh: deja escrito y activado el sitio de la ferretería.
# No carga nada en nginx: de eso se ocupa 3-servicio.sh.
# Uso: 2-sitio.sh RAIZ PUERTO
#   RAIZ    / en el servidor, o la ruta completa de una carpeta de ensayo
#   PUERTO  el de 127.0.0.1 donde va a contestar
# Sale con 0 si quedó como se pidió, 1 si algo falta o falla, 2 si se lo llamó mal.

if [ "$#" -ne 2 ] || [[ "$1" != /* ]]; then
  echo "Uso: $0 RAIZ PUERTO (RAIZ empieza con /)" >&2
  exit 2
fi
raiz="${1%/}"
puerto="$2"
if ! [ "$puerto" -ge 1 ] || ! [ "$puerto" -le 65535 ]; then
  echo "$0: el puerto va de 1 a 65535" >&2
  exit 2
fi

sitio="$raiz/etc/nginx/sites-available/ferreteria"
enlace="$raiz/etc/nginx/sites-enabled/ferreteria"
ejemplo="$raiz/etc/nginx/sites-enabled/default"

# Primero mira todo. Si algo no está como espera, sale sin haber cambiado nada.
for carpeta in "$raiz/srv/ferreteria/precios" \
  "$raiz/etc/nginx/sites-available" "$raiz/etc/nginx/sites-enabled"; do
  if [ ! -d "$carpeta" ]; then
    echo "$0: falta $carpeta, o no la puedo ver. No cambié nada." >&2
    exit 1
  fi
done
if [ -e "$enlace" ] || [ -L "$enlace" ]; then
  if [ "$(readlink "$enlace")" != "$sitio" ]; then
    echo "$0: $enlace ya existe y no lleva a $sitio. No cambié nada." >&2
    exit 1
  fi
fi

# El archivo del sitio
contenido="server {
    listen 127.0.0.1:$puerto;
    root /srv/ferreteria/precios;
}"
if [ -f "$sitio" ] && [ "$(cat "$sitio")" = "$contenido" ]; then
  echo "igual:    $sitio"
else
  if [ -f "$sitio" ]; then
    echo "antes decía:"
    cat "$sitio"
  fi
  echo "$contenido" > "$sitio" || exit 1
  echo "cambiado: $sitio"
fi
chmod 644 "$sitio" || exit 1

# El enlace que lo activa
if [ -L "$enlace" ]; then
  echo "igual:    $enlace"
else
  ln -s "$sitio" "$enlace" || exit 1
  echo "cambiado: $enlace"
fi

# El sitio de ejemplo, desactivado
if [ -L "$ejemplo" ]; then
  rm "$ejemplo" || exit 1
  echo "quitado:  $ejemplo"
else
  echo "igual:    no hay un enlace $ejemplo"
fi
```

The slash at the end of a line makes it continue on the one below. The comments say what each part does: first it looks at everything and, if something isn’t as expected, it exits without having changed anything; then come the site’s file, the link that activates it and the sample site, deactivated. There are other valid ways: always writing with `>` without comparing is idempotent too, although it can’t say whether it changed anything.

| Case | What it says | Code | What changes |
| --- | --- | --- | --- |
| a | `cambiado`, `cambiado`, `quitado` | 0 | The file, the link and `default` |
| b | `igual` three times | 0 | Nothing: `diff` of the pictures exits with 0 |
| c | `antes decía` with 8080, `cambiado`, `igual`, `igual` | 0 | Only the file: it has 9090 and nothing of 8080 |
| d, e, f | The usage | 2 | Nothing |
| g | A warning from `[` and “el puerto va de 1 a 65535” | 2 | Nothing |
| h | `falta /tmp/nada/srv/ferreteria/precios…` | 1 | Nothing |
| i | `igual` three times | 0 | The permissions: from 666 to 644 |
| j | `ya existe y no lleva a…` | 1 | Nothing: the file is still on 9090 |

The outputs of `a`, `b` and `c`:

```text
$ ./2-sitio.sh /tmp/ensayo 8080
cambiado: /tmp/ensayo/etc/nginx/sites-available/ferreteria
cambiado: /tmp/ensayo/etc/nginx/sites-enabled/ferreteria
quitado:  /tmp/ensayo/etc/nginx/sites-enabled/default
$ ./2-sitio.sh /tmp/ensayo 8080
igual:    /tmp/ensayo/etc/nginx/sites-available/ferreteria
igual:    /tmp/ensayo/etc/nginx/sites-enabled/ferreteria
igual:    no hay un enlace /tmp/ensayo/etc/nginx/sites-enabled/default
$ ./2-sitio.sh /tmp/ensayo 9090
antes decía:
server {
    listen 127.0.0.1:8080;
    root /srv/ferreteria/precios;
}
cambiado: /tmp/ensayo/etc/nginx/sites-available/ferreteria
igual:    /tmp/ensayo/etc/nginx/sites-enabled/ferreteria
igual:    no hay un enlace /tmp/ensayo/etc/nginx/sites-enabled/default
```

- **Case `e`** is the dangerous one. Without the check for `/`, the root becomes empty and the script points to the real `/etc`. In the rehearsal, without `sudo`, the requirements or the permissions would stop it; on the server, with `sudo`, nothing would.
- **Case `j`** shows what checking first is for. If the link were checked after writing the file, the script would exit with 1 and the port would already be a different one.
- **Case `i`** leaves the state right and the report incomplete: `igual` is about the contents, and nobody finds out that the permissions were open. An improvement: before the `chmod`, `[ -n "$(find "$sitio" -perm 644)" ] || echo "permisos: los dejo en 644"`. `-n` asks whether the text isn’t empty. Leaving it as it is can also be defended, if the sheet makes it clear.

## 3. The service’s script

```bash
#!/bin/bash
# 3-servicio.sh: carga lo que está escrito, deja nginx habilitado y lo comprueba.
# Uso: 3-servicio.sh PUERTO     (el mismo PUERTO que en 2-sitio.sh)
# Sale con 0 si el servidor entrega la lista, 1 si algo falla, 2 si se lo llamó mal.

if [ "$#" -ne 1 ]; then
  echo "Uso: $0 PUERTO" >&2
  exit 2
fi
puerto="$1"

nginx -t || exit 1
systemctl is-enabled --quiet nginx || systemctl enable nginx || exit 1
systemctl reload-or-restart nginx || exit 1

if ! curl -fsS --retry 5 --retry-delay 1 --retry-connrefused -o /dev/null \
  "http://127.0.0.1:$puerto/lista.txt"; then
  echo "$0: 127.0.0.1:$puerto no entrega lista.txt" >&2
  exit 1
fi
echo "listo: 127.0.0.1:$puerto entrega lista.txt"
```

With the doubles:

```text
$ FALLA= PATH="/tmp/dobles:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
[nginx -t]
[systemctl is-enabled --quiet nginx]
[systemctl reload-or-restart nginx]
[curl -fsS --retry 5 --retry-delay 1 --retry-connrefused -o /dev/null http://127.0.0.1:8080/lista.txt]
listo: 127.0.0.1:8080 entrega lista.txt
salida: 0
$ FALLA=nginx PATH="/tmp/dobles:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
[nginx -t]
salida: 1
$ FALLA=systemctl PATH="/tmp/dobles:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
[nginx -t]
[systemctl is-enabled --quiet nginx]
[systemctl enable nginx]
salida: 1
```

With `FALLA=curl` the same four lines appear as with no failures, then `./3-servicio.sh: 127.0.0.1:8080 no entrega lista.txt`, and it exits with 1.

- **With `FALLA=nginx` it doesn’t call `systemctl`.** It matters because, if nginx were stopped, `reload-or-restart` would try to start it with a broken file.
- **With `FALLA=systemctl`**, the double fails on every call: `is-enabled` is false, so it tries `enable`, which fails too. Both appearing is correct.
- **What it doesn’t show:** that nginx understands the file, that `www-data` can read the list or that the port is free. The `listo` in this test comes from the double of `curl`, which never requested anything.

With the real `curl` and a closed port, it kept trying for five seconds and the script exited with 1. No 200 answer was observed.

## 4. The order and the expected result

```bash
#!/bin/bash
# 1-paquetes.sh: instala nginx y curl si faltan. Necesita root y conexión.
# Uso: 1-paquetes.sh
apt-get update || exit 1
apt-get install -y --no-upgrade nginx curl || exit 1
echo "listo: nginx y curl instalados"
```

`-y` answers yes to the questions, because a script can’t answer. Without `--no-upgrade`, `apt-get install` upgrades nginx if there’s a new version: the second run would change something nobody asked for. Updates are needed, but they’re another task, with its own change log entry. Even so, this script depends on what the repositories offer that day: on a new machine it may install another version.

**`ORDEN.md`:**

```text
# The hardware store's price server

Before starting
- Debian 13, with network and an account that can use sudo.
- /srv/ferreteria/precios/lista.txt, and www-data able to pass through and read
  (751 on ferreteria, 755 on precios, 644 on the list). The scripts don't create this.
- A free port on 127.0.0.1. Here it's 8080.

Order, from the scripts' folder
1. sudo ./1-paquetes.sh
2. sudo ./2-sitio.sh / 8080
3. sudo ./3-servicio.sh 8080       with the same port as 2
Between 1 and 3, nginx may answer on port 80 with its sample site.

What you expect the first time
- All three exit with 0.
- 2 says cambiado, cambiado, quitado.                        [seen in the rehearsal]
- 3 ends in "listo: 127.0.0.1:8080 entrega lista.txt".       [seen with doubles]
- curl -i http://127.0.0.1:8080/lista.txt gives 200.         [still to be checked]

What you expect the second time
- All three exit with 0, and 2 says igual three times.       [2, seen in the rehearsal]

If one fails
- Read the message, fix the cause and run again from that script.
- If 3 fails at nginx -t: don't reboot the machine until it exits with 0.
- If 3 fails at curl: nginx's error.log, and ss -ltnp to see who has the port.

What they don't do
- They don't create the list, or accounts, or permissions in /srv. They open nothing to the network.
- They don't undo. To go back: delete the ferreteria link, create the default one,
  nginx -t, reload and delete the site's file.
```

Instead of “still to be checked” goes whatever you’ve seen yourself. If while following the sheet you had to remember the port, the folder or the `chmod u+x`, that was what still needed writing.

**On the server (deduction, not run).** On top of what’s already done, 1 installs nothing, 2 says `igual` three times and 3 ends in `listo`. The comparison between `5-antes` and `6-despues` should come out empty. If a difference appears in the site’s file, your script and your change log didn’t say the same thing; in `arranque.txt`, nginx wasn’t enabled. 3 doesn’t run `enable` if it isn’t needed, and that’s why the change from `/lib` to `/usr/lib` that class 13’s solution explains shouldn’t appear.

After doing it over, 2 says `cambiado`, `cambiado`, `quitado`, and `7-rehecho` should come out the same as `5-antes`: same contents, same owner, same permissions and same links. That shows that scripts 2 and 3 replace entry 3 **on this machine**. It doesn’t show that 1 installs properly, because the packages were already there, or that it’s enough for another machine.

## 5. Iván’s script

**What his test proves.** That running it twice **with the same port** leaves the same thing. It’s true and it counts. It says nothing about running it with another port, which is what he’s planning to do.

**With 8082.** The script doesn’t ask “is the file as it has to be?” but “does this line appear?” It doesn’t, and it adds another block:

```text
$ ./turnos.sh /tmp/ensayo 8082; echo $?
listo: turnos en 127.0.0.1:8082
0
$ cat /tmp/ensayo/etc/nginx/sites-available/turnos
server {
    listen 127.0.0.1:8081;
    root /srv/turnos/publico;
}
server {
    listen 127.0.0.1:8082;
    root /srv/turnos/publico;
}
```

After reloading, nginx would answer on both ports (deduction). The plan was to replace 8081, and it would stay open without anyone knowing. The picture that shows it is the one of the ports.

**Other problems.** Two are enough:

- **It says `listo` even if it fails.** No step stops it. With `etc/nginx` deleted from the rehearsal:

  ```text
  $ ./turnos.sh /tmp/ensayo 8081; echo $?
  ./turnos.sh: line 12: /tmp/ensayo/etc/nginx/sites-available/turnos: No such file or directory
  ln: failed to create symbolic link '/tmp/ensayo/etc/nginx/sites-enabled/turnos': No such file or directory
  listo: turnos en 127.0.0.1:8081
  0
  ```

- **It doesn’t check the arguments.** With none, the root becomes empty and points to the real `/etc` and `/srv`. With `sudo`, it would create folders and leave a site with `listen 127.0.0.1:;`. That’s why you don’t test it: you read it.
- **`listo` promises too much.** It only wrote files: nothing was loaded. It doesn’t warn that `horarios.txt` is missing either.

**What’s done well.** `mkdir -p` can be repeated. So can `ln -sf`, because the link leads to a file and always to the same one; its cost is overwriting whatever was there with that name. The variables are in quotes.

**The shortest tests.** For the first one, run it with 8081, with 8082 and look at the file: you expect a single block. For the second, delete `etc/nginx` from the rehearsal and run it: you expect a code other than 0 and no `listo`.

**The fix.** The minimum is to write the whole file instead of adding, to stop at each step and to check the arguments:

```bash
#!/bin/bash
# turnos.sh: escribe y activa el sitio de turnos. No carga nada en nginx.
# Uso: turnos.sh RAIZ PUERTO
if [ "$#" -ne 2 ] || [[ "$1" != /* ]] || ! [ "$2" -ge 1 ]; then
  echo "Uso: $0 RAIZ PUERTO (RAIZ empieza con /)" >&2
  exit 2
fi
raiz="${1%/}"
puerto="$2"
sitio="$raiz/etc/nginx/sites-available/turnos"
mkdir -p "$raiz/srv/turnos/publico" || exit 1
echo "server {
    listen 127.0.0.1:$puerto;
    root /srv/turnos/publico;
}" > "$sitio" || exit 1
ln -sf "$sitio" "$raiz/etc/nginx/sites-enabled/turnos" || exit 1
echo "escrito: turnos en 127.0.0.1:$puerto; falta recargar nginx"
```

Run with 8081 and then with 8082, it leaves a single block, the one for 8082; without `etc/nginx`, it exits with 1 and doesn’t say `escrito` (“written”).

> **Source:** `-y` and `--no-upgrade`, from [apt-get(8)](https://manpages.debian.org/trixie/apt/apt-get.8.en.html); that `apt-get` suits a script better than `apt`, from “Script usage and differences from other APT tools” in [apt(8)](https://manpages.debian.org/trixie/apt/apt.8.en.html); `reload-or-restart`, from [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html); `mcd`, from “Shell Scripting” in [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), CC BY-NC-SA 4.0. All of that is only linked. The scripts, the outputs and the reasoning are our own.
