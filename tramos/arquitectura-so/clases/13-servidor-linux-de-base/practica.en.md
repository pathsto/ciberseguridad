---
original: 42b15a640386
---
# Set up the server and record each change

**Help allowed: documentation** in parts 1 to 4: the class texts, the man pages (`man systemctl`, `man diff`) and the nginx documentation. It’s for looking up how something is written, not for getting the finished change log. In part 5, **no help**. Everything is free and needs no account: nginx and curl are in Debian’s packages.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and write it in your change log:

- **With a virtual machine:** the one from class 3, with the `/srv/ferreteria` tree and the accounts from class 9. You do everything.
- **Without a virtual machine:** you write by hand the same commands, files, predictions and change log entries, and where it says “check,” you use the sample listings at the end. Each part says which one. Next to each result write “read in a listing,” not “run.”

Don’t open the listings at the end before writing your prediction. If you work with the virtual machine, you don’t need them.

The server will listen only on `127.0.0.1`: nothing is exposed to the network. Between installing nginx and configuring it, port 80 is open on the virtual machine. With the NAT network VirtualBox sets by default, [it can’t be reached](https://www.virtualbox.org/manual/topics/networkingdetails.html) from outside unless you configure port forwarding: don’t configure it.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `apt` fails, don’t take the picture as if it had finished: read the error and run `sudo apt install` again once you’ve solved it.
- If nginx doesn’t start, look at `systemctl status nginx` and `sudo journalctl -u nginx`.
- If `nginx -t` fails, don’t `reload` or reboot: correct the line it points to. To go back to the sample site, delete the `ferreteria` link, create the `default` one again with `sudo ln -s /etc/nginx/sites-available/default /etc/nginx/sites-enabled/default` and repeat the `-t`.
- If you stop during part 4 and had already broken the file, put it back from `ferreteria.bien`. In every case, before leaving check the `-t` and run `sudo systemctl enable --now nginx`.
- If you can’t get back, restore the snapshot, with your change log already saved outside.

In part 4 you’ll break the file on purpose: there, the `-t` and the `reload` have to fail.

## 1. A place for each thing (20 min)

1. **Before opening anything**, write down which folder you’d put each of these six things in, and why: nginx’s configuration, the price list that’s published, a script of yours to check the server, the log of the requests, the nginx program and a note of yours about the changes.
2. In chapter 39 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), read §39.1, “Files And Directories,” and §39.17, “Making And Mounting A File System.” Write down in your own words what the directory hierarchy is and what `mount` does to the tree. Which of your six answers does the book confirm?
3. In the [Debian handbook, §B.2.1](https://debian-handbook.info/browse/en-US/stable/sect.filesystem-hierarchy.html), look up the folders you chose and correct your list. Mark which sentence made you change each one.
4. Write down what you expect `findmnt -T /srv` to say; it shows which file system a folder is in. Check it. Without a virtual machine: in the `mount` output shown in §39.17, say which file system `/srv` would be in and why.

**To pick up later:** save the six answers, with the corrections and their sentences.

## 2. The starting point (35 min)

**With a virtual machine.** You need `sudo`. If your account can’t use it, open a separate root terminal with `su -` only for those commands, and drop the `sudo`. In that terminal `~` is `/root`: always write the full path, `/home/<your-account>/registro/...`, also after `>` and in the `cp` in part 4.

1. Open your change log in a text file **outside** the virtual machine. Write **entry 0**: what has changed from class 3’s installation until today. Use your notes from classes 3, 9, 10 and 11, and look for evidence of what you didn’t write down:

   ```sh
   zgrep -h -E '^(Start-Date|Commandline)' /var/log/apt/history.log*
   apt-mark showmanual
   getent passwd | grep /home
   ls -l /usr/local/bin
   ```

   Mark each thing as “noted,” “this output says so” or “I can’t reconstruct it.” What kind of change doesn’t appear in any of the four outputs?
2. Optional: with the virtual machine turned off, take a snapshot in VirtualBox and write down its name. It goes before updating, so you can also go back if the update fails. Restoring it loses what you do afterwards.
3. Bring the system up to date with `sudo apt update` and `sudo apt upgrade`, and record that in entry 0 too. That way, the picture that follows doesn’t mix updates with your changes.
4. Take the first picture. Type the commands by hand:

   ```sh
   mkdir -p ~/registro/0-antes
   chmod 700 ~/registro
   cd ~/registro/0-antes
   dpkg-query -W -f '${db:Status-Abbrev} ${binary:Package} ${Version}\n' | LC_ALL=C sort > paquetes.txt
   systemctl list-unit-files --state=enabled --no-legend | awk '{print $1}' | LC_ALL=C sort > arranque.txt
   ss -Hltn | awk '{print $4}' | LC_ALL=C sort > puertos.txt
   sudo find /etc -type f -exec sha256sum {} + | LC_ALL=C sort -k2 > etc-contenido.txt
   sudo find /etc /srv /usr/local -printf '%M %u %g %p %l\n' | LC_ALL=C sort -k4 > permisos.txt
   ```

   `awk '{print $1}'` keeps only the first column, and `sort` always puts them in the same order: without that, two identical pictures could look different.
5. **Test the method before trusting it.** For the pictures that follow you can recall the commands from your terminal history (up arrow), changing only the destination folder in the `mkdir` and the `cd`, and in the full paths if you use the root terminal. Without changing anything, take another picture in `~/registro/0-otra` with the same commands and compare: `diff -r ~/registro/0-antes ~/registro/0-otra; echo "salida: $?"`. Write down beforehand what you expect. If any difference appears, find out where it comes from: you’ll see it again in the next comparisons and it isn’t a change of yours.

**Without a virtual machine.** Write entry 0 for a new installation of Debian 13 without a desktop, with the tree and the accounts from class 9: what you’d put as “before.” For each of the five pictures, write a change it would show and one it wouldn’t. Explain what step 5 would prove and what you’d do if it gave a difference.

**To pick up later:** save entry 0 and the `0-antes` folder, or your two lists of changes.

## 3. Three changes, three entries (60 min)

After each change, take a new picture with the same commands (`1-curl`, `2-nginx`, `3-sitio`), compare it with the previous one with `diff -r` and write the entry with the six pieces of data.

**First, the prediction.** Make a table with three rows, one per change, and five columns, one per picture. In each cell write “same” or which line you expect to appear or disappear. Complete all of it before starting.

1. **curl**, a client for making requests from the terminal: `sudo apt install curl`. If you already had it, write down since when according to `history.log` and go on to the second change. Compare. Without a virtual machine: **listing A**.
2. **nginx**: `sudo apt install nginx`. Compare and try `curl -i http://127.0.0.1/`. Then check which account each process runs with: `ps -o user,pid,ppid,args -C nginx`. Which one is the main one? Without a virtual machine: **listing B**.
3. **The hardware store’s site.** Look in `puertos.txt` to see that 8080 is free; if it isn’t, choose another and write it down.
   - Write the file with `sudo nano /etc/nginx/sites-available/ferreteria`, with the four lines from reading 2.
   - Activate it, and deactivate the sample site:

     ```sh
     sudo ln -s /etc/nginx/sites-available/ferreteria /etc/nginx/sites-enabled/ferreteria
     sudo rm /etc/nginx/sites-enabled/default
     sudo nginx -t
     ```

   - **Before the reload**, write down what you expect from `curl -i http://127.0.0.1:8080/lista.txt` and from `curl -i http://127.0.0.1/`. Check it.
   - Run `sudo systemctl reload nginx`, write down what you expect now from the same two requests and check it.
   - Take the picture and compare. In which of the five does it show that the sample site was deactivated? Without a virtual machine: **listing C**.
4. **What can be read.** With `root` set to `precios`, write down what nginx answers to `/lista.txt`, `/nada.txt`, `/sueldos.txt` and `/`, and why. Check it with `curl -i` and look at the last lines of `sudo tail /var/log/nginx/error.log`. Are any of the ones that fail due to permissions? Show the log line you base your answer on. Without a virtual machine: **listing D**.
5. Reread your three entries. Could someone else undo them in reverse order, without asking you anything? Correct what’s missing. Don’t undo them.

**To pick up later:** save the table with the cells you got wrong, the comparisons and the three entries.

## 4. Coming back on its own (30 min)

**The table, before testing.** One row per moment and three columns: `systemctl is-active nginx`, `systemctl is-enabled nginx` and what `curl -i http://127.0.0.1:8080/lista.txt` answers.

1. Now, without touching anything.
2. After `sudo systemctl disable nginx`.
3. After rebooting the virtual machine (`sudo reboot`).
4. After `sudo systemctl start nginx`.
5. After `sudo systemctl enable nginx` and another reboot.

Check each row. Moments 2 and 4 are separated by a reboot. Can you tell them apart with these three columns? If not, what other test tells them apart? Without a virtual machine: **listing E**.

**The broken file.** Save a copy in your folder: `cp /etc/nginx/sites-available/ferreteria ~/registro/ferreteria.bien`. Take the semicolon off the `root` line. Write down what you expect from `sudo nginx -t`, from `sudo systemctl reload nginx` and from the usual `curl`, and check it. What would happen if you rebooted now? Answer without testing it. Then put the file back with `sudo cp ~/registro/ferreteria.bien /etc/nginx/sites-available/ferreteria`, and check the `-t`, the `reload` and the `curl`. Without a virtual machine: **listing F**.

Finish with a picture called `4-final`. Compare it with `3-sitio`: what do you expect, if you left everything as it was?

**To pick up later:** save the table and the final picture. The server has to be left running and enabled.

## 5. Iván’s change log (35 min)

Both routes do this part the same way, on paper. Fictional case.

Iván set up a server on the `recepcion` virtual machine at Nora’s medical office, so the opening hours can be seen. The plan was for the hours to be at `127.0.0.1:8082`, and for the server to come back on its own after a power cut. This is his change log:

| Time | What I did | Before | I checked | Undo with |
| --- | --- | --- | --- | --- |
| 10:05 | `sudo apt install nginx` | There was no web server | `curl -i http://127.0.0.1/` gives 200 | `sudo apt purge nginx` |
| 10:20 | I created `/etc/nginx/sites-available/turnos` (port `127.0.0.1:8081`, folder `/srv/turnos/publico`), linked it in `sites-enabled`, deleted the `default` link and did a `reload` | Only the `default` site | `curl -i http://127.0.0.1:8081/horarios.txt` gives 200 | Delete the link, create the `default` one again and `reload` |
| 10:40 | I changed `8081` to `8082` in `turnos` | `8081` | `sudo nginx -t` says “test is successful” | Go back to `8081` |
| 10:55 | I reviewed the boot | — | `arranque.txt` is the same as before I started: the boot is fine | — |

At 11:00 he took the pictures and compared them with the ones from 10:00. Between 10:55 and 11:10 nobody touched the machine, and it hasn’t been rebooted since 9. **Sample listing**, made up for the case and trimmed: all the differences are there, except the other files `nginx-common` brings and the links in `/etc/rc*.d`.

```text
$ diff -r fotos/10-00 fotos/11-00
paquetes.txt
> ii  nginx 1.26.3-3+deb13u12
> ii  nginx-common 1.26.3-3+deb13u12
puertos.txt
> 127.0.0.1:8081
etc-contenido.txt
> (hash)  /etc/nginx/nginx.conf
> (hash)  /etc/nginx/sites-available/default
> (hash)  /etc/nginx/sites-available/turnos
permisos.txt
> -rw-r--r-- root root /etc/nginx/nginx.conf
> -rw-r--r-- root root /etc/nginx/sites-available/default
> -rw-rw-rw- root root /etc/nginx/sites-available/turnos
> lrwxrwxrwx root root /etc/nginx/sites-enabled/turnos /etc/nginx/sites-available/turnos
< -rw-r----- nora nora /srv/turnos/fichas.txt
> -rw-r--r-- nora nora /srv/turnos/fichas.txt

$ systemctl is-active nginx
active
$ cat /etc/nginx/sites-available/turnos
server {
    listen 127.0.0.1:8082;
    root /srv/turnos/publico;
}
```

`/srv/turnos` and `/srv/turnos/publico` are `drwxr-xr-x`, owned by nora. Hand in:

- a verdict on each entry: what the evidence supports and what it doesn’t;
- what changed and the change log doesn’t say;
- what happens if the power goes out tonight and the machine is turned on again, on 8081 and on 8082;
- the commands, in order, to reach what the plan asked for, each with its check, and the entries you’d write;
- what you can’t know from this evidence.

**To pick up later:** save your verdict before opening the solution.

## Sample listings for the route without a virtual machine

None of them is a machine’s output. A, B and C were put together from the index and the contents of Debian 13’s packages (December 2026), for an installation without a desktop and with the standard utilities. D, E and F, from the documentation and the source code of nginx and systemd. With security updates you may see later versions. They’re trimmed: only the lines each comparison adds (`>`) or removes (`<`), under the name of each picture. A picture that isn’t listed came out the same.

**Listing A.** `0-antes` against `1-curl`:

```text
paquetes.txt
> ii  curl 8.14.1-2+deb13u7
> ii  libcurl4t64:amd64 8.14.1-2+deb13u7
> ii  libldap-common 2.6.10+dfsg-1
> ii  libldap2:amd64 2.6.10+dfsg-1
  (and 6 other libraries)
etc-contenido.txt
< (a hash)  /etc/ld.so.cache
> (another hash)  /etc/ld.so.cache
> ab6e6cc0dad4  /etc/ldap/ldap.conf
permisos.txt
> drwxr-xr-x root root /etc/ldap
> -rw-r--r-- root root /etc/ldap/ldap.conf
```

`/etc/ld.so.cache` is the list of libraries that the system rebuilds when a new one is installed.

**Listing B.** `1-curl` against `2-nginx`: the one in reading 1. Also:

```text
$ curl -i http://127.0.0.1/
HTTP/1.1 200 OK
(trimmed)
$ ps -o user,pid,ppid,args -C nginx
USER         PID    PPID COMMAND
root         812       1 nginx: master process /usr/sbin/nginx -g daemon on; master_process on;
www-data     813     812 nginx: worker process
```

**Listing C.** Before the `reload`, the request to 8080 can’t connect and the one to 80 gives 200. Afterwards, the other way round. `2-nginx` against `3-sitio`:

```text
puertos.txt
< 0.0.0.0:80
< [::]:80
> 127.0.0.1:8080
etc-contenido.txt
> a3dba4b84748  /etc/nginx/sites-available/ferreteria
permisos.txt
> -rw-r--r-- root root /etc/nginx/sites-available/ferreteria
< lrwxrwxrwx root root /etc/nginx/sites-enabled/default /etc/nginx/sites-available/default
> lrwxrwxrwx root root /etc/nginx/sites-enabled/ferreteria /etc/nginx/sites-available/ferreteria
```

**Listing D.** The code of each request and what it adds to `error.log`, without the date or the request’s data:

```text
/lista.txt    200
/nada.txt     404   open() "/srv/ferreteria/precios/nada.txt" failed (2: No such file or directory)
/sueldos.txt  404   open() "/srv/ferreteria/precios/sueldos.txt" failed (2: No such file or directory)
/             403   directory index of "/srv/ferreteria/precios/" is forbidden
```

**Listing E.** Three outputs without saying which moment they’re from. Assign to each the moments of your table that match. The same output can fit more than one:

```text
(x)  active    enabled   200
(y)  inactive  disabled  can’t connect
(z)  active    disabled  200
```

**Listing F.** With the semicolon deleted:

```text
$ sudo nginx -t
nginx: [emerg] unexpected "}" in /etc/nginx/sites-enabled/ferreteria:4
nginx: configuration file /etc/nginx/nginx.conf test failed
$ sudo systemctl reload nginx; echo "salida: $?"
Job for nginx.service failed.
(trimmed)
salida: 1
$ curl -i http://127.0.0.1:8080/lista.txt
HTTP/1.1 200 OK
(trimmed)
```

> **Source:** *Operating Systems: Three Easy Pieces*, by Remzi and Andrea Arpaci-Dusseau, is only linked (no open license). *The Debian Administrator's Handbook*, by Raphaël Hertzog and Roland Mas, is linked in English, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.en). The formats of each picture come from [dpkg-query(1)](https://manpages.debian.org/trixie/dpkg/dpkg-query.1.en.html), [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html), [ss(8)](https://manpages.debian.org/trixie/iproute2/ss.8.en.html) and [find(1)](https://manpages.debian.org/trixie/findutils/find.1.en.html); nginx’s messages, from its [source code](https://github.com/nginx/nginx/tree/release-1.26.3/src). All of that is only linked. The cases, the site and the listings are our own.
