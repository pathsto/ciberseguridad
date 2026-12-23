---
original: 48eda6e09664
---
# From commands to a script

## The report every morning

Fictional case. Every morning Marta wants to know the state of the permissions in `/srv/ferreteria`, the tree from class 9: who owns each thing and what each class of account can do. Her nephew used to handle it by typing the same command by hand:

```sh
stat -c '%A %a %U %G %n' /srv/ferreteria /srv/ferreteria/*
```

One day he got a letter wrong and didn’t notice. He decides to save the command in a **script**: a text file with commands that Bash reads and runs in order, just as if you typed them yourself. That way the command is written correctly once and repeats the same way every day.

## A worked example: `estado.sh`

The nephew writes this file, `estado.sh`, in his home folder on the virtual machine:

```bash
#!/bin/bash
# estado.sh: permisos y dueños de una carpeta y de lo que tiene adentro
carpeta="$1"
echo "Estado de $carpeta"
stat -c '%A %a %U %G %n' "$carpeta" "$carpeta"/*
```

Line by line:

1. **`#!/bin/bash`** is the interpreter line (*shebang*). When you ask the kernel to run the file, with the `execve` call from class 7, the kernel sees that it starts with `#!` and launches `/bin/bash`, passing it the file. Without that line, who interprets it depends on where it’s launched from.
2. **`#`** starts a comment: Bash ignores the rest of the line. It’s there so whoever reads it later knows what it does.
3. **`carpeta="$1"`** stores the first argument in the variable `carpeta`. A script’s arguments are called **positional parameters**: `$1` is the first, `$2` the second, and so on; `$0` is the name the script was launched with and `$#`, how many arguments it received, not counting `$0`. No spaces go around the `=`: `carpeta = "$1"` would make Bash look for a program called `carpeta`.
4. **`echo`** writes a header line. Inside double quotes, `$carpeta` is replaced by its value; inside single quotes, it isn’t.
5. **`"$carpeta"/*`** is a **filename expansion** (*globbing*): Bash replaces the `*` with the names of what’s in the folder, in alphabetical order, **before** calling `stat`. If there are matches, `stat` doesn’t see the asterisk: it receives the list already built. Names that start with a dot aren’t included in `*`, and if no name matches, Bash leaves the `*` as it is and `stat` receives the path with a literal asterisk.

## Running it

The nephew tries it. The outputs in this class come from our own tests, on a copy of the tree from class 9 with Bash 5.3 and GNU coreutils 9.7, the coreutils version in Debian 13. They were observed with **a single unprivileged account that owns the whole copy**; here they’re shown with the path, owner and group of class 9. Whatever depends on root or on other accounts wasn’t observed: it’s stated separately, as a deduction.

```text
$ ./estado.sh /srv/ferreteria
bash: ./estado.sh: Permission denied
$ echo $?
126
$ bash estado.sh /srv/ferreteria
Estado de /srv/ferreteria
drwxr-x--x 751 marta ferreteria /srv/ferreteria
drwxrwx--- 770 marta ferreteria /srv/ferreteria/pedidos
drwxr-xr-x 755 marta ferreteria /srv/ferreteria/precios
-rw-rw-r-- 664 marta ferreteria /srv/ferreteria/stock.txt
-rw------- 600 marta ferreteria /srv/ferreteria/sueldos.txt
```

Why does one way fail and the other not? It’s what you saw in class 9, now with a script:

- **`./estado.sh`** asks the kernel to *execute* the file, and for that the kernel requires the `x`. The file was created with `-rw-r--r--`, with no `x` for anyone: the kernel rejects it and Bash reports code 126, which means “I found it, but I can’t execute it.” With the `x`, the kernel launches `/bin/bash`, which then has to open the file to read it: to run a script with `./` you need the `x` and also the `r`. In our own test, a script at `--x------` gave “Permission denied” and 126.
- **`bash estado.sh`** executes `/bin/bash`, which does have the `x`, and Bash *opens the file to read it*. For that, the `r` is enough.

With `chmod u+x estado.sh` the owner can execute it, and `./estado.sh /srv/ferreteria` gives the same as `bash estado.sh`.

## Quotes

Fictional case. Marta, the owner of `/srv/ferreteria`, creates a new folder, `/srv/ferreteria/precios viejos`, with a space in its name. Tomás couldn’t: in that folder, `drwxr-x--x`, the group has no `w`. The nephew had written a first version without quotes, with `carpeta=$1` and `stat ... $carpeta`:

```text
$ ./estado.sh "/srv/ferreteria/precios viejos"
Estado de /srv/ferreteria/precios viejos
drwxr-xr-x 755 marta ferreteria /srv/ferreteria/precios
stat: cannot statx 'viejos': No such file or directory
```

When `$carpeta` is used without quotes, Bash cuts the value at each space, which is called **word splitting**, and `stat` receives two arguments: `/srv/ferreteria/precios` and `viejos`. The first one exists, so the report shows the permissions **of another folder**, with no warning, and the error that does appear talks about a `viejos` nobody asked for. With the quotes in `estado.sh`, `"$carpeta"` arrives whole:

```text
$ ./estado.sh "/srv/ferreteria/precios viejos"
Estado de /srv/ferreteria/precios viejos
drwxr-xr-x 755 marta ferreteria /srv/ferreteria/precios viejos
-rw-rw-r-- 664 marta ferreteria /srv/ferreteria/precios viejos/lista.txt
```

The practical rule: **every variable that holds a path goes inside double quotes**, `"$1"`, `"$carpeta"`. Quotes don’t stop the expansion of `*` if the asterisk is left outside, as in `"$carpeta"/*`.

> **Source:** positional parameters, `$#`, `"$@"` and `#!/bin/bash` with `chmod +x`, adapted from [Bash Shell Scripting/Positional Parameters](https://en.wikibooks.org/wiki/Bash_Shell_Scripting/Positional_Parameters), by the Wikibooks contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); changes: translation, summary and our own example. That `foo = bar` calls a program `foo`, and the list of special variables, from “Shell Scripting” in [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), from The Missing Semester (MIT), which we only link to (CC BY-NC-SA 4.0). Code 126, word splitting and that `*` doesn’t include names that start with a dot, from the sections “EXIT STATUS,” “Word Splitting” and “Pathname Expansion” of [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), which we only link to. That the kernel recognizes `#!` and launches the interpreter, from [execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html), which we only link to. The case, the script and the outputs (from our own tests) are our own.
