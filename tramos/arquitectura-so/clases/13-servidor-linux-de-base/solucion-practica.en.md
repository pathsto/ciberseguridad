---
original: c0717d8a237a
---
# A reference solution

This solution was put together from the documentation, nginx’s source code and the contents of Debian 13’s packages. **It wasn’t run on a virtual machine.** If your output says something else, yours is the one that counts: write it down and look for the cause.

## 1. A place for each thing

| Thing | Place | Why |
| --- | --- | --- |
| nginx’s configuration | `/etc/nginx` | This machine’s configuration |
| Price list | `/srv/ferreteria/precios` | Data the server delivers |
| Script of your own | `/usr/local/bin` | You install it, outside the packages |
| Log of the requests | `/var/log/nginx` | It changes on its own while the service runs |
| nginx program | `/usr/sbin` | The package brings it |
| Your note | Your folder in `/home`, with a copy outside the machine | It’s yours, not the server’s |

The book explains that everything hangs from a single tree and that `mount` adds another file system at a folder of that tree. It does **not** say what goes in `/etc` or in `/srv`: it doesn’t confirm any of the six answers. That’s a convention, and the Debian handbook is the one that tells it. Saying the book confirms it is the most common mistake here.

In the `mount` output of §39.17, `/srv` isn’t listed as a mount point: it’s in the same file system as `/`, on `/dev/sda1`. In a Debian installation with everything in one partition, `findmnt -T /srv` also shows the mount of `/`.

## 2. The starting point

**Entry 0.** The `apt` history shows which packages were requested and when; `getent`, the accounts; `ls`, the installed scripts. What doesn’t appear in any output are the changes made by hand to files and folders: a `chmod`, a `chown`, a line edited in `/etc`. If you didn’t write them down, the honest answer is “I can’t reconstruct it,” and it’s a good result: it tells you from which moment your change log is reliable.

**The method.** Two pictures in a row without changes have to come out the same: `diff` writes nothing and exits with 0. If a difference appears, something changes on its own or the command doesn’t sort the same way both times. Without this test, later on you’d blame that difference on your change.

**One thing for each picture**, for the route without a virtual machine. There are other valid answers:

| Picture | Shows | Doesn’t show |
| --- | --- | --- |
| `paquetes.txt` | Installing `curl` | A line edited in `nginx.conf` |
| `arranque.txt` | `systemctl disable nginx` | `systemctl stop nginx` |
| `puertos.txt` | A service that starts listening | A site publishing another folder through the same port |
| `etc-contenido.txt` | A line edited in `nginx.conf` | A `chmod` on that file |
| `permisos.txt` | A `chmod` in `/srv` | A line changed in `lista.txt` |

## 3. Three changes, three entries

| Change | paquetes | arranque | puertos | etc-contenido | permisos |
| --- | --- | --- | --- | --- | --- |
| curl | `curl` comes in with its libraries | Same | Same | `ld.so.cache` changes; `/etc/ldap/ldap.conf` may come in | `/etc/ldap` may come in |
| nginx | `nginx` and `nginx-common` come in | `nginx.service` comes in | `0.0.0.0:80` and `[::]:80` come in | 17 files come in | Those files, their folders and links come in |
| The site | Same | Same | The two for 80 go out, `127.0.0.1:8080` comes in | `sites-available/ferreteria` comes in | The file and its link come in, the `default` link goes out |

- **curl** looked like “just a program” and touched `/etc`. Which libraries come in depends on what you already had: if there are fewer on your machine than in the listing, it isn’t a mistake.
- **nginx:** the main process is the one whose parent (`PPID`) is 1, and it runs as root. The workers run as `www-data`; there may be one per CPU.
- **Before the reload**, 8080 doesn’t accept connections and 80 keeps answering, even though the files already say something else. After the reload it’s reversed. That pair of tests is the one that shows the difference between written and loaded.
- **The sample site** disappears in `permisos.txt`, because what was deleted is a link. `etc-contenido.txt` doesn’t see it. `puertos.txt` shows the consequence.

**The four requests.** `/lista.txt` gives 200. `/nada.txt` and `/sueldos.txt` give 404: nginx looks for them inside `precios`, and they aren’t there. `/` gives 403, and that isn’t due to permissions either: `error.log` says `directory index of ... is forbidden`, because a folder without an index page was requested. None of the three that fail is due to permissions; in that case it would say `(13: Permission denied)`.

**Entries 1 to 3:**

| Data | 1. curl | 2. nginx | 3. Site |
| --- | --- | --- | --- |
| What for | Testing the server from the terminal | Serving the price list | Publishing `precios` only for the same machine |
| Before | It wasn’t there | No nginx; 80 closed | `default` site on 80; 8080 free |
| Command | `sudo apt install curl` | `sudo apt install nginx` | The four-line file, `ln -s`, `rm` of the `default` link, `nginx -t`, `reload` |
| What changed | The table’s row | The table’s row | The table’s row |
| Check | `curl --version` | `curl -i http://127.0.0.1/` gives 200 | 8080 gives 200 and 80 doesn’t connect |
| Undo with | `sudo apt purge curl` and `sudo apt autopurge`, looking first at the list of what it’s going to remove | `sudo apt purge nginx nginx-common` | Create the `default` link again, delete the `ferreteria` one, `nginx -t`, `reload` and delete the file |

The reverse order matters: if you undo 2 first, `/etc/nginx` is deleted with your site inside. And after each step back you compare: `/var/www/html` stays even if you purge both packages.

## 4. Coming back on its own

| Moment | is-active | is-enabled | Request to 8080 |
| --- | --- | --- | --- |
| 1. Now | active | enabled | 200 |
| 2. After `disable` | active | disabled | 200 |
| 3. After rebooting | inactive | disabled | Doesn’t connect |
| 4. After `start` | active | disabled | 200 |
| 5. After `enable` and rebooting | active | enabled | 200 |

In listing E, (x) is from moments 1 and 5, (y) from 3 and (z) from 2 and 4.

Moments 2 and 4 give the same even though the machine was rebooted in between. To tell them apart you have to look at how long it’s been running: `systemctl status nginx` shows the time it started, and `uptime`, how long ago the machine was turned on.

**The broken file.** `nginx -t` fails and gives the file and the line. It points to the one with the brace, not the `root` one, because only there does nginx notice that the semicolon was missing. The `reload` fails and the request keeps giving 200, with the previous configuration. If the machine were rebooted, nginx wouldn’t start: `nginx.service` runs an `nginx -t` first, and the previous configuration no longer exists anywhere. The service would say `enabled` and `failed` at the same time.

The final picture has to come out the same as `3-sitio`, except perhaps for one line of `permisos.txt`: the link `/etc/systemd/system/multi-user.target.wants/nginx.service`. According to the packages’ code, the installation creates it pointing to `/lib/systemd/system/nginx.service`, and `systemctl enable`, to `/usr/lib/systemd/system/nginx.service`. In Debian 13 `/lib` is a link to `/usr/lib`, so both lead to the same file. Write it down: it’s a real change in the link’s text, with no effect at boot. Any other difference needs an explanation.

## 5. Iván’s change log

**Entry by entry.**

- **10:05, installing nginx.** `paquetes.txt` and the files in `/etc` support it. It’s incomplete: it doesn’t record that the package enables the service at boot and opens port 80. And its way back is wrong: `purge nginx` doesn’t remove `nginx-common`, which is the owner of `/etc/nginx`.
- **10:20, the site.** The evidence supports it: the file, the link and `127.0.0.1:8081` in `puertos.txt`; port 80 isn’t listed, so the `default` site is no longer loaded.
- **10:40, the port.** It’s written, not loaded. The file says 8082, but at 11:00 the one accepting connections is 8081. `nginx -t` checked that the file can be understood, not that it’s in use. The `reload` was missing.
- **10:55, the boot.** The fact is true and the conclusion isn’t. **There should have been a difference and there isn’t.** Installing nginx adds `nginx.service` to `arranque.txt`. If it isn’t there, the service wasn’t left enabled: most likely someone ran `disable` after installing. “No differences” was the warning sign.

**What changed and the change log doesn’t say.**

- `nginx.service` isn’t enabled.
- `turnos` has permissions 666: any account can rewrite the configuration nginx will read, as root, at the next `reload` or boot. A file created with `sudo nano` normally ends up as 644, like the others.
- `fichas.txt` went from 640 to 644: now any account on the machine can read it. It isn’t published on the web, because the site looks in `publico`, but nothing else protects it any more.

**If the power goes out.** nginx doesn’t start, and doesn’t answer on 8081 or on 8082. If it were only enabled, without touching anything else, it would answer on 8082.

**To the plan, in order.**

1. `cat /etc/nginx/sites-available/turnos`: with 666, someone may have changed it. Here it says what it has to say.
2. `sudo chmod 644 /etc/nginx/sites-available/turnos`. Before: 666. You check it with `ls -l`.
3. `sudo nginx -t` and `sudo systemctl reload nginx`. You check it with two requests: `curl -i http://127.0.0.1:8082/horarios.txt` gives 200 and the one to 8081 doesn’t connect.
4. `sudo systemctl enable nginx`. Before: not enabled. You check it with `is-enabled` and, if Nora agrees, by rebooting.
5. `fichas.txt`: before going back to 640, ask Nora whether the change was on purpose. If it wasn’t, `sudo chmod 640 /srv/turnos/fichas.txt`.

Each step gets its entry, with the value from before. The old entries **aren’t rewritten**: you add one that corrects them and says why. Doing step 4 before step 3 also works. What doesn’t work is enabling it and calling it done without the `reload`: until the next reboot, 8081 would be the one answering.

**What can’t be known.** Who made the three unrecorded changes, at what time between 10:00 and 11:00, and whether they were on purpose. Nor whether someone read `fichas.txt` while it was open, or whether the contents of something in `/srv` changed: none of the five pictures looks at that.

> **Source:** what the packages bring and activate, from the contents of [nginx and nginx-common in Debian 13](https://packages.debian.org/trixie/nginx) and of [nginx.service](https://sources.debian.org/src/nginx/1.26.3-3+deb13u12/debian/nginx-common.nginx.service/); the messages and the codes, from [nginx 1.26.3’s source code](https://github.com/nginx/nginx/tree/release-1.26.3/src); `enable`, `disable` and `reload`, from [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html); where the boot link points, from the code of `deb-systemd-helper`, in the [init-system-helpers](https://packages.debian.org/trixie/init-system-helpers) package, 1.69~deb13u1, and from [systemd 257’s source code](https://github.com/systemd/systemd/blob/v257/src/shared/install.c); the tree and `mount`, from §39.1 and §39.17 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf). All of that is only linked. The purpose of each folder, from §B.2 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.filesystem-hierarchy.html), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.en). The reasoning is our own.
