---
original: 3266913126cf
---
# What the script warns you about when something goes wrong

## No argument

Fictional case. One Monday, the nephew runs `./estado.sh` and forgets the folder. This is what appears, trimmed:

```text
$ ./estado.sh
Estado de
stat: cannot statx '': No such file or directory
lrwxrwxrwx 777 root root /bin
drwxr-xr-x 755 root root /boot
...
```

With no argument, `$1` is empty, `carpeta` ends up empty, and `"$carpeta"/*` becomes `/*`: the report shows everything in the root of the system. The script doesn’t know it was missing something; it does what the text says. In a script that only reads, the error is annoying. In one that deletes or changes permissions it would be serious: that’s why an administration script **checks its arguments before using them**.

## The exit status

Every process, when it ends, leaves a small number for the one that launched it, its **exit status**. By convention, `0` means it went well and any other number means something failed. Bash keeps the last command’s status in `$?`, and overwrites it with the next command:

```text
$ stat -c '%n' /srv/ferreteria/stock.tx
stat: cannot statx '/srv/ferreteria/stock.tx': No such file or directory
$ echo "salida de stat: $?"
salida de stat: 1
$ echo "salida: $?"
salida: 0
```

The second `echo` shows `0` because `$?` is already the status of the first `echo`, which went well. Some numbers have a fixed meaning: Bash gives 126 if it found the program but couldn’t execute it, as you saw in the previous reading, and 127 if it didn’t find it. And not every nonzero status is a failure of the program: `grep` exits with 1 when it didn’t find what it was looking for and with 2 when there was a real error.

A script has an exit status too. With `exit 2` it ends and leaves a 2. If it doesn’t call `exit`, or calls `exit` with no number, it leaves the status of the **last command it ran**.

## A version that warns

The nephew rewrites `estado.sh`:

```bash
#!/bin/bash
# estado.sh: informa permisos y dueños de una carpeta y de lo que tiene adentro.
# Solo lee: no cambia nada.
if [ "$#" -ne 1 ]; then
  echo "Uso: $0 CARPETA" >&2
  exit 2
fi
carpeta="$1"
if [ ! -d "$carpeta" ]; then
  echo "$0: $carpeta no es una carpeta o no la puedo ver" >&2
  exit 1
fi
echo "Estado de $carpeta, con la cuenta $(id -un)"
stat -c '%A %a %U %G %n' "$carpeta" "$carpeta"/*
resultado=$?
echo "Fin del informe"
exit "$resultado"
```

What’s new:

- **`[ ... ]`** is the `test` command: it doesn’t write anything, it only exits with 0 if the condition holds and with 1 if it doesn’t. `if` looks at that status. `"$#" -ne 1` compares numbers (*not equal*); `-d` asks whether the path is a folder, and `!` inverts the answer.
- **`>&2`** sends the message to **standard error**, not to the normal output. That way, `./estado.sh /srv/ferreteria > informe.txt` leaves only the report in the file, and errors keep appearing on the screen.
- **`$(id -un)`** is replaced by what `id -un` writes: the name of the account the script runs with. Reading 3 explains why the report should say it.
- **`resultado=$?`** saves `stat`’s status right after it runs, before the `echo` overwrites it, and **`exit "$resultado"`** returns it at the end. Without those two lines, the script would end with the status of `echo "Fin del informe"`, 0, even if `stat` had failed.

## Testing it with what can go wrong

```text
$ ./estado.sh
Uso: ./estado.sh CARPETA
$ echo $?
2
$ ./estado.sh /srv/ferreteria/stock.txt
./estado.sh: /srv/ferreteria/stock.txt no es una carpeta o no la puedo ver
$ echo $?
1
$ ./estado.sh /srv/ferreteria > informe.txt
$ echo $?
0
```

Each case leaves a different status, and whoever launches the script from another script can decide with that number without reading the messages: `./estado.sh /srv/ferreteria > informe.txt || echo "revisar el informe"`.

## To complete: “o no la puedo ver”

The message says “no es una carpeta **o no la puedo ver**” (“is not a folder **or I can’t see it**”). Why isn’t “doesn’t exist” enough? Think of class 9. For `-d` to say that `/srv/ferreteria/pedidos/viejos` is a folder, the kernel has to find it, and for that the account running the script needs the `x` on every folder on the path. In the test, with `pedidos` lacking the `x` for that account:

```text
$ [ -d /srv/ferreteria/pedidos/viejos ]; echo $?
1
$ stat /srv/ferreteria/pedidos/viejos
stat: cannot statx '/srv/ferreteria/pedidos/viejos': Permission denied
```

The folder exists. What error did the kernel return, and what does that say about what a false `-d` proves? The check asks about it.

> **Source:** the exit status, `exit` with and without a number, `&&`, `||` and `grep`’s statuses, adapted from [Bash Shell Scripting/Exit Status](https://en.wikibooks.org/wiki/Bash_Shell_Scripting/Exit_Status), by the Wikibooks contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); changes: translation, summary and our own example. `$?`, standard error and `test`’s comparisons, from “Shell Scripting” in [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), from The Missing Semester (MIT), which we only link to (CC BY-NC-SA 4.0). Statuses 126 and 127, `-d` and `-ne`, from the sections “EXIT STATUS” and “CONDITIONAL EXPRESSIONS” of [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), which we only link to. The case, the script and the outputs (from our own tests, with the path and the account changed to those of class 9) are our own.
