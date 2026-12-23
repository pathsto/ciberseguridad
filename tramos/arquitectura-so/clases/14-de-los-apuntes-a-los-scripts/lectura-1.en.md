---
original: f45de1acebaf
---
# From the change log entry to the script

## Repeating by hand isn’t enough

Fictional case. Marta’s nephew already has the change log you put together in class 13. Entry 3 says how the price list was published: a four-line file, a link that activates it and another one that’s deleted. Marta asks him to change the port, and he types everything by hand again. He skips a line and doesn’t notice.

The change log tells what was done. A **script** does it: the same steps, in the same order, with nothing forgotten. To get from one to the other you have to separate four things that are mixed together in the change log:

| In the change log | In the script | In entry 3 |
| --- | --- | --- |
| What will change from one run to another | A **parameter**: whoever runs it writes it | The port |
| What’s always the same | A fixed value, written only once, at the top | `ferreteria`, `root /srv/ferreteria/precios` |
| What has to be there beforehand | A **requirement**: the script checks it and doesn’t make it up | nginx installed, `/srv/ferreteria/precios` with its list |
| What a person decided | Stays in the documentation | Why only `127.0.0.1` |

Anything in the first row that doesn’t become a parameter forces you to edit the script to use it. Anything that becomes a parameter without needing to is one more thing that can be typed wrong.

## A rehearsal folder

A script that writes in `/etc` isn’t tried for the first time in `/etc`. The nephew adds a second parameter, the **root**: the folder everything hangs from. On the server it will be `/`. For testing it’s `/tmp/ensayo`, a folder that has its own `etc/nginx` and its own `srv` inside. The script is the same; what changes is where it writes.

The rehearsal doesn’t need Debian, or nginx, or `sudo`: it’s folders, files and links. While you rehearse, the root is never `/` and the script is never run with `sudo`.

## A worked example: entry 3

This is the direct translation. The comment at the top says “entry 3 of the change log, in the same order,” and `raiz`, `puerto` and `sitio` are the root, the port and the site:

```bash
#!/bin/bash
# sitio-v1.sh: la entrada 3 del registro, en el mismo orden
raiz="${1%/}"
puerto="$2"
sitio="$raiz/etc/nginx/sites-available/ferreteria"
echo "server {
    listen 127.0.0.1:$puerto;
    root /srv/ferreteria/precios;
}" > "$sitio"
ln -s "$sitio" "$raiz/etc/nginx/sites-enabled/ferreteria"
rm "$raiz/etc/nginx/sites-enabled/default"
```

1. **`raiz="${1%/}"`** takes the first argument and, if it ends in `/`, removes that slash. That way `/tmp/ensayo/` and `/tmp/ensayo` give the same thing, and `/` becomes empty: `"$raiz/etc"` is `/etc`, and not `//etc`.
2. **`puerto="$2"`** is the second argument. It gets into the file’s text because the quotes are double.
3. **The `echo` with four lines** replaces `nano`. An editor waits for a person; a script can’t. The `>` creates the file or, if it was already there, replaces all of it.
4. **`ln -s` and `rm`** are the ones in the entry, with the root in front.

Two values that were text in the change log, the port and the root, are now chosen when you call it:

```text
$ ./sitio-v1.sh /tmp/ensayo 8080
$ echo $?
0
```

The file it writes is identical, byte for byte, to the one that was written by hand: its SHA-256 hash starts with `a3dba4b84748`, the same one that appears in class 13. That’s the first test of a translation: that it gets to the same result, not that it looks like the original.

## The second time

The next day, the nephew doesn’t remember whether he had run it. He runs it again, just in case:

```text
$ ./sitio-v1.sh /tmp/ensayo 8080
ln: failed to create symbolic link '/tmp/ensayo/etc/nginx/sites-enabled/ferreteria': File exists
rm: cannot remove '/tmp/ensayo/etc/nginx/sites-enabled/default': No such file or directory
$ echo $?
1
```

Two errors and a code 1. Did something break? The change log doesn’t answer that, because it describes a path that started on a machine without the site. The script repeats the path even if it has already arrived. Before going on, write down what’s in those two folders now and whether the site ended up right or wrong.

The outputs in this class come from our own tests with Bash 5.2.37 and GNU coreutils 9.5, in a rehearsal folder, with no virtual machine and no nginx. They were repeated with macOS’s Bash 3.2.57 and tools: they give the same codes, and the messages from `ln`, `rm` and `mkdir` change a little.

> **Source:** positional parameters, adapted from [Bash Shell Scripting/Positional Parameters](https://en.wikibooks.org/wiki/Bash_Shell_Scripting/Positional_Parameters), by the authors of Wikibooks, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); changes: summary and our own example. That `$1` is the first argument of a script or a function, from “Shell Scripting” in [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), from The Missing Semester (MIT), which is only linked (CC BY-NC-SA 4.0). `${1%/}`, from “Parameter Expansion” in [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), which is only linked. The case, the script, the table and the outputs are our own.
