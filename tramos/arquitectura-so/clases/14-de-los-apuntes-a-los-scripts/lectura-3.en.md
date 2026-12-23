---
original: bb4a95eeb090
---
# Stop in time, in order and with an expected result

## If a step fails, the next one doesn’t run

Bash doesn’t stop when a command fails: it carries on with the line below. In a script that reports, that clutters the output. In one that configures, the next step works on something that isn’t there. That’s why each step that changes something ends in `|| exit 1`: if it goes wrong, the script stops there, with a code other than 0.

Stopping has a cost: the machine may be left halfway, with the file written and no link. There are two ways to reduce it:

- **Check everything before changing anything.** Arguments and requirements go at the top. If a folder is missing, it’s better to know while nothing has been touched yet.
- **Make it possible to run again.** You fix the cause and run the same script. In one test, the first run couldn’t create the link and exited with 1; after correcting the folder’s permissions, the second gave:

```text
$ ./2-sitio.sh /tmp/ensayo 9090
igual:    /tmp/ensayo/etc/nginx/sites-available/ferreteria
cambiado: /tmp/ensayo/etc/nginx/sites-enabled/ferreteria
quitado:  /tmp/ensayo/etc/nginx/sites-enabled/default
```

It picked up where it had left off, without undoing anything by hand. (`quitado` means “removed.”)

## Checking the arguments

```bash
if [ "$#" -ne 2 ] || [[ "$1" != /* ]]; then
  echo "Uso: $0 RAIZ PUERTO (RAIZ empieza con /)" >&2
  exit 2
fi
```

The message shows the usage: the root and the port, and that the root starts with `/`. `[[ "$1" != /* ]]` compares with a pattern: it’s true if `$1` does **not** start with `/`. It prevents two accidents. One is a relative path, which would leave a broken link. The other is worse: if someone types `./2-sitio.sh "$ensayo" 8080` and the variable is empty, the script receives two arguments, and the first is an empty text. With the root empty, `"$raiz/etc"` is the real `/etc`. The port is checked too, before it’s used, in 2 and in 3.

## Three scripts and an order

The installation is split into three, according to what each one touches:

| Order | Script | What it leaves ready | What it needs beforehand |
| --- | --- | --- | --- |
| 1 | `1-paquetes.sh` | nginx and curl installed | Debian, network and root |
| 2 | `2-sitio.sh RAIZ PUERTO` | What’s **written**: the file and the links | 1, and `/srv/ferreteria/precios` |
| 3 | `3-servicio.sh PUERTO` | What’s **loaded** and what happens **at boot** | 2, with the same port |

The number in the name says the order, and each script checks what it can of what it needs. Only 2 can be rehearsed in full in a folder, without `sudo`; 1 isn’t rehearsed. For this class, none of the three was run on a server with Debian 13. 3 talks to a service that’s running:

```bash
nginx -t || exit 1
systemctl is-enabled --quiet nginx || systemctl enable nginx || exit 1
systemctl reload-or-restart nginx || exit 1
```

The second line is “look and change only if needed” in a single one: if nginx is already enabled, `enable` doesn’t run. `reload-or-restart` reloads the service and, if it was stopped, starts it.

Those three lines can go well and the site still not answer. As you saw in class 13, if the port is taken, nginx carries on with the previous configuration and `reload` doesn’t warn you. That’s why the script ends with a real request, with `curl`, and exits with 1 if it doesn’t get the list.

## A shortcut that looks better

Fictional case. The nephew puts everything together in one script and adds an improvement: “if the file didn’t change, why reload?”

```bash
if [ -f "$sitio" ] && [ "$(cat "$sitio")" = "$contenido" ]; then
  echo "igual:    $sitio"
else
  echo "$contenido" > "$sitio" || exit 1
  echo "cambiado: $sitio"
  nginx -t || exit 1
  systemctl reload nginx || exit 1
fi
echo "listo"
```

The server answers on 8080. The nephew runs it with 9090 and `nginx -t` fails, because another site on the same machine has an error: the script exits with 1. He corrects that other file and runs his own again. Before the check, write down which lines this second run shows, what code it exits with and which port nginx answers on. The reading doesn’t solve it. (`listo` means “done.”)

## The expected result

A script is handed over with a sheet, `ORDEN.md`, that answers six questions:

1. **What has to exist beforehand**, and that the scripts don’t create.
2. **In what order** they’re run, with which arguments and with which account. Separately, how to rehearse them, without `sudo` and with a folder instead of `/`.
3. **What you expect to see** the first time, and with what code.
4. **What you expect to see** the second time.
5. **What to do if one fails**: what to look at and which one to carry on from.
6. **What they don’t do**, and how to undo it.

“It should work” isn’t an expected result. “It exits with 0, and `curl -i http://127.0.0.1:8080/lista.txt` gives 200” is: someone else can compare it with what they got and know whether they’ve drifted off.

## To take with you

- What changes between runs is a parameter; what has to be there beforehand, a requirement that gets checked.
- Idempotent means that running it again leaves the same thing. You check it by looking at the state, not at the absence of errors.
- First you check everything, then you change. If a step fails, the script stops and can be run again.
- The order and the expected result are written down. Without them, a script can only be used by whoever made it.

> **Source:** `reload-or-restart`, `is-enabled` and `enable`, from [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html); that nginx goes back to the previous configuration if it can’t apply the new one, from [Controlling nginx](https://nginx.org/en/docs/control.html); `[[ ]]`, from [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html). All of that is only linked. The case, the scripts and `ORDEN.md` are our own. The output of `2-sitio.sh` comes from our own test, with the versions in reading 1; `1-paquetes.sh` and `3-servicio.sh` weren’t run with apt, nginx or systemd.
