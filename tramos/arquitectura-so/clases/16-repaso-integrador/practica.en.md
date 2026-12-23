---
original: 926307b6ec03
---
# A review, a diagnosis and a rehearsal

**Help allowed: documentation** in parts 1 and 5. In parts 2, 3 and 4, **no help**: no assistant, no search engine, no notes. That’s the assessment’s condition. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Where to work.** Write down which one you chose:

- **In a folder:** any terminal with Bash, on Linux, on macOS or on Windows with [WSL](https://learn.microsoft.com/en-us/windows/wsl/install). This class’s new scripts have only been tested on macOS: they still have to be tested on Linux and on WSL, with Bash 5 and the GNU tools. All five parts can be done in full, without `sudo` and without a virtual machine.
- **On paper:** parts 2 and 3 are on paper for every route. In part 1, you compare with the solution. Part 4 has its own instance for paper. In part 5, you put together the list of files and the report by hand. Write “predicted,” not “run.”
- **On your virtual machine:** part 4 has a separate section, for breaking and repairing the real server. It doesn’t replace the others.

**Parts 3 and 4, without a connection.** Before you disconnect, get part 4’s things ready: `2-sitio.sh` and `3-servicio.sh`, which are in the solution to class 14; the imitator in `/tmp/imita`, which is in class 15’s practice and may have been deleted by a restart; and `armar.sh` and `romper.sh`, copied without reading the cases. That time is part of part 4’s 25 minutes of preparation. Then copy or print both sets of instructions and disconnect. Connect again to see the solution.

**Where to stop.** There are four sessions. If you can, leave at least a day between one and the next:

1. The opening question, the review, the readings with their checks and part 1 (86 min).
2. Parts 2 and 3 (95 min).
3. Parts 4 and 5 (90 min).
4. The planted error, the new cases and the final submission (60 min).

**The messages.** The scripts speak Spanish. `publicado` is “published,” `listo` is “ready,” `salida` is the exit code, `falta` is “missing,” `No cambié nada` is “I didn’t change anything,” `no encontré` is “I didn’t find,” `ya hay una rotura anotada` is “there’s already a fault on record” and `no pude terminar` is “I couldn’t finish.” The days are `lunes` (Monday), `martes` (Tuesday), `jueves` (Thursday) and `viernes` (Friday).

## 1. The file that won’t move (25 min)

1. Open chapter 39 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf) at §39.16, “Permission Bits And Access Control Lists” (pages 22 to 24). You already read it for class 9. Now look for two things: what `x` allows on a folder, on its own and **together with `w`**, and what `chmod 600` does with each class of accounts.
2. Set up the case. You have to see a number other than 0 on the first line: root skips permissions, and with that account the exercise doesn’t work. If it gives 0, use another account or do it on paper.

   ```sh
   id -u
   cd "$(mktemp -d)"
   mkdir fichas archivo
   echo 'Luna, vacuna 14/11' > fichas/luna.txt
   chmod 444 fichas/luna.txt
   chmod 600 archivo
   ls -l
   ```

3. Fictional case. At a vet’s they want to move Luna’s card to the folder `archivo` (archive). **Before running**, write down whether each command will work and why. Run them in order:

   | Case | Command |
   | --- | --- |
   | a | `mv fichas/luna.txt archivo/; echo "salida: $?"` |
   | b | `chmod 644 fichas/luna.txt`, and `a`’s `mv` again |
   | c | `chmod 444 fichas/luna.txt` and `chmod u+x archivo`, and the `mv` again |
   | d | `echo 'refuerzo 14/12' >> archivo/luna.txt; echo "salida: $?"` |
   | e | `chmod 500 archivo; rm -f archivo/luna.txt; echo "salida: $?"` |

4. Explain why `a` fails, with the sentence from the book that supports it. Someone says: “It fails because the card is read-only.” Which case refutes that, and why wouldn’t `c` be enough if you hadn’t put the 444 back?
5. Which part of your explanation is **not** in §39.16? Look for two rules you used that the section doesn’t state.

To delete everything, from the same terminal: `chmod 700 archivo` and then `rm -r fichas archivo`.

**To pick up again:** keep the table and your explanation.

## 2. Which unit does it belong to? (45 min)

**No help.** Ten fictional cases, mixed on purpose. For each one, **in this order**:

1. write which unit it belongs to: the machine, processes, files and scripts, or the server;
2. write what decided it, in half a line;
3. solve it in two or three sentences;
4. put how confident you are, from 1 to 5.

That’s about four minutes per case. If you go past five, write down where you got stuck and move on. Don’t open the solution until you’ve finished all ten.

**A.** At an ice cream shop the same program is opened twice, once at each till. Each one adds up its sales in a global variable, `total`. At closing time, each till has sold 10 and both show 10. The owner expected 20. It happens every day in the same way. A neighbour says: “It’s a race condition, two of them adding at once and treading on each other.” Is the neighbour right?

**B.** With class 2’s cache, which has 10 lines and starts empty, a program reads mailboxes 12 and 42 alternately, 20 times each: 12, 42, 12, 42… That’s 40 reads. Don’t count the instructions. In how many is there a hit? With 4 cycles for the cache and 100 for memory, what’s the average time? Someone suggests a cache with more lines “because this one fills up.” Does it fill up? What happens if the second piece of data goes in mailbox 43?

**C.** At a photo studio, the disk is almost full. They delete `boda.mov`, which takes up 6 GB, and `df` doesn’t go down. No process has it open. Before it was deleted, `ls -l` showed this:

```text
-rw-r--r-- 2 lara lara 6442450944 Nov 12 18:20 boda.mov
```

Where are the 6 GB?

**D.** At a cooperative, Sonia edits the site in `sites-available/coop`. `nginx -t` passes, `reload` gives no error, and the page goes on publishing the previous folder. `ls -l /etc/nginx/sites-enabled` shows:

```text
-rw-r--r-- 1 root root 74 Nov  3 09:12 coop
```

Why doesn’t it change, and what do you do?

**E.** A program that puts together receipts “froze.” `strace` shows a single line and stays there, without finishing it:

```text
read(0, 
```

`ps` says it’s in `S`. Is it frozen? What is it waiting for?

**F.** A program needs something that only a newer kernel than the virtual machine’s has. Someone changes the container’s image from `debian:bookworm`, which is Debian 12, to `debian:trixie`, which is Debian 13. Inside, `/etc/os-release` now says 13 and `uname -r` shows the same as before. What changed, what didn’t, and what has to be updated?

**G.** In the Little Man Computer, mailbox 20 holds a price, 150. Whoever wrote the program wanted to add 10 to it and put `520`, `110`, `902`, `000`. Mailbox 10 contains `003`. What comes out, and how is it corrected?

**H.** A script publishes a menu with `mv menu-nuevo.txt menu.txt || exit 1`. The first run exits with 0. The second, straight afterwards, exits with 1: `menu-nuevo.txt` doesn’t exist. `menu.txt` is fine. Does the machine have to be repaired? And the script?

**I.** At a bakery with Windows, `Get-Process -Name horno` shows two rows. With an elevated session, the paths are `C:\Panaderia\horno.exe` and `C:\Users\Public\horno.exe`. What can you state, and what can’t you?

**J.** A computer with 8 GB slows to a crawl **altogether** while it’s running a virtual machine with 7 GB of base memory: the browser outside does too. Inside, `free -m` says there are 5 GB available. “There’s memory to spare, it’s the CPU,” someone says, and wants to give it more virtual CPUs. What’s going on?

When you finish, compare with the solution and make a list: the cases you got wrong, the ones you got right with a confidence of 1 or 2, and the class the solution names for each one. **Go back to those classes and redo those cases another day**, without looking. Write down the date.

**To pick up again:** keep the ten answers and that list.

## 3. Monday’s page (50 min)

**No help and no connection.** On paper, for every route. Fictional case. A plant nursery has a server on a virtual machine with Debian. Every morning, Nilda runs `riego.sh` (watering) with the day, and the page shows what gets watered at what time. Today is Thursday, November 19, and the page is still on Monday.

The script, in `/home/nilda`:

```bash
#!/bin/bash
# riego.sh: puts together a day’s watering times and publishes them.
# Usage: riego.sh DIA   (the day, in Spanish)
dia="$1"
grep "^$dia " /srv/vivero/turnos.txt > publico/riego.txt
echo "publicado: $dia"
```

nginx publishes `/srv/vivero/publico` on `127.0.0.1:8090`. What follows are **outputs prepared** for the case: they didn’t come from a machine with Debian. They were taken one after another, with the account `nilda`. `recortado` means “shortened.”

```text
$ curl -i http://127.0.0.1:8090/riego.txt
HTTP/1.1 200 OK
(recortado)

lunes helechos 8 h
$ pwd
/home/nilda
$ ./riego.sh jueves; echo "salida: $?"
publicado: jueves
salida: 0
$ curl -s http://127.0.0.1:8090/riego.txt
lunes helechos 8 h
$ cat /srv/vivero/turnos.txt
lunes helechos 8 h
martes rosales 8 h
jueves cactus 9 h
$ ls -l /home/nilda/publico /srv/vivero/publico
/home/nilda/publico:
total 4
-rw-r--r-- 1 nilda nilda 18 Nov 19 08:05 riego.txt

/srv/vivero/publico:
total 4
-rw-r--r-- 1 root root 19 Nov 16 08:02 riego.txt
$ ls -ld /srv/vivero/publico
drwxr-xr-x 2 nilda nilda 4096 Nov 16 08:02 /srv/vivero/publico
$ systemctl is-active nginx; systemctl is-enabled nginx
active
enabled
$ ls -l /etc/nginx/sites-available /etc/nginx/sites-enabled
/etc/nginx/sites-available:
total 4
-rw-r--r-- 1 root root 68 Nov 12 10:05 vivero

/etc/nginx/sites-enabled:
total 0
lrwxrwxrwx 1 root root 38 Nov 12 10:05 vivero -> /etc/nginx/sites-available/vivero.conf
$ free -m
               total        used        free      shared  buff/cache   available
Mem:             961         312         120           1         640         649
Swap:              0           0           0
$ ps -L -o pid,ppid,lwp,nlwp,stat,cmd -C sensores
    PID    PPID     LWP NLWP STAT CMD
    702       1     702    4 Ssl  /usr/local/bin/sensores
    702       1     715    4 Ssl  /usr/local/bin/sensores
    702       1     716    4 Ssl  /usr/local/bin/sensores
    702       1     717    4 Ssl  /usr/local/bin/sensores
```

`sensores` is another of the nursery’s programs, which measures humidity. A colleague of Nilda’s looked at the screen and suggests four fixes:

1. “Restart the machine, that way the page gets updated.”
2. “It’s short of memory. Give it twice as much.”
3. “There are four copies of `sensores` stuck. Close three.”
4. “Run `sudo ./riego.sh jueves` right there, where you are.”

Hand in:

1. **Why the page shows Monday.** Which line of the outputs proves it.
2. **The chain.** Nilda corrects only what you found in point 1 and runs it again. Predict the message, the code and what the page shows. What else has to be corrected for Thursday to be published and for the script to say so if it couldn’t?
3. **What hasn’t failed yet.** There’s a problem that doesn’t show today. Which one it is, when it’s going to show and which command would show it today, without risk.
4. **A verdict on the four fixes:** what would really happen with each one.
5. **The repair**, in order, with the commands and the corrected script. Next to each step, what you expect to see.
6. **What these outputs don’t prove.** At least two things.

If you haven’t finished after 50 minutes, write down what’s left and go on another day. The one thing that can’t be missing is the diagnosis: points 1 to 3.

**To pick up again:** keep your diagnosis before opening the solution. If you want to test your script, copy it to a temporary folder and change `/srv/vivero` to that folder. You don’t need `sudo`.

## 4. The oral, against the clock (60 min)

In the oral you’re given part of a challenge with an instance you haven’t seen. **This rehearsal doesn’t use a challenge:** the instance comes from your own server, broken by a script that doesn’t tell you what it broke.

### Prepare the instance (25 min)

Work in `~/montaje`, where you kept the server’s scripts and class 15’s imitator. You need `2-sitio.sh`, `3-servicio.sh` and the imitator in `/tmp/imita`, with its three names. If you don’t have them or changed them a lot, use the ones in the solution to class 14 and the imitator in class 15’s practice.

`armar.sh` (put together) leaves a healthy server in a folder. Copy it exactly:

```bash
#!/bin/bash
# armar.sh: leaves the price server working in a folder, so it can be broken.
# Usage: armar.sh CARPETA   (the folder: it has to start with /tmp/ and not exist)
if [[ "$1" != /tmp/?* ]] || [[ "$1" == *..* ]] || [ -e "$1" ]; then
  echo "Uso: $0 CARPETA (empieza con /tmp/ y todavía no existe)" >&2
  exit 2
fi
aqui="$(dirname "$0")"
mkdir -p "$1/etc/nginx/sites-available" "$1/etc/nginx/sites-enabled" \
  "$1/srv/ferreteria/precios" || exit 1
echo "martillo 9800" > "$1/srv/ferreteria/precios/lista.txt" || exit 1
chmod 755 "$1" "$1/srv" "$1/srv/ferreteria/precios" || exit 1
chmod 751 "$1/srv/ferreteria" || exit 1
chmod 644 "$1/srv/ferreteria/precios/lista.txt" || exit 1
"$aqui/2-sitio.sh" "$1" 8080 || exit 1
echo "listo: $1"
```

`romper.sh` (break) changes **one** thing at random:

```bash
#!/bin/bash
# romper.sh: breaks ONE thing on the price server and doesn’t say which.
# Usage: romper.sh RAIZ PUERTO [NUMERO]   (the same root and port as in 2-sitio.sh)
# Saves the number in rotura.txt, next to this script. With / it only runs on a virtual machine.

if [ "$#" -lt 2 ] || [ "$#" -gt 3 ] || [[ "$1" != /* ]]; then
  echo "Uso: $0 RAIZ PUERTO [NUMERO] (RAIZ empieza con /)" >&2
  exit 2
fi
raiz="${1%/}"
puerto="$2"
numero="${3:-$((RANDOM % 8 + 1))}"
if [[ "$puerto" == *[!0-9]* ]] || [[ "$numero" != [1-8] ]]; then
  echo "$0: el puerto son cifras, y NUMERO va de 1 a 8" >&2
  exit 2
fi
if [ "$raiz/" -ef / ]; then raiz=""; fi
if [ -z "$raiz" ] && { ! systemd-detect-virt --vm --quiet ||
  systemd-detect-virt --container --quiet; }; then
  echo "$0: con / solo corre en una máquina virtual. No cambié nada." >&2
  exit 1
fi

nota="$(dirname "$0")/rotura.txt"
if [ -e "$nota" ]; then
  echo "$0: ya hay una rotura anotada en rotura.txt. No cambié nada." >&2
  exit 1
fi
datos="$raiz/srv/ferreteria/precios"
sitio="$raiz/etc/nginx/sites-available/ferreteria"
activos="$raiz/etc/nginx/sites-enabled"
if [ ! -f "$datos/lista.txt" ] || [ ! -f "$sitio" ] || [ ! -L "$activos/ferreteria" ] ||
  ! grep -q "listen 127.0.0.1:$puerto;" "$sitio"; then
  echo "$0: el servidor no está como lo deja la hoja. No cambié nada." >&2
  exit 1
fi

# cambiar OLD NEW: replaces a text in the site’s file
cambiar() {
  grep -qF "$1" "$sitio" && nuevo="$(sed "s|$1|$2|" "$sitio")" && echo "$nuevo" > "$sitio"
}
echo "$numero" > "$nota" || exit 1
case "$numero" in
  1) chmod 700 "$datos" ;;
  2) chmod 600 "$datos/lista.txt" ;;
  3) mv "$datos/lista.txt" "$datos/lista-nueva.txt" ;;
  4) cambiar "root /srv/ferreteria/precios;" "root /srv/ferreteria;" ;;
  5) cambiar "127.0.0.1:$puerto;" "127.0.0.1:$((puerto + 1));" ;;
  6) cambiar "127.0.0.1:$puerto;" "127.0.0.2:$puerto;" ;;
  7) echo "martillo 7300" > "$datos/lista.txt" ;;
  8) mkdir -p "$raiz/srv/alquileres" && chmod 755 "$raiz/srv/alquileres" &&
    echo "martillo 6900" > "$raiz/srv/alquileres/lista.txt" &&
    chmod 644 "$raiz/srv/alquileres/lista.txt" &&
    echo "server {
    listen 127.0.0.1:$puerto;
    root /srv/alquileres;
}" > "$activos/alquileres" ;;
esac || {
  rm -f "$nota"
  echo "$0: no pude terminar. Empezá con otra instancia." >&2
  exit 1
}
echo "listo: rompí una cosa. No abras rotura.txt todavía"
```

Give them execute permission with `chmod u+x armar.sh romper.sh`.

**Before running it, read the eight cases** and predict what `3-servicio.sh` would show with each one: a 403, a 404, nobody answering (`curl`’s code 7) or `listo` with content that isn’t the right one. You’ll see that no symptom belongs to a single case. For each symptom, write **one command that separates** its causes. That table is your preparation: in the rehearsal you won’t look at it.

Then put it together and break it:

```sh
./armar.sh /tmp/oral
./romper.sh /tmp/oral 8080
```

### The rehearsal (25 min, against the clock)

Set a timer and speak **out loud**, even if there’s nobody there. If you don’t speak, or can’t do it out loud right now, use your own way of communicating: sign language, a text reader or writing straight through, with the same timer and without going back to edit. If there is someone, give them the list further down: they ask “why?” and “what would make you change your mind?”, and they don’t help.

1. **Solve (10 min).** Run this and say what you see:

   ```sh
   OTRA=/tmp/oral PATH="/tmp/imita:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
   OTRA=/tmp/oral PATH="/tmp/imita:$PATH" curl -fsS http://127.0.0.1:8080/lista.txt; echo "salida: $?"
   ```

   The right list is `martillo 9800` (hammer 9800). Name **two possible causes before looking at anything else**, choose the test that separates them, find the cause, repair it and run the two lines again.
2. **Explain (4 min).** Toss a coin twice: heads and heads, why `127.0.0.1` and not `0.0.0.0`; heads and tails, why the scripts don’t create the list; tails and heads, why each step stops if it fails; tails and tails, why it had to be tested on a new machine.
3. **Predict and check (6 min).** On the folder, now repaired, choose one change, say what’s going to happen in 3 and in the request, and only then make it:
   - run `./2-sitio.sh /tmp/oral 9090` and request the list on 8080 **without** running 3; then run 3 with 9090 and request it on both ports;
   - `chmod 640` on `lista.txt`;
   - `chmod 711` on `precios`.
4. **From other stages (5 min).** The oral includes questions from two earlier stages. If you saw other things in yours, change them:
   - *Programming.* `n = 3`, and then `while n > 0: show n; n = n - 2`. What does it show? What changes if the condition is `n != 0`?
   - *Introduction to security.* For an hour your server published someone else’s list. Was confidentiality, integrity or availability affected? Which piece of data are you missing to answer better?

**On paper:** instead of point 1, use this instance. Cover everything and uncover one output at a time, **in the order you choose**, after saying what you expect. They’re outputs from our own test with the imitator; the folder is shown as `/tmp/oral`.

| Request | Command | Output |
| --- | --- | --- |
| Symptom | Point 1’s two lines | `curl: (22) The requested URL returned error: 404`, and `salida: 1` in 3 |
| 1 | `ls -l` of `precios` | `-rw-r--r--`, `lista.txt` |
| 2 | `cat` of `lista.txt` | `martillo 9800` |
| 3 | `ls -ld` of `srv`, `ferreteria` and `precios` | `drwxr-xr-x`, `drwxr-x--x`, `drwxr-xr-x` |
| 4 | `cat` of the site | `listen 127.0.0.1:8080;` and `root /srv/ferreteria;` |
| 5 | `ls` of `sites-enabled` | `ferreteria` |

In point 3, choose one change, predict and check with the solution.

### Compare yourself (10 min)

As soon as you finish, without looking again, write in five lines what you said. If you did it in writing, mark those five ideas in your text. Then mark each box **only if you can copy next to it the sentence of yours that meets it**:

- [ ] I gave the symptom with the message and the code, not with “it doesn’t work.”
- [ ] I named two causes before searching.
- [ ] The test I chose gave a different result depending on the cause.
- [ ] I changed a single thing.
- [ ] I repeated the same two lines after repairing, and looked at the content.
- [ ] My explanation says what would happen with the other option.
- [ ] My prediction could have turned out wrong.
- [ ] I said something my test doesn’t show.
- [ ] I answered the two questions from other stages.

Now you can open `rotura.txt` (on paper, the solution) and compare the number with the cause you gave. If two boxes were left unmarked or the cause was another one, delete the folder and the number with `rm -r /tmp/oral` and `rm -f rotura.txt`, put together another instance **another day** and repeat.

**This is a rehearsal.** It doesn’t replace the assessment, where another person asks follow-up questions about something you didn’t prepare, or the people who review the project: two peers and whoever maintains the path. A list you mark yourself can be generous. What it tells you is whether you’re ready to ask for the oral.

**Challenges also count towards passing the stage.** A challenge is a problem without steps or hints, which shows whether you’ve mastered a unit. The plan has three, as well as the project, the live practice and the oral, which uses part of one of those challenges. None have been published yet: nobody can pass the stage yet. You can still prepare the rehearsal and the project.

### On your virtual machine (separate, about 30 minutes)

**This section wasn’t run on Debian 13 with nginx and systemd.** If your output is different, yours counts: write it down. It’s closer to the assessment, which is on a virtual machine without a connection.

1. Check that the server works and **keep a copy of the list outside**: case 7 overwrites it. Switch the machine off, take a snapshot, a state you can go back to, and disconnect the network cable in its settings.
2. Switch it on. If there’s a `rotura.txt` left over from the rehearsal in the folder, delete it first. Run `sudo ./romper.sh / 8080`. With `/`, it refuses if it isn’t on a virtual machine or if it’s in a container. If your server uses other paths, change the three variables in the middle (`datos`, `sitio` and `activos`) and the texts with `/srv/ferreteria`, and first run `bash -n romper.sh`, which checks that it’s written properly.
3. Do the rehearsal with `sudo ./3-servicio.sh 8080` and `curl`, without the imitator. You also have `sudo nginx -t`, `ss -ltn` and `/var/log/nginx/error.log`.
4. If it hasn’t worked out after 30 minutes, write down how far you got. To go back, the snapshot. Then connect the cable again.

**To pick up again:** keep your five lines, the marked list and the number.

## 5. Ready to publish (30 min)

1. **Choose what goes in.** Make the list of your project’s files: the scripts, the sheet, a `README.md` that says what it is and where to start, and the verification report. Everything else stays out.
2. **Copy them to a new, empty folder**, for example `~/publicar`. Don’t copy the whole working folder or its `.git`.
3. **Write the report.** One row per result, with reading 3’s four columns. Include the rows still to be run as well. If you had help, add what you asked for, what you rejected and why, and how you checked what you accepted.
4. **Search for your data.** Save this script outside `~/publicar` and give it `chmod u+x`:

   ```bash
   #!/bin/bash
   # revisar-antes.sh: searches a folder for what’s better not published. It only reads.
   # Usage: revisar-antes.sh CARPETA [PALABRA...]   (folder, then words: your names, your computer’s, your account)
   # Exits with 1 if it found something to look at, 0 if it found nothing, 2 if it couldn’t go through it all.
   if [ "$#" -lt 1 ] || [ ! -d "$1" ]; then
     echo "Uso: $0 CARPETA [PALABRA...]" >&2
     exit 2
   fi
   carpeta="${1%/}/"
   shift
   hallazgos=0
   # buscar WHAT PATTERN: shows the file and line of each match
   buscar() {
     salida="$(grep -rnIiE -e "$2" "$carpeta")"
     codigo=$?
     if [ "$codigo" -gt 1 ]; then
       echo "$0: no pude leer todo. No tomes esto como revisado." >&2
       exit 2
     fi
     if [ "$codigo" -eq 0 ]; then
       echo "== $1"
       echo "$salida"
       hallazgos=1
     fi
   }
   buscar "claves" 'PRIVATE KEY|passw|contraseña|clave|token|secret|api_?key'
   buscar "correos" '[a-z0-9._%+-]+@[a-z0-9-]+\.[a-z]'
   buscar "direcciones de red" '([0-9]{1,3}\.){3}[0-9]{1,3}'
   buscar "carpetas personales" '/(home|Users)/[a-z]'
   for palabra in "$@"; do
     [ -n "$palabra" ] && buscar "palabra: $palabra" "$palabra"
   done
   if [ "$hallazgos" -eq 0 ]; then
     echo "no encontré nada con estos patrones"
   fi
   exit "$hallazgos"
   ```

   Before running it, write down what it’s going to find. Then: `./revisar-antes.sh ~/publicar "$(hostname)" "$(id -un)" YOUR-SURNAME`. Look at each line and decide: it comes out, it gets replaced or it stays. `127.0.0.1` will appear and it stays.
5. **Test the searcher.** Add on purpose a file with `192.168.77.5` and one with a made-up postal address. Which one does it find? Delete both.
6. **Read every file, all of it.** The script looks at what’s inside text files. It doesn’t look at file names or images. Write down something the script couldn’t find.
7. If you’re going to use git, look at which name and email address it signs with, using `git config user.name` and `git config user.email`: they stay in every version and are public. Decide whether you want them to be those.

**Publishing it is another step, and it’s yours.** Do it when the list has nothing left to decide.

**To pick up again:** keep the list of files, the report and what you decided about each finding.

> **Source:** [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), by Remzi and Andrea Arpaci-Dusseau, §39.16: it has no open license, so it’s only linked to. That `systemd-detect-virt` exits with 0 on a virtual machine, with `--vm`, and in a container, with `--container`, from [systemd-detect-virt(1)](https://manpages.debian.org/trixie/systemd/systemd-detect-virt.1.en.html); `free`’s columns, from [free(1)](https://manpages.debian.org/trixie/procps/free.1.en.html). What the assessment asks for, from the stage’s plan. The cases, the scripts and the outputs are our own.
