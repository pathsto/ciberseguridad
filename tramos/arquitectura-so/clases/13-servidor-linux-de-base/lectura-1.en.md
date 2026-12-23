---
original: f9ec1fd30979
---
# One command, several changes

## The server nobody can repeat

Fictional case. On Saturday, Marta’s nephew set up a server on a virtual machine so the hardware store can look up the price list from a browser. On Monday, Marta asks him what he did to the machine. “I installed nginx and touched the configuration,” he answers. Which configuration? What was there before? How do you go back? He doesn’t remember.

A **baseline server** is a small, known installation: the freshly installed system plus a short list of changes, each with its reason. What makes it known is the list. In this class you’ll keep it in a **change log**, with one entry per change and six pieces of data in each:

1. **What and what for**, in one line.
2. **How it was before**: the previous value, or “it didn’t exist.”
3. **The exact command**, or the file and the lines you changed.
4. **What really changed**, according to a comparison and not to your intention.
5. **How you check** that it works, and what the check gave.
6. **How to undo it.**

The second one is the one people forget most, and the one that can be impossible to get later: once you’ve changed the value, the previous one may not be anywhere else.

## The picture from before

To know what changed, you need something to compare with. These five listings, saved to files before touching anything, are the picture of the system. The full commands are in the practice.

| File | What it records | What it doesn’t see |
| --- | --- | --- |
| `paquetes.txt` | Each installed package, with its version and status | What’s changed by hand, without installing anything |
| `arranque.txt` | Which systemd units are enabled to start, services among them | Whether they’re running now, and what starts because another unit asks for it |
| `puertos.txt` | On which addresses and ports TCP connections, like the ones in this class, are accepted | What the program behind them answers |
| `etc-contenido.txt` | A SHA-256 hash of each file in `/etc` | Permissions, owners and links |
| `permisos.txt` | Permissions, owner, group and links in `/etc`, `/srv` and `/usr/local` | The contents of the files |

Four words from the table:

- A **service** is a program that runs in the background, without a terminal. In Debian they’re started and stopped by **systemd**, process 1, and managed with the `systemctl` command.
- A **unit** is each thing systemd manages: a service is one type of unit.
- A **port** is a number the kernel uses to decide which program gets a connection. It goes with an address: `127.0.0.1:8080` accepts only connections made from the same machine; `0.0.0.0:80`, those arriving through any IPv4 address the machine has, and `[::]:80`, the same with IPv6.
- A **hash** is a number computed from the contents of a file. If one letter changes, the hash changes.

After each change you take another picture and compare them with `diff`. Lines with `<` are only in the first one, and those with `>`, only in the second. If the two are the same, `diff` writes nothing and exits with 0; if there are differences, it exits with 1.

## A worked case: installing nginx

nginx is a web server: it receives requests and answers with files. The nephew, this time with a picture, writes a single command, `sudo apt install nginx`, and compares.

**Sample listing**, put together from the contents of Debian 13’s `nginx` and `nginx-common` packages, version 1.26.3-3+deb13u12. It isn’t a machine’s output: with security updates you may see a later version. It’s trimmed, without the line numbers `diff` writes, and the hashes show only their first twelve characters.

```text
paquetes.txt
> ii  nginx 1.26.3-3+deb13u12
> ii  nginx-common 1.26.3-3+deb13u12
arranque.txt
> nginx.service
puertos.txt
> 0.0.0.0:80
> [::]:80
etc-contenido.txt
> c66fbe205bf4  /etc/nginx/nginx.conf
> ce0901350a02  /etc/nginx/sites-available/default
  (and 15 other files)
permisos.txt
> lrwxrwxrwx root root /etc/nginx/sites-enabled/default /etc/nginx/sites-available/default
  (and many more lines)
```

One command, five changes:

1. **Two packages came in**, not one. `nginx` brings the program; `nginx-common`, the configuration and the file that tells systemd how to start it.
2. **The service will start on its own** every time the machine is turned on. Nobody asked for it: the package’s installation script does it.
3. **There’s a program already accepting connections** on port 80, through all the machine’s addresses. Nobody asked for that either.
4. **There are 17 new files in `/etc`.**
5. **There’s an active sample site**, through a symbolic link like the ones in class 8.

The change log entry ends up like this:

| Data | Entry 2 |
| --- | --- |
| What and what for | Install nginx, to serve the price list |
| Before | No nginx; nothing accepted connections on port 80 |
| Command | `sudo apt install nginx` |
| What changed | Two packages, 17 files in `/etc`, automatic start, port 80 open on all addresses, `default` site active |
| Check | `curl -i http://127.0.0.1/` answers `200` |
| How to undo it | `sudo apt purge nginx nginx-common`, and compare with the picture from before |

The last row names both packages for a reason. `apt remove` takes the program out and leaves the configuration. `apt purge` deletes the configuration too, but **for the packages you name**, and here the configuration belongs to `nginx-common`. It isn’t an exact way back either: that `purge` deletes the whole `/etc/nginx` folder, with anything you’ve added, and leaves in `/var/www/html` a page the package had created. That’s why the entry ends with “compare.”

## A copy isn’t a change log

VirtualBox can save the complete state of the machine in a **snapshot** and go back to it. It works as a safety net, but it doesn’t explain what changed. Also, restoring it loses everything done afterwards, including new files. If the change log lives only inside the virtual machine, it goes with them: keep a copy outside.

> **Source:** installation scripts, the difference between removing and purging a package, and the list of configuration files, adapted from §5.2, “Package Meta-Information,” in [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.package-meta-information.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.en); changes: summary and our own example. What `nginx` and `nginx-common` bring, activate and delete, from the contents of [those packages in Debian 13](https://packages.debian.org/trixie/nginx), read without installing them. `remove` and `purge`, from [apt-get(8)](https://manpages.debian.org/trixie/apt/apt-get.8.en.html); `diff`’s exit statuses, from [diff(1)](https://manpages.debian.org/trixie/diffutils/diff.1.en.html). What a snapshot keeps and loses, from “Snapshots” in the [VirtualBox manual](https://www.virtualbox.org/manual/topics/working-with-vms.html#ct_snapshots). The man pages and the VirtualBox manual are only linked. The case, the table of pictures and the change log are our own.
