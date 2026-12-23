---
original: f54cb1c6a760
---
# A reference solution

**What was run and what wasn’t.** Part 1, part 3’s scripts, part 4’s rehearsal and part 5’s searcher were run in a temporary folder, without `sudo`, on macOS with Bash 3.2.57. `nginx`, `systemctl` and `curl` are the imitator’s. **Nothing was run on Debian 13, or with nginx, systemd or Docker, or on Windows, including WSL.** The scripts weren’t tested with Bash 5 or with the GNU tools, which are the ones on Linux and WSL. What’s said about the nursery comes from its prepared outputs and from testing the scripts in a folder, where root’s file was imitated with a read-only one. If your output says something else, yours counts: write it down and look for the cause.

## 1. The file that won’t move

| Case | `salida:` | Why |
| --- | --- | --- |
| a | 1, `Permission denied` | `archivo` is 600: it has `w` and doesn’t have `x` |
| b | 1, the same message | The card can be written to now, and nothing changed |
| c | 0 | `archivo` has `w` and `x`. The card is still 444 |
| d | 1 | Writing **inside** the card does depend on the card’s `w` |
| e | 1 | `archivo` is 500: it has `x` and not `w`, and deleting changes the folder |

**The explanation.** Moving means adding a name to one folder and removing it from another. The book says that a folder’s `x` lets you enter it, for example with `cd`, and that together with `w` it lets you create files inside. With 600 one of the two is missing. The words in `mv`’s message change with the system; what’s repeated is `Permission denied`.

**“It’s read-only.”** `b` refutes it: the card stops being read-only and it fails all the same. `c` confirms it, because the card goes back to 444 and moves. If you hadn’t put it back to 444, `c` would change two things at once, and you wouldn’t know which of them fixed it.

**What isn’t in §39.16.** Two that are used here: that you need `x` on **every** folder along the path, and that **a single** class gets looked at, the owner’s, even if another one has more permissions. Both come from class 9 and its man pages. It’s also valid to say that root skips permissions differently from an ordinary account, if you make clear which part the book does mention.

## 2. Which unit does it belong to?

Another unit counts if you decided it with a piece of data from the case and that piece of data led you to the same cause. If so, don’t count it as a mistake. What doesn’t count is choosing it after solving.

| Case | Unit | What decided it | Classes |
| --- | --- | --- | --- |
| A | Processes | Two processes and a number that’s always the same | 4 and 5 |
| B | The machine | Reads and cycles | 2 |
| C | Files and scripts | The 2 after the permissions | 8 |
| D | The server, or files and scripts | Written, checked and with no effect | 13 and 14 |
| E | Processes | A call that doesn’t return | 4 and 7 |
| F | The machine, processes, or files and scripts | What an image brings and what it doesn’t | 10 |
| G | The machine | A mailbox read as if it were a number | 1 |
| H | Files and scripts | The second run’s code | 14 |
| I | Processes | Two rows with the same name | 6 and 12 |
| J | The machine | The host slows down too | 2 and 3 |

**A.** No. Each process has its own memory: there are two `total` variables, and each one correctly reaches 10. Nobody adds the two results together. A race condition needs something shared, and would give sometimes one thing and sometimes another. It’s fixed by putting the totals together at closing time, for example in a file; if both tills write it at once, then you do have to take care of the order.

**B.** In none. 12 and 42 go to the same line, 2, and push each other out: 40 misses. Average time, $4 + 1 \cdot 100 = 104$ cycles, worse than with no cache. It doesn’t fill up: one line out of ten is used. More lines help only if they separate those two mailboxes: with 20, they go to 12 and 2, and that settles it, but because of how they’re spread and not because of the size. With 43 instead of 42 there are 2 misses, the first ones, and 38 hits: $4 + \frac{2}{40} \cdot 100 = 9$ cycles.

**C.** On the disk. The 2 says that that inode had **two names**. One was deleted; the other is still there, and so is the content. You look for it with `find PATH -samefile`, if you still have a name, or with `find PATH -inum NUMBER`, if you wrote the number down beforehand. With neither, `find PATH -type f -size +5G`. The case says no process has it open: that’s why it isn’t class 8’s other explanation.

**D.** There should be a link in `sites-enabled`, and there’s an ordinary file: it starts with `-`. It’s an old copy. nginx reads the copy, and Sonia edits the other one. That’s why `nginx -t` passes: what it checks is written properly. You compare them with `diff`, keep the copy outside `sites-enabled`, replace it with a link, `nginx -t`, `reload` and look at the page’s content.

**E.** There’s no evidence that it’s frozen. It asked to read from descriptor 0, standard input, and hasn’t had an answer yet. If it was opened from a terminal, it’s waiting for someone to type. `S` means it’s waiting. The test: type something and press Enter. If 0 is connected to something else, `ls -l /proc/PID/fd/0` says so.

**F.** The files inside changed, Debian 13’s libraries and programs. The kernel didn’t: the container uses the virtual machine’s. You have to update **the virtual machine’s** kernel and restart it, or use another one that has it.

**G.** 153 comes out. `110` adds what mailbox 10 **contains**, which is 3. To add 10, you have to store `010` in a mailbox and add that one: for example, put `010` in 21 and write `121`. Changing the content of 10 counts only if nothing else uses it.

**H.** Not the machine: the menu ended up as it was meant to. The script, yes, because it complains about a correct state and can’t be repeated. There are two reasonable fixes: copying instead of moving, so the new one is still there, or asking first whether the new one is there and, if it isn’t, saying “there’s no new menu” and exiting with the code you decide. Covering the error with `|| true` doesn’t count: it hides the real ones too.

**I.** You can state that there are two processes with the same name and two different files. You can’t state which one is legitimate, or that the one in `Public` is malicious: the name doesn’t identify a program, and an odd folder is a reason to look. Next comes comparing the hashes, the signature, who started it and since when. It’s better not to close it before writing things down.

**J.** The most likely thing is that **the host** is short of memory. The virtual machine takes up to 7 of the 8 GB, and what’s left isn’t enough for everything else: it moves pages to disk all the time, which is thrashing. The “available” inside counts the virtual machine’s memory and says nothing about the memory outside. You check it on the host, looking at memory and disk activity with the machine switched on and off. If the disk is quiet and the CPUs are at full tilt, the hypothesis was another one. Lowering the base memory to 2 GB takes a minute; adding virtual CPUs takes more away from the host.

## 3. Monday’s page

**1. The cause.** The script writes to `publico/riego.txt`, a relative path: it counts from the folder Nilda is in, `/home/nilda`. `ls -l` proves it: in `/home/nilda/publico` there’s a file from today, with 18 bytes, those of “jueves cactus 9 h”. The one nginx publishes is Monday’s, with 19, those of “lunes helechos 8 h”. nginx is answering properly: it delivers what it has.

**2. The chain.** With the path corrected and nothing else, from the test in a folder:

```text
$ ./riego.sh jueves; echo "salida: $?"
./riego.sh: line 5: /srv/vivero/publico/riego.txt: Permission denied
publicado: jueves
salida: 0
```

The page stays on Monday. Two more things appear:

- **The file is root’s**, with 644. Nilda can’t write to it, even though the folder is her own.
- **The script doesn’t look at whether it could.** It goes on after the error, says “publicado” and exits with 0, the code of `echo`. It would also say so with a day that isn’t in `turnos.txt`, and then it would leave the page empty: `>` empties the file before `grep` searches.

It’s the answer to `cosecha.sh`, in reading 2: running something with `sudo` once can leave a file of root’s that breaks the next run. The outputs show that the file has been root’s since Monday; they don’t show how that happened.

**3. What hasn’t failed yet.** The link in `sites-enabled` leads to `vivero.conf`, and the file is called `vivero`. nginx answers because it has an earlier configuration loaded. When the machine is restarted, or nginx is, it won’t start. `sudo nginx -t` shows it today and changes nothing. The message, according to the code of nginx 1.26.3, Debian 13’s version:

```text
nginx: [emerg] open() "/etc/nginx/sites-enabled/vivero" failed (2: No such file or directory) in /etc/nginx/nginx.conf:NN
```

`NN` is the line number, which we don’t know. `is-active` and `is-enabled` don’t warn you: one talks about now, and the other, about what’s going to be tried.

**4. The verdict.**

| Fix | What would happen |
| --- | --- |
| Restart | **It gets worse.** nginx doesn’t start, because of the link. Today the page shows Monday; afterwards, nothing |
| Twice the memory | Nothing. There are 649 MB in `available`. The 120 in `free` don’t count what can be recovered. And the machine has to be switched off to do it: the same applies as for restarting |
| Close three `sensores` | They aren’t copies: the four rows have PID 702, and `NLWP` says 4. It’s one process with four threads. `kill 702` ends all of it, and humidity stops being measured |
| `sudo ./riego.sh jueves` right there | The page doesn’t change: root also counts the path from `/home/nilda`. `sudo` skips permissions, not a badly written path |

**5. The repair.** First, a copy of what you can see: the outputs above. Then:

| Step | What I expect |
| --- | --- |
| `sudo ln -sfn /etc/nginx/sites-available/vivero /etc/nginx/sites-enabled/vivero` | `ls -l` shows the path without `.conf` |
| `sudo nginx -t` | `syntax is ok` and `test is successful` |
| `cp -p /srv/vivero/publico/riego.txt ~/riego-lunes.txt` | A copy, just in case |
| `rm -f /srv/vivero/publico/riego.txt` | It works without `sudo`: the folder decides, and it’s Nilda’s |
| Save the new script and `./riego.sh jueves` | `publicado: jueves en /srv/vivero/publico/riego.txt` and 0 |
| `ls -l /srv/vivero/publico` | Owned by `nilda`, 18 bytes, with `r` for the others. If not, `chmod 644` |
| `curl -s http://127.0.0.1:8090/riego.txt` | `jueves cactus 9 h` |
| `./riego.sh viernes`, and the `curl` again | An error and 1. The page stays on Thursday |

The link can go before or after the page, as long as it’s corrected **before any restart**. It’s better first: a hidden fault that brings everything down weighs more than an out-of-date piece of data. A `sudo systemctl reload nginx` at the end checks that it can be loaded.

```bash
#!/bin/bash
# riego.sh: puts together a day’s watering times and publishes them.
# Usage: riego.sh DIA   (the day, in Spanish)
base="/srv/vivero"
if [ "$#" -ne 1 ] || [ -z "$1" ]; then
  echo "Uso: $0 DIA" >&2
  exit 2
fi
turnos="$(grep "^$1 " "$base/turnos.txt")"
if [ -z "$turnos" ]; then
  echo "$0: no encontré turnos para $1. No cambié nada." >&2
  exit 1
fi
echo "$turnos" > "$base/publico/riego.txt" || exit 1
echo "publicado: $1 en $base/publico/riego.txt"
```

It searches first and only then writes. Yours can be different. It’s fine if it passes these four tests: it works from any folder; with a day that isn’t there, it doesn’t touch the page and doesn’t exit with 0; if it can’t write, it doesn’t say “publicado”; and what it publishes is for the day requested. `sudo chown nilda` on the file instead of deleting it also counts, or writing to a temporary file in the same folder and moving it.

One limit: `grep` takes the day as a pattern, so `l.nes` finds `lunes`. It does no harm here; in a script that takes text from other people, you’d have to check it.

**6. What they don’t prove.** Who left the file as root’s or with which command; when the link broke, because the date is that of its creation and the file may have changed name afterwards; which configuration nginx has loaded; whether the times in `turnos.txt` are the right ones. Nor that `sensores` works properly: only that it has four threads.

## 4. The oral

**The eight cases,** run with the imitator:

| What you see | Causes | One command that separates them |
| --- | --- | --- |
| 403 | 1, `precios` is 700; 2, the list is 600 | `ls -ld` of `precios`: if it doesn’t say `drwx------`, it’s the list. On the virtual machine, you look inside with `sudo` |
| 404 | 3, the list changed name; 4, `root` leads to another folder | `ls` of `precios`: if `lista.txt` is there, it’s the site |
| Nobody answers, code 7 | 5, another port; 6, another address | `grep listen` on the site |
| `listo`, 0 and other content | 7, the list changed; 8, `alquileres` (rentals) answers | `cat` of the list: if it’s fine, another site is answering |

3 exits with 1 in the first six. In the last two it exits with 0: it checks that something with that name arrives, not what. `0-requisitos.sh`, from class 15, finds 1, 2, 3 and 8.

**Repairing,** with `/tmp/oral` in front of each path:

| No. | Command |
| --- | --- |
| 1 | `chmod 755` on `precios` |
| 2 | `chmod 644` on `lista.txt` |
| 3 | `mv` from `lista-nueva.txt` to `lista.txt` |
| 4, 5 and 6 | `./2-sitio.sh /tmp/oral 8080`, which writes the site again |
| 7 | Write `martillo 9800` again. The right data isn’t on the server: it comes from the copy you kept outside |
| 8 | Take `alquileres` out of `sites-enabled`, or move it to another port if that site is needed |

After any of them, 3 and the request. In cases 4, 5, 6 and 8, if you don’t run 3, the earlier configuration is still loaded.

**An example said out loud,** for the instance on paper, number 4:

> “The request gives a 404. Someone answers and doesn’t find the file: it isn’t the port or the address, and a permission would give a 403. It could be that the list isn’t there under that name or that the site looks in another folder. I look at `precios`: if `lista.txt` isn’t there, it’s the first one. It’s there. So I look at the site’s `root` line, and I expect another folder. It says `/srv/ferreteria`, `precios` is missing. I correct it with 2, load it with 3 and request again: I expect `martillo 9800`. What I don’t know from this is who changed it.”

With instance 4, looking at the site first also works. What matters is having said beforehand what you expected in each case.

**Explaining.** A good answer says the reason, what would happen with the other option and how it’s checked:

- *`127.0.0.1`:* it only answers the same machine, and nobody asked for anything else. With `0.0.0.0` it would answer on all its addresses. You can see it in `ss -ltn`.
- *The list:* it’s Marta’s data and it changes. If a script created it, every run could overwrite the new prices.
- *Stopping:* if 2 fails and 3 runs all the same, it loads whatever there is, and the code you see is the last one’s.
- *New machine:* the first one already had things nobody wrote down. A clone has them too.

**Predicting.** From the test with the imitator:

| Change | Result |
| --- | --- |
| `2-sitio.sh` with 9090, without 3 | 8080 keeps delivering the list. It’s written, not loaded |
| Then 3 with 9090 | 9090 delivers it. 8080 gives code 7 |
| `chmod 640` on the list | 403: the imitator, like nginx with `www-data`, falls into the class for everyone else |
| `chmod 711` on `precios` | It stays the same. To reach a name you know, `x` is enough; `r` is for listing |

If your list’s group is `www-data`, with 640 it still shows: there the group’s `r` decides.

**Other stages.** *Programming:* with `n > 0` it shows 3 and 1, and ends with `n` at -1. With `n != 0` it goes from 1 to -1, doesn’t touch 0 and doesn’t end. *Security:* the integrity of what was published was affected, because whoever read it got wrong data; so was the availability of the right list, if there was nowhere else to see it. Confidentiality depends on something you don’t know: whether the other list was public. Any of the three counts with its reason; naming confidentiality without that “if” doesn’t.

## 5. Ready to publish

**For any server.** Yours doesn’t look like this one. What it has to meet is the same:

| Criterion | How it’s checked | What isn’t enough |
| --- | --- | --- |
| Someone who isn’t you can set it up | A freshly installed machine and only the sheet | That it works on yours, or on a clone |
| It can be run twice | The second run changes nothing: two identical pictures | That the second gives no error |
| It delivers what it has to deliver | Comparing what was received with the original | A 200, or `listo` |
| It fails with a message and a code | Removing a requirement on purpose | That it has never failed |
| It comes back by itself after a restart | Restarting and requesting | `is-enabled` |
| Each result has its evidence | The four columns, with no gaps kept quiet | “Tested” |
| It doesn’t show anyone’s data | The searcher **and** reading each file | The searcher alone |

**A complete example,** with the hardware store’s server. Seven files go in: `README.md`, `ORDEN.md`, `0-requisitos.sh`, `1-paquetes.sh`, `2-sitio.sh`, `3-servicio.sh` and `INFORME.md`. The five pictures, the notes, the screenshots, the imitator, `romper.sh` and `rotura.txt` stay out. The `README.md`:

```text
# Price server

Sets up an nginx on Debian 13 that publishes a list on 127.0.0.1:8080.
The data is made up.

Start with ORDEN.md. You need a freshly installed virtual machine and an
account that can use sudo. The scripts don’t create the list: the sheet says how.

What was tested and what’s left: INFORME.md.
```

And the report:

| Result | Evidence | How it was obtained | What it doesn’t show |
| --- | --- | --- | --- |
| 2 can be repeated | The second run says `igual` (same) on all three lines | In a folder, with Bash 3.2.57 | That nginx accepts the file |
| 3 warns you if the list doesn’t arrive | With `precios` at 700: `curl: (22) … 403` and exit code 1 | With the imitator | A 403 from nginx |
| 3 doesn’t compare the content | With another list in its place: `listo` and exit code 0 | With the imitator | — |
| It installs from scratch | — | **Still to be run**: a virtual machine with Debian 13 | — |
| It comes back after a restart | — | **Still to be run** | — |

> **Help received.** Example: “I asked for a review of 3. I rejected the suggestion to add `chmod -R 755` because it also gave `x` to the files. I accepted `--retry-connrefused`, after reading what it does in curl(1) and testing with the port closed.”

This report **isn’t enough to pass**: the plan asks for the installation on a virtual machine of your own. It’s honest about what’s missing, and that’s what it has to show until it’s run.

**The searcher.** It finds `192.168.77.5` and not the postal address: there’s no pattern for it. It also exits with 1 because of `127.0.0.1`, which stays. When reading, what usually turns up is the name of a real business in a comment, a city or a date that together with another says whose it is.

**The earlier versions.** From our own test with a git repository in a folder: after deleting a key and saving another version, the searcher doesn’t find it and `git log -p` still shows it. That’s why you copy to a new folder, without `.git`.

> **Source:** those of the practice and the readings. That a single class of permissions gets looked at and the `x` of every folder, from [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html). The message from `nginx -t`, from [ngx_conf_file.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/core/ngx_conf_file.c). They’re linked to. The solutions are our own.
