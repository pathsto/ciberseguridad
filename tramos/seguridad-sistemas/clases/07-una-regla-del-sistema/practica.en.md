---
original: acdda9500407
---
# A profile for the report program

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the note “To pick up again” says what to save. If you do it in two sittings, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab’s README and the linked pages. It is for looking up how something is written, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it does not.

**Choose a route** and write it down:

- **With a virtual machine:** one of your own, with Debian 13 and an account that can use `sudo`. You do everything. Don’t use a work machine or one that someone else uses. A container won’t do: the profile is loaded into the kernel.
- **With saved outputs:** you write the same profiles and the same predictions, and where it says “run” you read the file named there, in the `ejemplo` folder. They are real outputs from this lab. Next to each result write “read”, not “ran”.

Don’t open the saved outputs before writing your prediction.

**If something fails** and the instructions don’t anticipate it, don’t go on to the next step. Write down the command and the message, and look at “If something fails” in the README. At any moment, `sudo bash caso.sh borrar` removes what the lab created and you can start again.

## 1. Read and prepare (30 min)

1. Read [The Debian Administrator’s Handbook, §14.4](https://debian-handbook.info/browse/en-US/stable/sect.apparmor.html). In §14.4.3 look at the idea and the explanations at the end, not at every `aa-genprof` screen: here you will write the profile by hand. Write down:
   - what decides which profile applies, and what does not;
   - what each mode does;
   - why it says the program has to be used in all the ways it is really used.

   The edition is for Debian 11: it talks about `/var/log/syslog`. In this practice you will read the kernel log with another command.
2. If you have a virtual machine, take a snapshot of it (a copy of its state, so you can go back). Then install what is missing and check that AppArmor is enabled; the second command has to show `Y`:

   ```sh
   sudo apt install apparmor python3
   cat /sys/module/apparmor/parameters/enabled
   ```

3. Get the lab inside the virtual machine and go into its folder. `tar` unpacks and `cd` changes folder:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/07-perfil-de-apparmor
   ```

   With saved outputs, download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) onto your computer, open that same folder and create another one inside it called `trabajo`.
4. Read `caso.sh` before running it: it will run as root. Then:

   ```sh
   sudo bash caso.sh crear
   ```

   **Don’t open `resumen.py` yet.** In part 3 we will ask you to.
5. Fictional case. A bird ringing station has a program, `/opt/anillado/resumen.py`, that `cron` starts every night as root. In the same data folder is `nidos/ubicaciones.csv`, with the nest locations of a threatened species: it must not leave that folder. Run the program and three reads:

   ```sh
   sudo /opt/anillado/resumen.py
   cat /srv/anillado/informes/resumen.txt
   cat /srv/anillado/nidos/ubicaciones.csv
   sudo cat /srv/anillado/nidos/ubicaciones.csv
   ```

   Why do the last two fail or work? With saved outputs: `ejemplo/sin-perfil.txt`; `nidos` is `drwx------ root root`.

   The program answers in Spanish: `nidos: 3 ubicaciones leídas` means it read 3 nest locations, and `nidos: no se pudo leer` means it could not read them. In `check.sh`, `BIEN` is right and `REVISAR` is something to look at.

**To pick up again:** save your notes and the program’s output without a profile.

## 2. The first profile, in complain (30 min)

This is all that whoever installed the program left in writing:

> `resumen.py` is in Python. It reads the field sheets, which are the `.csv` files in `/srv/anillado/planillas`, and writes the report in `/srv/anillado/informes/resumen.txt`.

1. With that, write `trabajo/anillado-resumen` by hand, with a text editor such as `nano`. The profile’s name has to be `anillado-resumen`: the scripts look for it that way. Start with these lines, complete the rules and close the brace:

   ```text
   abi <abi/4.0>,
   include <tunables/global>

   profile anillado-resumen /opt/anillado/resumen.py flags=(complain) {
     include <abstractions/base>
     include <abstractions/python>

     /opt/anillado/resumen.py r,
   ```

   The last rule is there because Python has to read the program it is going to run. The `include` lines take no comma; the rules do.
2. Next to each of your rules, write which sentence of the note justifies it.
3. Install it, load it and look at the state:

   ```sh
   sudo install -m 644 trabajo/anillado-resumen /etc/apparmor.d/anillado-resumen
   sudo apparmor_parser -r /etc/apparmor.d/anillado-resumen
   sudo aa-status --show=profiles --filter.profiles='^anillado-resumen$'
   ```

   `install -m 644` copies the file with those permissions. `apparmor_parser` shows nothing if it went well; if there is an error, it says at which line it noticed. `--filter.profiles` leaves only yours: without the options, `aa-status` shows them all. With saved outputs: `ejemplo/estado-complain.txt`.
4. Predict: is the program going to work? Which paths will appear in the log?

**To pick up again:** save your profile under the name `trabajo/perfil-1`, and your predictions.

## 3. Reading the log, in rounds (35 min)

1. Run the first round. `registro.sh` waits six seconds, runs the program and shows only the new lines from your profile. It is what you would see with `sudo dmesg`, without the date or the process number:

   ```sh
   sudo bash registro.sh
   ```

   With saved outputs: `ejemplo/registro-1.txt`. It is the round of a profile that only had `/srv/anillado/planillas/*.csv r,` and `/srv/anillado/informes/resumen.txt w,`. If yours is different, use that one from here on.
2. Make a table with one row per **path**, not per line: path, `operation`, `denied_mask`, whether the task needs it, and the smallest rule that is enough.
3. How many lines came out? Can you be sure they are all there?
4. Now you can open `resumen.py`. For each path in your table find the line that uses it and what it does with it. One is not needed for the report: how do you know? Don’t add it.
5. Add the rules you decided on, load again and run another round. Repeat until only the path you are not going to allow is left. In each round write down what appeared that was not there before. With saved outputs: `ejemplo/registro-2.txt` and `ejemplo/registro-3.txt`.
6. There is one path where **writing is not enough**. Which is it, which letter is missing and what is the program doing at that moment?
7. Predict what the probe answers with the profile in complain. It is another program, run with your same profile, that tries twelve things: the README says which. Then run:

   ```sh
   sudo bash sonda.sh | tee trabajo/sonda-complain.txt
   ```

   `tee` shows the output and also saves it. With saved outputs: `ejemplo/sonda-complain.txt`. What is your profile protecting you from now?

**To pick up again:** save `trabajo/` and the table of paths. An installed profile is loaded by itself when the virtual machine starts.

## 4. Enforce: test both sides (30 min)

1. Predict the program’s output in enforce, line by line. Is it going to stop when it cannot read the nests? Look for the answer in `resumen.py`.
2. Take out `flags=(complain)`, load, look at the state and run `sudo bash registro.sh` again. With saved outputs: `ejemplo/estado-enforce.txt` and `ejemplo/registro-enforce.txt`.
3. The comparison this class is about. One after the other:

   ```sh
   sudo cat /srv/anillado/nidos/ubicaciones.csv
   sudo /opt/anillado/resumen.py
   ```

   Both run as root. What changes?
4. Run the probe and compare it with the earlier one. `diff` shows the lines that differ:

   ```sh
   sudo bash sonda.sh | tee trabajo/sonda-enforce.txt
   diff trabajo/sonda-complain.txt trabajo/sonda-enforce.txt
   ```

   With saved outputs: `ejemplo/sonda-enforce.txt`. None of your rules names `/etc/shadow` or the network: why do they fail? And `leer-usr-lib`, which you did not name either, is still `sí` (yes): where does it come from?
5. What if the owner’s permission changes? Predict whether the program reads the nests after the first two commands. Try it and leave everything as it was with the last two:

   ```sh
   sudo chmod 755 /srv/anillado/nidos
   sudo chmod 644 /srv/anillado/nidos/ubicaciones.csv
   sudo /opt/anillado/resumen.py
   sudo chmod 600 /srv/anillado/nidos/ubicaciones.csv
   sudo chmod 700 /srv/anillado/nidos
   ```

   With saved outputs: `ejemplo/chmod.txt`.
6. Write down what you expect and run `sudo bash check.sh`. With saved outputs, `bash check.sh archivo`, if you have Python 3: it reads your file, without loading it. Without `bash`: `python3 revisar.py archivo trabajo/anillado-resumen`.

**To pick up again:** save your final profile and the two probes.

## 5. Four ways of starting it (20 min)

1. Create a copy and a symbolic link, which is a name that points to another file:

   ```sh
   sudo cp /opt/anillado/resumen.py /opt/anillado/copia.py
   sudo ln -s /opt/anillado/resumen.py /opt/anillado/atajo.py
   ```

2. Fill in the second column before running anything:

   | Command | Is it going to read the nests? | What happened |
   | --- | --- | --- |
   | `sudo /opt/anillado/resumen.py` | | |
   | `sudo /opt/anillado/atajo.py` | | |
   | `sudo /opt/anillado/copia.py` | | |
   | `sudo python3 -I /opt/anillado/resumen.py` | | |

   `-I` is the same option the program uses in its first line: Python ignores the settings of whoever runs it.
3. Run all four. With saved outputs: `ejemplo/formas.txt`.
4. Write in two sentences why the profile did not follow the copy, and what the two ways that were left outside have in common.
5. Someone proposes changing the profile’s path to `/opt/anillado/*.py`. What does it fix? Which copy would be left outside all the same? Who can make that copy?
6. How does the `cron` command have to be written for the profile to hold?
7. Copy `trabajo` out of the virtual machine and clean up with `sudo bash caso.sh borrar`.

**To pick up again:** save the table and your answers.

## 6. The map library (25 min)

**No help.** On paper. Fictional case. A map library digitises maps. The program `miniaturas` reads the `.tif` files and leaves a small image of each one in `.png`. It runs with the account `mapoteca`, which is not root.

**A.** The profile, in enforce:

```text
abi <abi/4.0>,
include <tunables/global>

profile miniaturas /opt/mapoteca/miniaturas {
  include <abstractions/base>

  /opt/mapoteca/miniaturas mr,
  /srv/mapoteca/originales/ r,
  /srv/mapoteca/originales/*.tif r,
  /srv/mapoteca/miniaturas/*.png w,
}
```

The `m` lets the program be loaded into memory to be executed: it needs it because it is a compiled program and not a script.

**B.** The permissions. The accounts `mapoteca` and `delia` share no group. Anyone can enter the folders that are not listed:

```text
drwxr-xr-x mapoteca mapoteca  /srv/mapoteca/miniaturas
drwxr-xr-x mapoteca mapoteca  /srv/mapoteca/miniaturas/siglo-xix
-rw-r--r-- root     root      /srv/mapoteca/originales/puerto.tif
-rw------- delia    delia     /srv/mapoteca/originales/prestado.tif
-rw-r--r-- root     root      /srv/mapoteca/donantes.csv
```

**C.** Last night’s three errors:

```text
miniaturas: failed to open '/srv/mapoteca/miniaturas/siglo-xix/muelle.png': Permission denied
miniaturas: failed to open '/srv/mapoteca/originales/prestado.tif': Permission denied
miniaturas: failed to open '/srv/mapoteca/donantes.csv': Permission denied
```

**D.** The only thing there is from this profile in the log:

```text
apparmor="DENIED" operation="mknod" class="file" profile="miniaturas" name="/srv/mapoteca/miniaturas/siglo-xix/muelle.png" comm="miniaturas" requested_mask="c" denied_mask="c"
apparmor="DENIED" operation="open" class="file" profile="miniaturas" name="/srv/mapoteca/donantes.csv" comm="miniaturas" requested_mask="r" denied_mask="r"
```

**E.** A note: “`siglo-xix` is new: the thumbnails of the maps from that period, the 19th century, go there. `prestado.tif` belongs to Delia”. `donantes.csv` is the list of who donated maps.

Someone wrote this report:

1. “All three failures are AppArmor’s: the message is the same.”
2. “With `/srv/mapoteca/** rw,` all three are fixed.”
3. “With the rule `/srv/mapoteca/miniaturas/siglo-xix/*.png w,` it will be possible to create `muelle.png`, without touching any permission.”
4. “The log asks to read `donantes.csv`: that rule is missing.”
5. “Let Delia run it with her account. That way it reads `prestado.tif`, the profile still limits her and all the thumbnails come out.”

Hand in:

- a verdict on each point, with the fact that supports or contradicts it;
- who stopped each of the three failures: the owner or the profile;
- what you would change, whom you would ask and what you would not add;
- two tests after the change: one that has to work and one that has to fail;
- what cannot be known with these facts.

**To pick up again:** save your verdict before opening the solution.

## Where the outputs come from

The ones in the `ejemplo` folder and those in part 6 were given by this lab on 23 December 2026, in a container with Debian 13, Python 3.13.5 and AppArmor 4.1.0. The kernel was that of the machine running it, an Ubuntu, version 7.0: on your Debian the number of lines each file leaves may change. In part 6, a program that copies files took the place of `miniaturas`; we removed the accounts from the log lines. `estado-complain.txt` and `estado-enforce.txt` leave out the machine’s total number of profiles.
