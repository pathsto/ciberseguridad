---
original: de1c2892eb65
---
# Three scripts and their order sheet

**Help allowed: documentation** in parts 1 to 4: the class texts, `man bash`, `man ln`, `man systemctl` and your change log from class 13. It’s for looking up how something is written, not for getting the finished script. In part 5, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Where to work.** Write down which one you chose:

- **Rehearsal:** any terminal with Bash, on Linux, on macOS or on Windows with [WSL](https://learn.microsoft.com/en-us/windows/wsl/install). Installing WSL needs administrator permissions; if you don’t have them, use the on-paper route. You don’t need a virtual machine, or nginx, or `sudo`. This covers all five parts, except the “On the server” section of part 4.
- **Rehearsal and server:** the same, inside the virtual machine from class 13. In the “On the server” section of part 4 you run the three scripts for real; it adds about 25 minutes.
- **On paper:** if you don’t have a terminal, you write the scripts, the predictions and the order sheet by hand. Where it says “run,” leave the prediction and compare it with the outputs in the solution. Write “predicted,” not “run.”

**If something fails, don’t go on to the next step.** Write down the command and the message. In the rehearsal you can always start over: you delete the folder and create it again.

**The rehearsal rule.** Everything outside the “On the server” section is run **without `sudo` and with `/tmp/ensayo`, never with `/`**, and `3-servicio.sh`, always with the doubles from part 3. That also holds if you work inside the virtual machine.

**The messages.** The scripts in this class write in Spanish; yours can write in English. These are the ones you’ll see: `Uso` (usage), `igual` (same), `cambiado` (changed), `quitado` (removed), `antes decía` (it used to say), `listo` (done), `salida` (exit code), `No cambié nada` (I changed nothing) and `el puerto va de 1 a 65535` (the port goes from 1 to 65535). `RAIZ` is the root and `PUERTO`, the port.

## 1. What changes and what doesn’t (20 min)

1. **Before opening anything**, write from memory what `$1`, `$2` and `$#` are worth if someone runs `./sitio.sh /tmp/ensayo 8080`, and if they run `./sitio.sh "" 8080`.
2. In [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), from The Missing Semester, read the beginning of “Shell Scripting,” up to the list of special variables. Find the `mcd` function. How does it receive the folder’s name? Why is it in double quotes? What happens if it’s called twice with the same name?
3. Go back to entry 3 in your change log from class 13, or to its version in reading 1. Classify each piece of data as a parameter, a fixed value, a requirement or a person’s decision: the port, the address `127.0.0.1`, the `precios` folder, `lista.txt`, the name `ferreteria`, the file’s permissions, nginx being installed and `default` being deactivated. Justify the two you hesitated over most.

**To pick up later:** save the classification.

## 2. The site’s script, rehearsed (65 min)

**The rehearsal folder.** Write these commands in a separate file, `preparar.txt`, because you’ll repeat them:

```sh
mkdir -p ~/montaje
mkdir -p /tmp/ensayo/srv/ferreteria/precios
mkdir -p /tmp/ensayo/etc/nginx/sites-available /tmp/ensayo/etc/nginx/sites-enabled
echo "martillo 9800" > /tmp/ensayo/srv/ferreteria/precios/lista.txt
echo "sitio de ejemplo" > /tmp/ensayo/etc/nginx/sites-available/default
ln -s /tmp/ensayo/etc/nginx/sites-available/default /tmp/ensayo/etc/nginx/sites-enabled/default
```

To start from scratch: `rm -r /tmp/ensayo`, with the path written in full, and the commands again. `/tmp` may be emptied when the machine reboots: only the rehearsal goes there. The scripts are kept in `~/montaje`.

1. **Write `~/montaje/2-sitio.sh`.** You can start from the fragments in the readings; you complete the rest. It has to do this:
   - it receives `RAIZ` and `PUERTO`; if they’re missing, if there are too many or if `RAIZ` doesn’t start with `/`, it shows the usage on standard error and exits with 2;
   - if the port isn’t a number from 1 to 65535, it also exits with 2. Hint: `[ "$puerto" -ge 1 ]` is false, with a message, if `puerto` is a word, but it accepts `" 8080"` and `"+8080"`. `[[ "$puerto" == *[!0-9]* ]]` is true if there’s anything that isn’t a digit;
   - **before changing anything**, it checks that `srv/ferreteria/precios`, `etc/nginx/sites-available` and `etc/nginx/sites-enabled` exist under the root and that there’s nothing else in the link’s place. Also, that the site’s file, if it’s already there, is an ordinary file and not a link, because writing to a link changes the file it leads to; and that `default`, if it’s in `sites-enabled`, is a link, because an ordinary file may hold something that isn’t anywhere else. If something isn’t right, it says what it is and exits with 1;
   - it leaves the site’s file with its four lines and 644 permissions, the link that activates it, and the `default` link deleted;
   - at each step it says whether it changed something or it was the same, and stops with 1 if a change fails;
   - it doesn’t call `nginx` or `systemctl`.

   Give it `chmod u+x` and check the syntax without running it: `bash -n ~/montaje/2-sitio.sh`.
2. **The table, before trying.** One row per case and three columns: what it says, what code it exits with and what changes in `/tmp/ensayo`. The cases go in this order, one right after the other:

   | Case | Command or preparation |
   | --- | --- |
   | a | `./2-sitio.sh /tmp/ensayo 8080`, with the rehearsal just created |
   | b | The same one, again |
   | c | `./2-sitio.sh /tmp/ensayo 9090` |
   | d | `./2-sitio.sh /tmp/ensayo` |
   | e | `./2-sitio.sh "$noexiste" 8080`, with a variable you didn’t define |
   | f | `./2-sitio.sh ensayo 8080`, standing in `/tmp` and calling the script with its full path |
   | g | `./2-sitio.sh /tmp/ensayo ocho` (“eight”), and then `./2-sitio.sh /tmp/ensayo " 8080"`, with a space |
   | h | `./2-sitio.sh /tmp/nada 8080` |
   | i | First, `chmod 666` on the site’s file. Then, `./2-sitio.sh /tmp/ensayo 9090` |
   | j | First, delete the `ferreteria` link and put an ordinary file with that name in its place. Then, `./2-sitio.sh /tmp/ensayo 8080` |
   | k | First, delete the file you put there in `j` and the site’s file. In the second one’s place, create a link to the list: `ln -s /tmp/ensayo/srv/ferreteria/precios/lista.txt /tmp/ensayo/etc/nginx/sites-available/ferreteria`. Then, `./2-sitio.sh /tmp/ensayo 8080` |
   | l | First, delete that link and create an ordinary file, `/tmp/ensayo/etc/nginx/sites-enabled/default`. Then, `./2-sitio.sh /tmp/ensayo 8080` |

   If your version doesn’t pass case `e` when you read it, **don’t run it** until you’ve corrected it.
3. **Check each row**, with `echo $?` after each one. Take one picture **after `a`** and another **after `b`**, and compare them, so you don’t depend on what the script says. The first one:

   ```sh
   cd /tmp/ensayo
   { find etc srv -type f -exec cksum {} + ; ls -lR etc srv ; } > /tmp/foto-a.txt
   ```

   The second one, the same, to `/tmp/foto-b.txt`. Then, `diff /tmp/foto-a.txt /tmp/foto-b.txt`. `cksum` gives a number calculated from the contents, like the SHA-256 hash in class 13, and `ls -lR` shows permissions, links and the time of each change, to the minute. If the only difference is a time, the script wrote the same thing again: the state you asked for is the same. If they come out the same, what the picture looks at matches; it doesn’t prove that nothing was rewritten.
4. In case `i`, compare what the script says with what it did. Does it tell whoever runs it? Decide whether you’d change that and how.

**To pick up later:** save the script, the table with predictions and results and the two pictures. After case `l`, delete `/tmp/ensayo` and create it again.

## 3. The service’s script, with doubles (35 min)

`3-servicio.sh` calls `nginx`, `systemctl` and `curl`. To test **its logic** without a server you use **doubles**: programs with the same name that do nothing except write how they were called and exit with the code you choose. With doubles you don’t need `sudo` and no service is touched. This one works for all three:

```bash
#!/bin/bash
# Doble: escribe con qué nombre y argumentos lo llamaron, y no hace nada más.
# Sale con 1 si su nombre es el que está en FALLA; si no, con 0.
echo "[$(basename "$0") $*]"
[ "$(basename "$0")" != "$FALLA" ]
```

It exits with 1 if its name is the one in `FALLA` (“failure”), and with 0 otherwise.

1. Create the folder `/tmp/dobles` and save three copies there, called `nginx`, `systemctl` and `curl`, with `chmod u+x`. Bash looks for a program in the folders of the `PATH` variable, in order: if yours goes first, it finds the doubles.
2. Write `~/montaje/3-servicio.sh`. It receives only `PUERTO`, checks it the same way as 2, and runs, stopping if something fails: `nginx -t`; `enable`, only if it wasn’t enabled; `reload-or-restart`, and this request:

   ```sh
   curl -fsS --retry 5 --retry-delay 1 --retry-connrefused -o /dev/null "http://127.0.0.1:$puerto/lista.txt"
   ```

   `-f` makes `curl` exit with a code other than 0 if the answer is an error, such as a 403 or a 404. `--retry` and `--retry-connrefused` keep trying for a few seconds, because nginx may take a moment to open the new port. If it fails, the script says so and exits with 1; if not, it writes `listo` with the address.
3. **Before running**, write down which lines in brackets you expect in each case, in order, and the exit code: with no failures, and with `FALLA` set to `nginx`, to `systemctl` and to `curl`. Check it like this:

   ```sh
   cd ~/montaje
   FALLA=nginx PATH="/tmp/dobles:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
   ```

   The two assignments in front apply only to that command.
4. With `FALLA=nginx`, did it get to call `systemctl`? Why does it matter? Write two things this test does **not** show about a real nginx. In this class, `3-servicio.sh` wasn’t run with nginx and systemd on Debian 13 either.

**To pick up later:** save the script and the four outputs.

## 4. The order and the expected result (35 min)

1. Write `~/montaje/1-paquetes.sh`: `apt-get update` and then `apt-get install -y --no-upgrade nginx curl`, each with its own stop. In [apt-get(8)](https://manpages.debian.org/trixie/apt/apt-get.8.en.html) look up what `-y` and `--no-upgrade` do. What could change on the second run, a month later, without `--no-upgrade`? Check it with `bash -n`: this script isn’t rehearsed, because it really installs. It’s only run in the “On the server” section. In this class it wasn’t run on Debian 13.
2. Write `~/montaje/ORDEN.md` with the six answers from reading 3. Under “What has to exist beforehand,” go over what the scripts use that none of them creates. Under “What you expect to see,” copy outputs you’ve observed and mark the ones you haven’t yet.
3. **Test the sheet, not your memory.** In `ORDEN.md`, write separately how to rehearse and how to run on the server. Delete `/tmp/ensayo` and follow only the rehearsal part: **without `sudo` and with `/tmp/ensayo`, never with `/`**. Every time you need something that isn’t written, add it. On paper: cover the scripts and follow the sheet line by line; write down every piece of data you had to remember.

**On the server**, if you have the virtual machine from class 13 (allow about 25 extra minutes; you can leave this for a later session). Here, and only here, you use `sudo` and `/`. **This section wasn’t run on Debian 13 with apt, nginx and systemd**: if your output is different, write it down.

The machine has to be as you left it: nginx running, enabled and with the site on 8080, or on the port you used. Optional: with the machine turned off, take a snapshot first. You need `sudo`; if your account can’t use it, open a separate root terminal with `su -`, go in with `cd /home/<your-account>/montaje` and drop the `sudo` in front. There `~` is `/root`: write the full paths.

4. **On top of what’s already done.** Take a picture with class 13’s five commands, in `~/registro/5-antes`. Write down what you expect each script to say. Then, from `~/montaje`: `sudo ./1-paquetes.sh`, `sudo ./2-sitio.sh / 8080` and `sudo ./3-servicio.sh 8080`. Take the picture `6-despues` and compare with `diff -r`. What would each difference prove?
5. **Doing it over.** Undo entry 3 by hand, as your change log says: delete the `ferreteria` link, create the `default` one again with `sudo ln -s /etc/nginx/sites-available/default /etc/nginx/sites-enabled/default`, run `sudo nginx -t` and `sudo systemctl reload nginx`, and delete `/etc/nginx/sites-available/ferreteria`. Until you run 2 and 3, port 80 is open on the virtual machine again, as in class 13: don’t set up port forwarding and don’t stop here. Check that 8080 no longer answers. Run 2 and 3, take the picture `7-rehecho` and compare it with `5-antes`.

**If something fails on the server:**

- **1:** solve apt’s error before going on.
- **2:** read which step it names. If it says `No cambié nada`, correct that; if not, correct the cause and run it again.
- **3:** if `nginx -t` gives an error, don’t reboot the machine: nginx carries on with what it had loaded. Correct what it points to and run again from the script that failed. If `curl` doesn’t get the list, look at `sudo tail /var/log/nginx/error.log` and `sudo ss -ltnp`, which shows which program has each port. If the service doesn’t start, `sudo journalctl -u nginx`.
- **To go back:** undo entry 3 as in step 5 and redo it by hand with your change log. If you can’t, restore the snapshot, with the scripts and the change log already copied outside.

**To pick up later:** save the three scripts and `ORDEN.md`, with a copy outside the virtual machine.

## 5. Iván’s script (25 min)

**No help.** Fictional case. Iván wrote a script to publish the opening hours of Nora’s medical office:

```bash
#!/bin/bash
# turnos.sh: deja listo el sitio de turnos. Se puede correr las veces que haga falta.
# Uso: turnos.sh RAIZ PUERTO
raiz="${1%/}"
puerto="$2"
sitio="$raiz/etc/nginx/sites-available/turnos"
mkdir -p "$raiz/srv/turnos/publico"
if ! grep -qs "listen 127.0.0.1:$puerto;" "$sitio"; then
  echo "server {
    listen 127.0.0.1:$puerto;
    root /srv/turnos/publico;
}" >> "$sitio"
fi
ln -sf "$sitio" "$raiz/etc/nginx/sites-enabled/turnos"
echo "listo: turnos en 127.0.0.1:$puerto"
```

The comment at the top says that it leaves the `turnos` site ready and can be run as many times as needed. `grep -qs` writes nothing: it exits with 0 if it finds the text. Iván sends this test, done in a rehearsal folder, and two sentences: “I ran it twice and the pictures come out the same. The plan now is to use 8082 instead of 8081: I run it with 8082 and that’s it.”

```text
$ ./turnos.sh /tmp/ensayo 8081; echo $?
listo: turnos en 127.0.0.1:8081
0
$ ./turnos.sh /tmp/ensayo 8081; echo $?
listo: turnos en 127.0.0.1:8081
0
$ diff /tmp/foto-1.txt /tmp/foto-2.txt; echo $?
0
```

Hand in, on paper first:

- a verdict: what Iván’s test proves and what it doesn’t;
- what will be left in the file when he runs it with 8082, and what consequence it would have on the server;
- two other problems in the script and what’s done well;
- the shortest test that would have shown each problem, and what you expect from each one;
- the corrected script.

If you have a terminal, run your tests in `/tmp/ensayo`, without `sudo`. Never call it without arguments: by reading it, explain why.

**To pick up later:** save your verdict before opening the solution.

> **Source:** [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), from The Missing Semester (MIT), is licensed CC BY-NC-SA 4.0: it’s only linked. `-f` and the `--retry` options, from [curl(1)](https://manpages.debian.org/trixie/curl/curl.1.en.html), which is only linked. The cases, the scripts, the doubles and the instructions are our own. Iván’s output comes from our own test, with Bash 5.2.37 and 3.2.57, in a rehearsal folder.
