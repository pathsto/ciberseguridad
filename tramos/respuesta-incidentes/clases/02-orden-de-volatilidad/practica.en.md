---
original: 37fc2e665229
---
# Before switching off the schedule computer

The practice adds up to 175 minutes in seven parts. You can stop at the end of parts 1, 2, 6 or 7. **Do parts 3 to 6 in one go:** the scene lives on a machine that is switched on, and they take about 105 minutes.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab's README, the manuals and the linked pages. It is for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and note it down:

- **With a virtual machine:** one of your own, with Debian 13. This is the better one. Don't use a work machine or one that someone else uses: it gets restarted at the end.
- **With saved output:** if you can't use a virtual machine, you work with the lab's example run. It is real output, from an isolated space on Ubuntu 26.04 that was closed and opened again. It isn't a full restart; the README says what changes.

For both you need Python 3.9 or later on your computer. **If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

## The case

**Fictional case.** At Radio Comunitaria Totoral, the computer `grilla` (schedule) builds the schedule. It is used by Iván Sosa, who looks after the systems, and by `asistente-programacion`, an AI agent. Iván found a program running that nobody recognises. Marta Quiroga, who runs the radio, wants to switch it off now. She asks you to say first what is lost, and to collect what is needed.

Your virtual machine plays the part of `grilla`. Your computer is the outside place where everything is stored.

## 1. Two guides (25 min)

1. In [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), read §§2.1 and 2.2, on pages 4 and 5.
2. In NIST's [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), read the beginning of §5.2.1, on page 5-5, and §5.2.1.3, on pages 5-7 and 5-8. These are the numbers printed at the foot.
3. Answer in your own words and copy the short sentence you rely on:
   - On which line does the RFC put the process list? What else is on that line?
   - Why does NIST put connections before memory?
   - Which two things in §2.2 will you have to be careful about when collecting?
   - Why does NIST ask you to decide fast, and what does it recommend having written beforehand?

If a page doesn't open, go on with the other one and note which was missing.

**To pick up later:** save the answers.

## 2. Getting to know the machine before anything happens (25 min)

1. Get the lab on **your computer**, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/02-orden-de-volatilidad
   python3 --version
   python3 guardar.py preparar en
   ```

   `preparar en` creates `trabajo/` (work), where everything you collect is kept, with the messages in English. On Windows, the command may be `py` instead of `python3`; we haven't tested it there.
2. **With a virtual machine**, get the way in over SSH ready. The README explains it step by step, in “Reaching the virtual machine”. Then try it, with your account on the virtual machine in place of `USUARIO` (user):

   ```sh
   ssh -p 2222 USUARIO@127.0.0.1 hostname
   ```

   `127.0.0.1` is your own computer: VirtualBox passes whatever reaches its port 2222 to port 22 of the virtual machine. The name of the virtual machine should come out.
3. Tell the lab how to get there, and copy the scene to the virtual machine **without running it**:

   ```sh
   python3 guardar.py equipo ssh -p 2222 USUARIO@127.0.0.1
   scp -P 2222 escena.py USUARIO@127.0.0.1:
   ```

   `scp` copies a file over SSH. The colon at the end means “in my home folder”.
4. Log in to the virtual machine with `ssh -p 2222 USUARIO@127.0.0.1` and run there:

   ```sh
   findmnt -T /tmp
   ls -d /var/log/journal
   cat /etc/tmpfiles.d/tmp.conf
   ```

   - `findmnt -T` says what a folder is stored on. If `FSTYPE` says `tmpfs`, it lives in memory. If several lines come out, the last one counts.
   - If `/var/log/journal` exists, the log is stored on disk. That is so if nobody changed the journal's configuration.
   - The third may answer that the file doesn't exist. If it exists and says `D /tmp`, `/tmp` is emptied on start-up.

   **With saved output:** on that machine, `findmnt` said `tmpfs` and the journal folder exists. The third file wasn't looked at.
5. Note the three answers, and leave with `exit`. In a real incident you won't have time to find out.

**To pick up later:** save the answers. The virtual machine can be left switched off.

## 3. Predicting without looking (15 min)

1. **With a virtual machine**, switch it on, log in and set up the scene:

   ```sh
   python3 escena.py empezar en
   ```

   It is harmless. It leaves five traces:

   | Trace | What it is |
   | --- | --- |
   | `conexion` (connection) | A connection of the machine with itself, between two ports of `127.0.0.1` |
   | `proceso` (process) | `copia-sleep`, a copy of `sleep`, the program that waits without doing anything. It will wait for a day |
   | `programa` (program) | The file that process started from. It was deleted while running |
   | `nota` (note) | `/tmp/totoral-nota.txt` |
   | `registro` (system log) | A message in the journal, with the tag `totoral` |

   **Don't look for them yet.** Leave with `exit`.
2. On your computer, open `trabajo/tabla.csv` with a text editor. Complete each line:
   - `donde_vive` (where it lives): memory or disk, and what tells you;
   - `sobrevive` (survives): `yes` or `no`. It is whether it can be read with ordinary commands **after a normal restart**;
   - `motivo` (reason): why, in one sentence. If it has a comma, it goes in double quotes;
   - `quedo` (was left): leave it empty until part 6.
3. Check that it is complete. It doesn't tell you whether you were right:

   ```sh
   python3 revisar.py tabla
   ```

**To pick up later:** go on with part 4. If you have to switch off, delete the scene with `python3 escena.py terminar` and set it up again when you come back.

## 4. Collecting, with six commands at most (35 min)

These are the candidates, in alphabetical order. **They all run on `grilla`.**

| Command | What it shows |
| --- | --- |
| `cat /proc/PID/exe` | The program of the process with that PID |
| `cat /tmp/totoral-nota.txt` | The note |
| `date -u +%FT%TZ` | The machine's time, in UTC |
| `find ~ -type f -exec sha256sum {} +` | The hash of every file in your home folder |
| `journalctl -t totoral --utc -o short-iso --no-pager` | The journal messages with that tag |
| `ss -tnp` | The open TCP connections: `-t`, TCP only; `-n`, with numbers; `-p`, which process they belong to |
| `TZ=UTC0 ps -eo pid,ppid,user,lstart,args` | All the processes: their PID, that of whoever started them, the account, when they began and with what command |

1. **Write your order** on paper, with the reason for each place. There are seven and you can use six: which one do you leave out, and why? You can also use other commands you know.
2. **With a virtual machine**, run the first one with `guardar.py`. It takes the moment (`antes`, before), a name for the file and the command in double quotes. For example:

   ```sh
   python3 guardar.py antes procesos.txt "TZ=UTC0 ps -eo pid,ppid,user,lstart,args"
   ```

   It goes in over SSH, runs the command and saves the output in `trabajo/antes/`, on your computer. It notes your computer's time, the hash and the command in `trabajo/antes/recoleccion.csv`. The first use also saves a copy of your table, to compare later.
3. Go on with the others, in your order. For the program you need the PID: look for it in what you have already saved. That file is a program: call it `programa` and **don't run it**. A recovered program is studied, not tried out.

   If a command fails, it is noted and doesn't count towards the six. Ask for it again with another file name.
4. Bring the scene's notebook. It isn't an incident tool: it is what `escena.py` noted at the start, so that you can be corrected. Don't open it.

   ```sh
   python3 guardar.py antes cuaderno
   ```

   **With saved output**, instead of steps 2 to 4: run `python3 guardar.py ejemplo` and open the files in `trabajo/antes/`, except `cuaderno.json`. The program isn't there: its hash was saved, in `programa-hash.txt`. Compare the order in `recoleccion.csv` with yours.
5. **Predict** what the checker will say, and check:

   ```sh
   python3 revisar.py antes
   ```

   It compares the hash of your copy with the one the scene saved before deleting the program. It looks for the other four traces in what you collected. About the order it asks for one thing only: that the log, if it survives, doesn't go before the connection, the process or the program. If something went wrong, the README says how to start again.

**To pick up later:** go on with part 5, without switching off.

## 5. What you added (25 min)

Here the commands no longer count. **With saved output**, the results of steps 2, 3 and 5 are in `ejemplo/agregado.txt`; skip step 4.

1. In what you saved about processes and connections, mark the lines that are there **because you looked**. How do you recognise them?
2. Look at the note's dates. `stat` shows data about a file: here, first the last read and then the last write.

   ```sh
   ssh -p 2222 USUARIO@127.0.0.1 "TZ=UTC0 stat -c '%x  %y' /tmp/totoral-nota.txt"
   ```

   Look for the time of the first one in `recoleccion.csv`. Who read the note? If you saved the machine's time, use it to see whether its clock and yours agree.
3. **Predict** what happens to the first date if you read the note again. Read it with `ssh -p 2222 USUARIO@127.0.0.1 "cat /tmp/totoral-nota.txt"` and repeat step 2.
4. Log in to the virtual machine and run `tail -n 5 ~/.bash_history`, which shows the last things saved in the history. Is `python3 escena.py empezar en` there? Are the commands you sent with `guardar.py` there?
5. Look at the hash of the original `sleep`, with `ssh -p 2222 USUARIO@127.0.0.1 "sha256sum /usr/bin/sleep"`. It isn't that of your copy: `escena.py` added a random line at the end, so that each copy is different. **If you didn't know that**, what could you say about that program knowing only that the hashes are different?
6. Write on paper or in a file three log entries, with the nine columns from the third reading: the decision to collect before switching off, the action of saving the program, and something still to be found out. The types are `decision`, `accion` and `pregunta` (question). The first two take a reason. Use the times in `recoleccion.csv`.

**To pick up later:** save what you marked and the three entries. Go on with part 6.

## 6. Restarting and seeing what was left (30 min)

1. Read your table again. Would you change any prediction? Note it separately: the earlier copy is no longer touched.
2. **With a virtual machine**, log in and restart it with `sudo systemctl reboot`. If your account can't use `sudo`, use the ACPI shutdown option in the VirtualBox menu, which asks it to switch itself off properly, and switch it on again. **Don't cut it off abruptly:** that is another test, with another result. Wait for it to come back.
3. Look for the five traces. There is no maximum:

   ```sh
   python3 guardar.py despues conexiones.txt "ss -tnp"
   python3 guardar.py despues procesos.txt "TZ=UTC0 ps -eo pid,ppid,user,lstart,args"
   python3 guardar.py despues carpeta.txt "ls -la ~/totoral-escena"
   python3 guardar.py despues nota.txt "cat /tmp/totoral-nota.txt"
   python3 guardar.py despues registro.txt "journalctl -t totoral --utc -o short-iso --no-pager"
   python3 guardar.py despues cuaderno
   ```

   `despues` means after, and `~/totoral-escena` is the folder where the program was before it was deleted. Don't use the earlier PID: after a restart, that number may belong to another process.

   **With saved output:** the same files are already in `trabajo/despues/`.
4. Read each file and complete `quedo` in `trabajo/tabla.csv`, with `yes` or `no`. A command failing isn't enough to write `no`: read **why** it failed.
5. Check:

   ```sh
   python3 revisar.py despues
   ```

   `FAIL` has to be fixed. `look` marks a prediction different from what happened: it isn't a mistake in the work. Write what explains it.
6. Answer:
   - If `copia-sleep` had ended on its own while you were looking, which other two traces would have gone with it?
   - Write three things nobody will be able to find out any more because memory wasn't copied.
7. **With a virtual machine**, delete the scene: log in and run `python3 escena.py terminar`.

**To pick up later:** save `trabajo/` and your answers.

## 7. Eight minutes (20 min)

On paper and with **no help**. Fictional case.

A rowing club books its boats with a rented server. At 14:52 UTC, Delfina sees on that server a program that nobody recognises, and its file is no longer there. The provider is going to restart it at 15:00 and can't postpone it. Afterwards, the server starts again on its own.

The club has a data sheet for the server, checked last month:

- `/tmp` is on the disk. On start-up, it is emptied.
- The journal is configured to be stored only in memory.
- The booking application has its own log. Each line is copied straight away to another computer.

This is what Delfina could collect. One thing at a time:

| | What | Minutes |
| --- | --- | --- |
| A | A full copy of the disk | 40 |
| B | The journal messages | 2 |
| C | A file in `/tmp` created by that program | 1 |
| D | The booking application's log | 3 |
| E | The process list | 1 |
| F | The deleted program, which is still running | 2 |
| G | The list of connections | 1 |

1. What does she collect, and in what order? Write a reason for each thing that goes in and for each one that is left out.
2. What did the data sheet change in your decision? Name something that goes in thanks to it and something that can wait thanks to it.
3. At 15:10, the server has already started and everything looks normal. Write two things that what was collected does **not** let you state.

**To pick up later:** save the three answers before opening the solution.
