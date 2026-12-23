---
original: 9e68ca40d66f
---
# Where each thing goes and who gets to read it

## The tree says whose file it is

A Linux system has a single tree of folders, which starts at `/`. Where a file is isn’t a matter of tidiness: it says who manages it. Debian follows a standard, the *Filesystem Hierarchy Standard* (FHS). To set up a server, five places are enough:

| Place | What goes there | Who changes it |
| --- | --- | --- |
| `/usr` | Programs and files that packages bring | The packages. Not you |
| `/usr/local` | What you install by hand, like `estado.sh` in class 11 | You |
| `/etc` | This machine’s configuration | Packages bring an initial one; you change it |
| `/srv` | The data the server delivers | You |
| `/var` | What changes on its own while the system runs, like the logs in `/var/log` | The services |

What happens if you don’t respect it? Suppose someone corrects an option in `/usr/lib/systemd/system/nginx.service`, a file that belongs to the package. It works. When an update arrives, the package puts its own version back and the change disappears without asking. Files in `/etc` that the package declares as configuration are treated differently. If you didn’t touch them, they’re updated. If you did and the new version changed too, `dpkg`, the program that installs packages, asks you which one to keep.

That’s why a change in `/usr` is a time bomb, even if it works today: the change log would say it’s done and the machine would no longer have it.

## Adding instead of editing

Within `/etc`, a file of your own is better than editing one that belongs to the package. Debian’s `nginx.conf` reads everything in `/etc/nginx/sites-enabled/`. The custom is to write each site in `sites-available` and activate it with a symbolic link:

```text
/etc/nginx/sites-available/ferreteria    the file, written once
/etc/nginx/sites-enabled/ferreteria      a link to the one above: activates the site
```

The hardware store’s site has four lines:

```nginx
server {
    listen 127.0.0.1:8080;
    root /srv/ferreteria/precios;
}
```

- `listen` says on which address and port it accepts connections. With `127.0.0.1`, only from the same machine: it’s enough for testing and nothing is opened to other machines.
- `root` says which folder it looks in. nginx appends the path of the request: if it’s asked for `/lista.txt`, it opens `/srv/ferreteria/precios/lista.txt`. It has nothing to do with the root account, even though it’s spelled the same.

Deactivating the site means deleting the link: the file stays. In the picture, that activation shows up in `permisos.txt`, which shows links, and not in `etc-contenido.txt`, which only looks at regular files.

## Which account nginx reads with

nginx runs as several processes. The main one starts as root, reads the configuration and opens the ports. The ones that handle requests are called *workers* and run with the account given by the `user` line of `nginx.conf`: in Debian, `www-data`. When a request arrives, a worker opens the file. So what you saw in class 9 applies: `www-data` has to be able to pass through each folder on the path and read the file.

`www-data` isn’t Marta and isn’t in the `ferreteria` group. It gets the class of the other accounts, like Lucía:

| Component | Permissions | `www-data` gets | Result |
| --- | --- | --- | --- |
| `/srv/ferreteria` | `drwxr-x--x` | `--x` | Passes |
| `/srv/ferreteria/precios` | `drwxr-xr-x` | `r-x` | Passes |
| `/srv/ferreteria/precios/lista.txt` | `-rw-r--r--` | `r--` | Reads it: answers `200` |

nginx translates the kernel’s error into a code for the browser:

- `ENOENT`, it doesn’t exist: it answers **404**.
- `EACCES`, no permission: it answers **403**.

A 403 also appears for another reason: if a folder is requested, there’s no index page and nginx isn’t allowed to show the listing. The code is the same; `/var/log/nginx/error.log` says which of the two it was.

## To complete: one folder up

Fictional case. Marta wants `stock.txt` to be visible too. The nephew changes one line: `root /srv/ferreteria;`. “There’s no problem with the salaries,” he says, “because `sueldos.txt` is 600.”

With the permissions from class 9, complete what nginx answers to each request and **why**:

| Request | File | Permissions | Answers |
| --- | --- | --- | --- |
| `/precios/lista.txt` | `lista.txt` | `-rw-r--r--` | 200 |
| `/stock.txt` | `stock.txt` | `-rw-rw-r--` | … |
| `/sueldos.txt` | `sueldos.txt` | `-rw-------` | … |
| `/pedidos/prueba.txt` | in `pedidos`, `drwxrwx---` | doesn’t matter | … |

The nephew is right about `sueldos.txt`. But what does it now depend on that the salaries aren’t published? Think of a copy like class 11’s `.sueldos.bak`, with permissions 644, in that same folder. The check asks about it.

> **Source:** the purpose of each folder, adapted from §B.2, “Organization of the Filesystem Hierarchy,” and the treatment of configuration files, from §5.2.3, both from [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.filesystem-hierarchy.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.en); changes: selection, summary and the column on who changes it. `listen` and `root`, from the nginx documentation, module [ngx_http_core_module](https://nginx.org/en/docs/http/ngx_http_core_module.html), and `user`, from [ngx_core_module](https://nginx.org/en/docs/ngx_core_module.html#user); the 403 and 404 codes, from its source code, version 1.26.3 ([ngx_http_static_module.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/http/modules/ngx_http_static_module.c) and [ngx_http_core_module.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/http/ngx_http_core_module.c)); that Debian uses `www-data` and reads `sites-enabled`, from the `nginx.conf` in the [package](https://packages.debian.org/trixie/nginx). All of that is only linked. The case, the tables and nginx’s answers are our own deductions, not observed output.
