---
original: 75b9c6dc2aaf
---
# A report on the test server

**Help allowed: documentation** in parts 1 to 4: the class texts, `man bash`, `man stat`, `man find` or the same pages on the web. It’s for looking up how to write something, not for getting the script done for you. In part 5, **no help**: what you did in the earlier parts and what you saw in the class. Everything is free and needs no account: Bash, `stat` and `find` already come with Debian, and the texts are open on the web.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t. The scripts and outputs from parts 2 to 5 go into the track’s server log: keep them.

The scripts in this practice **only read**. None of them changes permissions, owners or contents of `/srv/ferreteria`. The only thing that changes something is what you prepare by hand, with `sudo`, in part 5.

## 1. What the texts say (20 min)

1. **Before opening anything**, write from memory what `$0`, `$1`, `$#` and `$?` hold inside a script, and what exit status a script that doesn’t end with `exit` leaves.
2. Open [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), from The Missing Semester, and read the “Shell Scripting” section. Write down in your own words what each special variable on the list is and what the example script does with each file it receives. What does that script modify?
3. In [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html) (or `man bash` in the virtual machine), look up in “EXIT STATUS” which statuses Bash gives when it doesn’t find a program and when it finds it but can’t execute it, and in the description of `exit`, what status it leaves without a number. In “Pathname Expansion,” look up what happens to a pattern that matches no name.
4. Compare with your answer to step 1: mark what held up, what changed and with which sentence from which text.

**To pick up again:** keep your earlier answer and your notes together, each with the section it comes from.

## 2. The script by hand (35 min)

Start the Debian virtual machine from class 3. You’ll use the `/srv/ferreteria` tree and the accounts from class 9. If they’re gone, create them again with steps 1 and 2 of part 2 of the class 9 practice. You need `sudo`. If your account can’t use it, don’t do the whole practice as root: `su -` changes the account and also the home folder (`~` becomes `/root`), and what the practice calls “your account” would stop being yours. Work with your account and open a separate root terminal with `su -` only for what needs `sudo`: there, drop the `sudo` at the front, change `sudo -u tomas <command>` to `runuser -u tomas -- <command>` and write full paths (`/home/<your-account>/scripts/...`) instead of `~`.

Before starting, check accounts and groups with `id`, `id marta`, `id tomas` and `id lucia`. Marta and Tomás have to be in `ferreteria`; Lucía and your account, not. If in class 9 or 10 some account ended up with an extra group, write it down: it changes the predictions in parts 2 to 4.

1. Create a working folder, `mkdir ~/scripts`, and write `estado.sh` there **by hand**, with an editor (`nano ~/scripts/estado.sh`), in the first version from reading 1: the `#!/bin/bash`, the comment, `carpeta="$1"`, the `echo` and the `stat`. Don’t copy and paste it: writing it is part of the practice.
2. **Before running it**, write down what you expect from `ls -l ~/scripts/estado.sh`, from `~/scripts/estado.sh /srv/ferreteria` and from `bash ~/scripts/estado.sh /srv/ferreteria`, with their exit status (`echo $?` after each one). Run them and compare.
3. Give the owner the `x` with `chmod u+x ~/scripts/estado.sh` and run it again with the path alone. Explain the difference from step 2 with what you saw in class 9.
4. Run it without `sudo` and with `sudo`. **Beforehand**, write down which lines you expect in each case: with your account, can you see what’s inside `/srv/ferreteria`, which is 751? Explain each error line that appears with the permissions of `/srv/ferreteria` and the class your account gets.
5. Create a folder with a space in its name to test the quotes, in your home folder and not in `/srv`: `mkdir -p ~/prueba-estado/"precios viejos"` and `touch ~/prueba-estado/"precios viejos"/lista.txt`. Make a copy of the script without quotes (`cp ~/scripts/estado.sh ~/scripts/sin-comillas.sh` and remove the quotes around `"$1"` and `"$carpeta"`). Write down what you expect from each one with `~/prueba-estado/"precios viejos"` as the argument. In the version without quotes, count beforehand how many operands `stat` will receive: the line uses `$carpeta` twice, and each one is split at the space. Run them, check your count with `bash -x ~/scripts/sin-comillas.sh ~/prueba-estado/"precios viejos"`, which shows the `stat` line already expanded, and explain which folder each one showed.

**To pick up again:** keep the script, the predictions and the outputs with their statuses.

## 3. Arguments and exit statuses (35 min)

1. Turn `estado.sh` into the second version from reading 2: the two checks, the messages with `>&2`, `resultado=$?` and `exit "$resultado"`. Write it yourself, without looking at the reading except to check at the end.
2. **The table, before testing.** Make a table with these cases and, for each one, what you expect on the screen, what you expect in `informe.txt` and which exit status:
   - no argument;
   - two arguments, `/srv/ferreteria /srv`;
   - a file, `/srv/ferreteria/stock.txt`;
   - a path that doesn’t exist, `/srv/ferretería`, with an accent;
   - `~/prueba-estado/"precios viejos"`;
   - an empty folder: `mkdir ~/prueba-estado/vacia`;
   - `/srv/ferreteria/pedidos`, with your account and without `sudo`.

   Each case is run like this: `~/scripts/estado.sh <arguments> > informe.txt; echo "salida: $?"; cat informe.txt`.
3. Check each row. In the row for the empty folder and in the one for `pedidos`, explain where the `*` in the error message comes from and why the status isn’t 0. Look up in “Pathname Expansion” in `man bash` what the `nullglob` option does and decide whether you would use it in this script, with a reason.
4. For `pedidos`, compare the script’s message with that of `stat /srv/ferreteria/pedidos/prueba.txt` (if you created another name in class 9, use that one). Does the script tell you whether `pedidos` is empty? Which test would tell you?
5. Write a line that runs the report and, only if it goes wrong, writes “revisar el informe” (“check the report”), without `if`. Test it with a case that goes well and one that goes wrong.

**To pick up again:** keep the table with predictions and results, and the version of the script you made it with.

## 4. Who runs it (35 min)

1. Write `legibles.sh` as in reading 3, but with the two argument checks from `estado.sh`, and with the account in the header. Give it `chmod u+x`.
2. **The table, before testing.** Make a table with one row for each name in `/srv/ferreteria` and one column for each way of running the script: with your account, with `sudo`, with `sudo -u marta`, with `sudo -u tomas` and with `sudo -u lucia`. Write in each cell what you expect the script to say, or the error if you expect it not to get to run.
3. First try `sudo -u tomas ~/scripts/legibles.sh /srv/ferreteria`. If it gives “Permission denied,” look with `namei -l ~/scripts/legibles.sh` at the permissions of each component, the script included, and note which one stops Tomás and which letter is missing: he needs the `x` on every folder and the `r` and the `x` on the script. Check what `chmod u+x` gave and to whom. **Don’t change the permissions of your home folder or of the script.** Install a copy where every account can reach it, with the tool from class 9: `sudo install -o root -g root -m 755 ~/scripts/legibles.sh /usr/local/bin/legibles.sh`, and the same with `estado.sh`. Explain why, with owner root and 755, none of the three accounts can modify the copy.
4. Check each column of the table with the copy in `/usr/local/bin`. Mark each cell where your prediction failed and explain why, with the class that account gets on each component.
5. Compare the `sudo` column with the `sudo -u tomas` one. Look up in “Bypassing permission checks” of [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html) what explains the `sudo` column.
6. **What is open to everyone.** Write down what you expect this command to return with `sudo` and with `sudo -u lucia`, and its exit status in each case:

   ```sh
   find /srv/ferreteria -perm -o=w -exec stat -c '%A %a %U %G %n' {} +
   ```

   `-perm -o=w` picks what has the `w` for other accounts. Run it both ways. Does Lucía’s empty output prove that nothing is open? Look at the error message and the status.

**To pick up again:** keep the table, the two `find` outputs with their statuses and the `namei` output.

## 5. Today’s report (35 min)

Fictional case. While you were putting the scripts together, the nephew did two things on the test server “to make it more convenient.” Do them yourself now, by hand, on your virtual machine. First, check that neither destination exists, not even as a link, broken or not: if either one already exists, stop and don’t run these commands, because they would change something you didn’t create.

```sh
sudo install -o marta -g ferreteria -m 644 /srv/ferreteria/sueldos.txt /srv/ferreteria/.sueldos.bak
sudo install -d -o marta -g ferreteria -m 777 "/srv/ferreteria/fotos de productos"
```

Marta asks you for today’s report on `/srv/ferreteria` with your scripts and a recommendation. **Before running anything**, write down what you expect each of your scripts to show and whether the report would warn Marta about what the nephew did. Then run whatever is needed, with the account you choose, and hand in:

- the report you would give Marta, with the output that backs each point and the account it was obtained with;
- what you would change in your scripts so that tomorrow’s report doesn’t depend on you knowing what happened today, and the test that shows the change works;
- what you would recommend Marta do with each thing you found (the scripts don’t change anything: decide it yourself and say who should do it);
- what you can’t know with your evidence.

When you’re done, undo by hand only what you created yourself in this part, checking first that it’s those two names: `sudo rm /srv/ferreteria/.sueldos.bak` and `sudo rmdir "/srv/ferreteria/fotos de productos"`.

**To pick up again:** keep your prediction, the outputs and the report before opening the solution.

> **Source:** [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), from The Missing Semester (MIT), is licensed CC BY-NC-SA 4.0: we only link to it. The man pages for Bash, `find` and `path_resolution` are only linked. The case and the instructions are our own.
