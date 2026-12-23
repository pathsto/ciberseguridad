---
original: e44f5c8eca99
---
# Run it twice and end up in the same place

## Two opposite failures

`sitio-v1.sh` gave two errors on the second run, but the site ended up right: the file was rewritten the same, the link was already there and `default` was already gone. The errors were about steps already done.

Fictional case. The messages bother the nephew and he makes them disappear. He uses `ln -sf`, which replaces the link if it’s already there, and `rm -f`, which doesn’t complain if there’s nothing to delete. While he’s at it, he changes `>` to `>>`, “so as not to overwrite whatever was there.” Two runs:

```text
$ ./sitio-agrega.sh /tmp/ensayo 8080
$ ./sitio-agrega.sh /tmp/ensayo 8080
$ echo $?
0
$ cat /tmp/ensayo/etc/nginx/sites-available/ferreteria
server {
    listen 127.0.0.1:8080;
    root /srv/ferreteria/precios;
}
server {
    listen 127.0.0.1:8080;
    root /srv/ferreteria/precios;
}
```

No errors, code 0 and the file wrong: `>>` adds at the end, and it added twice. The first version complained with the right result; this one doesn’t complain with the wrong one. **A script finishing without errors doesn’t say what state the machine was left in.** To know that, you have to look at the state.

## Idempotent

A script is **idempotent** if running it several times, with the same arguments, leaves the machine the same as running it once. It isn’t the same as “it gives no errors,” or as “the second time it does nothing”: it’s about the state things end up in.

You get there by changing the question each step asks. The change log entry says what to do: “create the link.” The idempotent script says **how it has to end up**: “there has to be a link, and it has to lead to this file.” The same shape always follows from that:

1. **Look** at how it is.
2. **If it’s already as requested**, say so and touch nothing.
3. **If it isn’t**, change it and say so.

Some commands already work this way:

| Command | The second time |
| --- | --- |
| `mkdir -p carpeta` | The folder is there: it exits with 0 and doesn’t touch what’s inside. Without `-p`, it gives an error |
| `chmod 644 archivo` | Leaves 644 again, however it was before |
| `echo … > archivo` | Rewrites the whole file with the same text |
| `echo … >> archivo` | **No:** it adds again |

## A worked example: the site’s file

```bash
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
```

- **`contenido`** holds how the file has to end up, with its four lines.
- **`[ -f … ]`** asks whether the file is there, and `"$(cat "$sitio")"` is replaced by what it says. The two texts are compared **whole**: if someone touched a line, they aren’t equal.
- **“antes decía”** (“it used to say”) shows the previous value before overwriting it. It’s the change log’s second piece of data, the one that can’t be recovered later. `igual` means “same” and `cambiado`, “changed.”
- **`|| exit 1`** stops the script if the file couldn’t be written. Reading 3 explains why.

With just a `>` it would be idempotent too. The comparison adds something else: the output says what changed. If you run the script on a server you thought was up to date and it says `cambiado`, you’ve learned something.

That file now belongs to the script. If someone edits it by hand, the next run writes its own version again. Changes are made in the script or in its parameters. Before this step, the complete script checks that there isn’t a link in that place: `>` would follow it and write in the file it leads to.

## To complete: the link

The second step, with a missing reason:

```bash
if [ "$(readlink "$enlace")" = "$sitio" ]; then
  echo "igual:    $enlace"
elif [ -e "$enlace" ] || [ -L "$enlace" ]; then
  echo "$enlace ya existe y no lleva a $sitio" >&2
  exit 1
else
  ln -s "$sitio" "$enlace" || exit 1
  echo "cambiado: $enlace"
fi
```

`readlink` writes the path a link holds. `-e` asks whether there’s anything with that name and `-L`, whether it’s a symbolic link. Both are needed: with a broken link, `-e` is false.

The middle case stops; its message says that the link “already exists and doesn’t lead to” the site’s file. The nephew proposes deleting it: “`ln -sf` overwrites it and that’s that, so it never fails.” Complete: it’s better to stop because whatever is there with that name… The check asks about it.

> **Source:** the definition of idempotence for a program that changes a system’s state, adapted from “Computer science meaning” in [Idempotence](https://en.wikipedia.org/wiki/Idempotence), by the authors of Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); changes: translation, summary and application to a script. `mkdir -p`, `ln -f` and `readlink`, from the GNU coreutils pages in Debian 13: [mkdir(1)](https://manpages.debian.org/trixie/coreutils/mkdir.1.en.html), [ln(1)](https://manpages.debian.org/trixie/coreutils/ln.1.en.html) and [readlink(1)](https://manpages.debian.org/trixie/coreutils/readlink.1.en.html); `-e`, `-f` and `-L`, from “CONDITIONAL EXPRESSIONS” in [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html). The man pages are only linked. The case, the fragments and the outputs (from our own tests, with the versions in reading 1) are our own.
