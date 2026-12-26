---
original: 831dbbd5a513
---

# Cases to check yourself in Computer Architecture and Operating Systems

Two cases, each with its variant. All of them are **fictional** and none comes from the classes: they mix what you saw from class 1 to class 16. No case says which class applies. Choosing it is part of the work.

**They are solved on paper.** The outputs are **prepared**: we wrote them for the case, from the documentation, and they do not come from a machine we ran. You do not need to open a terminal. The commands with `sudo` belong to a virtual machine in the case: read them, do not run them on your computer.

## How to use them

1. **Answer.** Pick a case (A or B) and answer it **without notes, without searching and without help**: in writing, out loud while recording yourself, or explaining it to another person. Keep what you answered, including your calculations. Allow 35 to 45 minutes to answer and about 15 to check; it is an estimate, not a limit.
2. **Write down your confidence.** Before comparing, give each question a number from 1 (very little) to 5 (a lot).
3. **Compare and tick.** In “To compare”, first read only the new fact for question 5. Stop there and write down whether you were right, why, and what that fact does not show. Then read the rest and tick the [checklist](lista.md) with your sentence or your calculation next to each box.
4. **Another day, the variant.** Without looking at your earlier answers, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. The symptom is similar and the cause is not: don't expect the same answer.

If a criterion stays at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed.

Each case has five questions, one per criterion of the checklist. Whatever you need that was not covered in the classes is explained in the case. File names, commands and program messages stay in Spanish, as in the classes.

---

## Case A · The flying club's weather station

A flying club has a virtual machine with Debian. A program of its own, `barometro` (barometer), runs under the account `aire`. It reads the pressure when it starts and then every 5 minutes. On each reading it opens `/run/sensor/ultima.txt`, which another program rewrites with the latest value, reads it and adds a line to its log, `/var/log/barometro.log`. It opens that log only once, when it starts, and begins it from scratch.

Today is Friday 6 November, it is 9:05, and there have been no pressures since last night. It had already happened before:

| `barometro` started | First reading with an error |
|---|---|
| Thursday 29/10, 10:00 | Sunday 1/11, 23:00 |
| Monday 2/11, 8:00 | Thursday 5/11, 21:00 |

On Monday someone restarted the program and it worked again. Nobody looked for the cause. Today, before touching anything, Noa gathers this. In the log, `vie` is Friday, `jue` is Thursday, `presion` is pressure and `no pude abrir la medicion` means “I couldn't open the measurement”:

```
$ sudo tail -n 1 /var/log/barometro.log
vie 09:00 ERROR: no pude abrir la medicion
$ sudo grep -m 1 -B 1 ERROR /var/log/barometro.log
jue 20:55 presion 1012.1
jue 21:00 ERROR: no pude abrir la medicion
$ ls -l /run/sensor/ultima.txt
-rw-r--r-- 1 root root 7 Nov  6 09:00 /run/sensor/ultima.txt
$ sudo -u aire cat /run/sensor/ultima.txt
1013.2
$ df -h /var/log
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        20G  6.2G   13G  33% /
$ ps -C barometro -o pid,user,nlwp,stat,rss,args
    PID USER     NLWP STAT   RSS COMMAND
    911 aire        1 S     3120 /opt/barometro/barometro
```

Then Noa looks inside the process. `/proc/911/fd` has one entry for each open descriptor of process 911. In `limits`, the cap that applies is the first number. `strace -p` attaches to a process that is already running.

```
$ sudo ls /proc/911/fd | wc -l
1024
$ sudo ls -l /proc/911/fd | tail -n 3
lr-x------ 1 aire aire 64 Nov  6 09:02 997 -> /run/sensor/ultima.txt
lr-x------ 1 aire aire 64 Nov  6 09:02 998 -> /run/sensor/ultima.txt
lr-x------ 1 aire aire 64 Nov  6 09:02 999 -> /run/sensor/ultima.txt
$ sudo grep 'open files' /proc/911/limits
Max open files            1024                 524288               files
$ sudo strace -p 911 -e trace=openat,read,write,close
strace: Process 911 attached
openat(AT_FDCWD, "/run/sensor/ultima.txt", O_RDONLY) = -1 EMFILE (Too many open files)
write(3, "vie 09:05 ERROR: no pude abrir l"..., 43) = 43
```

Around the table at the flying club, they propose:

- Beto: “It's a permission: `chmod 666` on the measurement and that's it.”
- Carmen: “Restart it every night, that gets it working.”
- Dami: “Raise the cap on open files to 4096.”
- Eli: “The machine is short of memory.”

The code of `barometro` was written by a member of the club, who can change it.

1. **Read the evidence.** Which error does the program get, who gives it and on which request? Choose three outputs and say what each one rules out or shows. Separate what can be seen from what you deduce.
2. **Separate the causes.** The log says “I couldn't open”. Compare at least two causes that would give that message. Which of the tests above gives a different result depending on which one it is, and what would it give with each? Say which one is left standing and check it with a calculation: why does it fail 85 hours after starting?
3. **Repair.** What has to change so that it does not come back? What would you do today to recover the service? Say what each proposal around the table achieves and what it does not. Say too what you would save before touching anything.
4. **Explain the mechanism.** At 9:02, `cat` opens the measurement with the account `aire`, and `barometro`, with the same account, cannot. Why? And why does restarting it “cure” it?
5. **Predict and check.** They choose Dami's idea: they raise the cap to 4096 and restart `barometro` on Friday at 10:00, without changing the code. Before reading “To compare”, write down how many entries there will be in `/proc/PID/fd` on Saturday at 10:02, when it will fail again and where you get each number from.

### To compare (A)

**New fact, also prepared.** On Saturday at 10:02:

```
$ sudo ls /proc/1207/fd | wc -l
293
```

On Sunday at 12:00 the member installs a version that closes the measurement after reading it. On Monday at 12:02, the same command, with the new PID, gives `4`. Were you right? Explain the match or the difference, and what this fact does not show. **Write it down before reading on.**

- **Read the evidence.** The kernel answers `EMFILE` to the `openat` of the measurement: the process reached its cap on descriptors. The message in the log is written by `barometro`, which hides that detail. What each output adds: `ls -l` and the `cat` with the account `aire` show that the file is there and that this account can read it; `df` and the `write` that returns 43, that the log can be written; `ps`, that it is a single process, with one thread and little memory; `/proc/911/fd`, that there are 1024 descriptors, and the ones we see lead to the same file. That it is full can be seen. That it does not close them is deduced: the trace of a failed reading never gets to a `close`. Classes 7, 9 and 16.
- **Separate the causes.** The same message would come from a missing permission, a file that is not there, and a process or a machine out of descriptors. The `cat` with the same account separates them: with a missing permission or file, it would fail too. The name of the error confirms it: it would be `EACCES` or `ENOENT`, and if the cap reached were the whole machine's, `ENFILE`. The calculation: 1024 − 4 (0, 1, 2 and the log) = 1020 readings that fit. The first is at the start, so the 1021st comes 1020 × 5 = 5100 minutes later: **85 hours**, as in both periods of the table. A permission does not expire every 85 hours. It is also valid to say that the only difference between `cat` and `barometro` is the process, if you then use the 1024. Classes 7, 9 and 16.
- **Repair.** Change the code so that it closes the file after each reading, also when the reading fails. It is just as valid to open it once and go back to the beginning each time round, because the other program rewrites the same file. Today: save these outputs **and a copy of `/var/log/barometro.log`**, and only then restart, which recovers the service. Without the copy, the pressures since Monday are lost, because the program begins its log from scratch. Beto's idea does not address anything, and lets any account change the measurement. Carmen's **works** as long as fewer than 85 hours go by between restarts, and it can be a reasonable stopgap if the log, which is emptied each time, is copied before each restart; the defect remains, and if a few nights are skipped it comes back. Dami's postpones the failure, and it needs a restart too: before it, the copy of the log. Eli's has no support: the process uses about 3 MB and the error is not about memory. Classes 7, 14 and 16.
- **Explain the mechanism.** The cap belongs to **each process**, not to the account. `cat` is another process, with its own, almost empty, table of descriptors. `barometro` piled up one per reading and has no room left. When a process ends, the kernel closes all its descriptors: the new one starts with four. That is why restarting wipes out the symptom and the evidence too, including the log. Classes 4, 7 and 16.
- **Predict and check.** Between Friday at 10:00 and Saturday at 10:00 there are 289 readings, counting the first: 288 intervals plus one. With the 4 from the start, **293**. Now 4096 − 4 = 4092 readings fit; the next one comes 4092 × 5 = 20,460 minutes later, 14 days and 5 hours: **Friday 20/11 at 15:00**. If you gave 292 because you counted intervals and not readings, the reasoning is right and the calculation gets corrected. The figure was a risky one: another rate would have refuted it. Monday's `4` supports the claim that the new version closes the file. It does not show that it also closes it when the reading fails, and the missing pressures do not come back. A `5` would have been consistent too, if someone looked right during a reading. Classes 7, 15 and 16.

---

## Case A2 · Variant (another day)

A beekeeping group weighs a hive to know when nectar is coming in. The scale is connected by USB to a virtual machine with Debian. A script runs all day under the account `colmenas` (hives), which cannot use `sudo`:

```bash
#!/bin/bash
# rueda.sh: weighs the hive every 10 minutes
while true; do
  ./pesar >> pesos.txt &
  sleep 600
done
```

The `&` launches `pesar` (weigh) and goes on to the line below without waiting for it. `pesar` is a compiled program with two threads. A thread is a task that runs inside a process; every process has at least one. `pesar` opens the scale at `/dev/ttyUSB0`, waits for it to send a weight, writes it with the time and ends. It has always taken one second.

Today is Thursday 12 November, it is 14:05, and the last weight is from 6:10. The machine was not restarted. When the account has 200 threads in total, the kernel does not let it create any more. An administrator, who does have `sudo`, gathers this (`jue` is Thursday):

```
$ tail -n 1 pesos.txt
jue 06:10 41.8
$ df -h . | tail -n 1
/dev/sda1        20G  7.1G   12G  38% /
$ pgrep -u colmenas -c pesar
47
$ ps -u colmenas -o pid,ppid,nlwp,stat,lstart,args | grep -E 'rueda|pesar' | head -n 4
    640     598    1 S    Wed Nov 11 18:00:02 2026 /bin/bash ./rueda.sh
   2210     640    2 Sl   Thu Nov 12 06:20:02 2026 ./pesar
   2231     640    2 Sl   Thu Nov 12 06:30:02 2026 ./pesar
   2252     640    2 Sl   Thu Nov 12 06:40:02 2026 ./pesar
$ ps -u colmenas -L --no-headers | wc -l
100
$ free -m
               total        used        free      shared  buff/cache   available
Mem:            1967         431         702           4         980        1535
$ sudo strace -p 2210
strace: Process 2210 attached
read(3, 
$ sudo ls -l /proc/2210/fd/3
lrwx------ 1 colmenas colmenas 64 Nov 12 14:04 /proc/2210/fd/3 -> /dev/ttyUSB0
```

`NLWP` is how many threads the process has, and `ps -L` writes one line for each thread, not for each process. The `read` line stayed like that, unfinished, for the two minutes the administrator watched. In the group they propose:

- Fabi: “Kill `rueda.sh` and launch it again, that cleans everything up.”
- Gael: “It has already reached the account's cap. Have it raised to 1000.”
- Hebe: “So many programs have eaten up the memory.”
- Iris: “Stop `rueda.sh`, close the `pesar` processes that are left and launch it again.”

1. **Read the evidence.** What is process 2210 doing? What do the 47, the 100 and the `NLWP` column tell you? Separate what can be seen from what you deduce.
2. **Separate the causes.** There are no new weights. Compare at least two causes: `rueda.sh` stopped launching, `pesar` does not manage to write, `pesar` is waiting for something that does not come, the account reached the cap. Which one is left standing? Which output separates it from the others, and what would it show if the cause were a different one?
3. **Repair.** In what order would you work today? What would you change in `rueda.sh` so that, if the scale goes quiet again, processes do not pile up? Say what each proposal achieves and what it does not. Say too what you would save before touching anything.
4. **Explain the mechanism.** Why are there 47 `pesar` and not one? Why did the same script not pile them up until yesterday?
5. **Predict and check.** At 14:06 they do what Fabi said: they kill only process 640 and launch `rueda.sh` again. They do not touch the scale. Before reading “To compare”, write down what `ps` will show at 14:07: how many `pesar`, who the parent of each one is, whether there will be a new weight and why.

### To compare (A2)

**New fact, also prepared.** At 14:07. The first command counts the `pesar` processes by their PPID:

```
$ ps -u colmenas -o ppid= -o comm= | grep pesar | sort | uniq -c
     47       1 pesar
      1    4873 pesar
$ tail -n 1 pesos.txt
jue 06:10 41.8
```

At 14:10 they stop `rueda.sh`, close all 48 and try by hand. `timeout 60` cuts a program off if it has not finished in 60 seconds, and in that case exits with 124 (`salida` is the exit code):

```
$ timeout 60 ./pesar; echo "salida: $?"
salida: 124
```

Someone unplugs the scale and plugs it in again, and they repeat:

```
$ timeout 60 ./pesar; echo "salida: $?"
jue 14:26 42.3
salida: 0
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it down before reading on.**

- **Read the evidence.** 2210 is blocked in a `read` on descriptor 3, which is the scale: it asked for data and nothing came. There are 47 different processes, each with two threads: 94 threads. The account's other 6 belong to the rest (`rueda.sh`, its `sleep`, the session). `strace` was used on only one; that the other 46 are waiting for the same thing is deduced from their being asleep and launched by the same script. Classes 4, 5 and 7.
- **Separate the causes.** `rueda.sh` is still launching: from 6:20 to 14:00, every 10 minutes, there are 47 rounds, and there are 47. The disk has room, and the trace shows that `pesar` is in `read`; if it could not write, there would be a `write` with an error. The cap is 200 threads and there are 100: it was not reached. That leaves waiting for the scale, and the trace separates it, together with `/proc/2210/fd/3`. It is also valid to separate first by the number of processes: if `rueda.sh` were not launching, it would not grow. What the outputs do **not** say is why the scale is quiet: the cable, the power or the scale itself. Classes 4, 5, 7 and 16.
- **Repair.** A reasonable order: save the outputs and a copy of `pesos.txt`, stop `rueda.sh`, look at the list of `pesar` processes and close them (the account can: they are its own), check the scale, try `pesar` once by hand and only then launch again. In the script, make sure a round cannot be left waiting for ever: remove the `&` and use `timeout 60 ./pesar >> pesos.txt`, and give a warning if it does not exit with 0. It is also valid not to launch another one if the previous one is still there; that stops them piling up, even if that one stays stuck. Removing only the `&` leaves a single process waiting and no warning. Fabi's idea cleans nothing up (question 5). Gael's is not needed today and brings no weights: it would only give more time before the cap. Hebe is contradicted by the 1535 MB available. Iris's really does clean up, and is part of the fix; on its own, with the scale quiet, they pile up again one by one. Classes 4, 11, 14 and 16.
- **Explain the mechanism.** Because of the `&`, `rueda.sh` does not wait for `pesar` to end: it launches another one 10 minutes later, whether or not it has finished. Until yesterday each one lasted a second and no two ever overlapped. When the scale went quiet, each `pesar` was left blocked and went on existing. A blocked process uses hardly any CPU, which is why the machine does not feel slow; it does take up room in the account. If this went on, 97 `pesar` fit (6 + 97 × 2 = 200), and the 22:30 round would have no room. This last calculation was not asked for. Classes 4, 5 and 6.
- **Predict and check.** **48 `pesar`**: the 47 from before and the one the new `rueda.sh` launches as soon as it starts. Killing the parent does not kill the children. The 47 go to another parent, here PID 1; if you said “process 1 adopts them, or another one that does that job”, that is valid too. And there is no new weight, because the scale is still quiet. The 124 shows that `pesar` did not finish in 60 seconds, and the 0 afterwards, that this time a weight came. They do not show what failed in the scale or that it will not happen again: unplugging may have fixed a contact, restarted the scale or both. The morning's weights cannot be recovered. Classes 6, 11 and 16.

---

## Case B · The aquarium's sign

An aquarium shows the day's schedule on a screen in the lobby. The page is served by a container, on a virtual machine with Debian and Docker Engine:

```
docker run -d --name cartel --user 1200:1200 \
  -p 127.0.0.1:8085:8000 \
  -v /srv/acuario/horarios.txt:/datos/horarios.txt:ro \
  cartel:2.1
```

Whoever wrote the program says it reads `/datos/horarios.txt` on every request. Until yesterday the file was corrected by hand, opening it and saving it in the same place, and the screen changed straight away. Since today a script is used that prepares the new version alongside and puts it in place in a single step, so that nobody reads half a file:

```bash
#!/bin/bash
# cambiar.sh FILE: publishes the day's schedule
cd /srv/acuario || exit 1
cp "$1" nuevo.tmp || exit 1
chmod 644 nuevo.tmp || exit 1
mv nuevo.tmp horarios.txt || exit 1
echo "publicado"
```

It is Saturday and the screen shows Friday's schedule. Joaco gathers this. `docker exec` runs a program inside the container. In `stat`, `%i` is the inode, `%h` the number of links and `%a` the permissions. In the texts, `viernes` is Friday, `sabado` is Saturday, `pinguinos` are penguins, `publicado` means “published” and `salida` is the exit code:

```
$ ./cambiar.sh sabado.txt; echo "salida: $?"
publicado
salida: 0
$ cat /srv/acuario/horarios.txt
sabado pinguinos 16 h
$ curl -s http://127.0.0.1:8085/
viernes pinguinos 11 h
$ docker exec cartel cat /datos/horarios.txt
viernes pinguinos 11 h
$ stat -c '%i %h %a %n' /srv/acuario/horarios.txt
262410 1 644 /srv/acuario/horarios.txt
$ docker exec cartel stat -c '%i %h %a %n' /datos/horarios.txt
262377 0 644 /datos/horarios.txt
```

The team proposes:

- Kari: “The container runs with account 1200 and can't read. `chmod 777`.”
- Lalo: “Take out the `:ro`, that's why it isn't updating.”
- Mica: “`docker restart cartel` after each change.”
- Nico: “In the script, instead of `mv`, write inside the one that's there: `cat nuevo.tmp > horarios.txt`.”
- Oli: “Mount a folder, not the single file.”

1. **Read the evidence.** Which file does each one read: the `cat` outside, the one inside and the page? Which two facts tell you? Separate what can be seen from what you deduce.
2. **Separate the causes.** The page shows something old. It may be that the program kept the data in memory when it started, that the script did not publish, or that inside and outside are not looking at the same file. Which one is left standing? Which output separates those causes, and what would it show with each?
3. **Repair.** What would you change so that tomorrow's schedule appears by itself? Say what each proposal achieves and what it does not, and whether any of them helps you get by today. Say too what you would save before touching anything.
4. **Explain the mechanism.** What did `mv` do with the name and with the inodes? Why could a correction made by hand, in the same place, be seen inside?
5. **Predict and check.** They move what gets published to `/srv/acuario/publico`, change the script so that it works there and recreate the container with `-v /srv/acuario/publico:/datos:ro`. Then they run `./cambiar.sh domingo.txt` (Sunday) **without restarting anything**. Before reading “To compare”, write down what the page will show and how the inodes inside and outside will relate to each other. Say why.

### To compare (B)

**New fact, also prepared.** After `./cambiar.sh domingo.txt` (`pulpos` are octopuses):

```
$ curl -s http://127.0.0.1:8085/
domingo pulpos 15 h
$ stat -c '%i %h %n' /srv/acuario/publico/horarios.txt
262455 1 /srv/acuario/publico/horarios.txt
$ docker exec cartel stat -c '%i %h %n' /datos/horarios.txt
262455 1 /datos/horarios.txt
```

Were you right? Explain the match or the difference, and what this fact does not show. **Write it down before reading on.**

- **Read the evidence.** Outside, the name leads to inode 262410, with Saturday's schedule. Inside, `/datos/horarios.txt` leads to 262377, with Friday's. They are two different files, and the number and the content say so. 262377 has **0 links**: no name in the folder leads to it any more, and it still exists because the mount is using it. That the page reads the one inside is deduced from its giving the same text and from what the program's author says. Classes 8 and 10.
- **Separate the causes.** The `cat` outside rules out that the script did not publish: it would give Friday. The `docker exec … cat` separates the other two: it is a new program, which kept nothing in memory, and it reads Friday too. If the problem were the program's memory, that `cat` would have given Saturday. So the old data is in the file seen from inside. The inodes finish showing it. It is not proved that the program does not **also** keep something; that is known only once the file inside changes. Classes 8, 10, 13 and 16.
- **Repair.** Before touching anything: save these outputs, a copy of `cambiar.sh` and the `docker run` it was launched with, because recreating the container means removing it. Oli's idea: with the folder mounted, inside, the name is looked up in that folder every time, and the new file is found. A folder with only what gets published is best, and the container has to be recreated, because a mount cannot be changed while it is running. Mica's **works for today**, because on starting, the file that has the name at that moment is mounted again; it is also valid as a lasting fix if the restart goes inside the script and the interruption is acceptable. Nico's, on its own, is not enough today: outside, the name already leads to another inode. With a restart first, it works from then on, and what `mv` was for is lost: someone may read the file half written. Kari's does not address the cause: it is `644` and can be read inside. Nor does Lalo's: `:ro` stops the container from writing, not from seeing changes made outside. Classes 8, 9, 10 and 14.
- **Explain the mechanism.** `mv` did not touch Friday's bytes: it made the name `horarios.txt` lead to the new inode. The mount of a single file stayed tied to the inode that was there at the start, not to the name. Correcting by hand in the same place changed the bytes of **that** inode, and it could be seen from both sides. Some editors save with a new file and a change of name: with one of those, the fault would have appeared earlier. Classes 8 and 10.
- **Predict and check.** The page shows Sunday, and inside and outside give **the same inode**, with 1 link. The number itself cannot be predicted; that they match can, and it could have turned out wrong. Since the page changed without a restart, now we do know that the program does not hold on to the data from the start. It does not show that the sign will come back if the machine is restarted: launched like that, without `--restart`, Docker does not start it on its own. Nor that the schedule is written correctly. Classes 8, 10, 13 and 16.

---

## Case B2 · Variant (another day)

A newspaper library publishes the list of the newspapers it digitizes. There is one folder per month, and `actual` (current) is a symbolic link to the current month's folder. The page is served by a container, on a virtual machine with Debian and Docker Engine, which has been running since Monday 5 October:

```
docker run -d --name visor \
  -p 127.0.0.1:8086:8000 \
  -v /srv/hemeroteca/actual:/datos:ro \
  visor:1.4
```

The program reads `/datos/lista.txt` on every request. During October, every change to the list was seen straight away, also when it was replaced with `mv`. On Monday 2 November the monthly script ran, which does this and ends well:

```
ln -sfn /srv/hemeroteca/2026-11 /srv/hemeroteca/actual
```

It is Tuesday 3 and the page still shows October. Pao gathers this. In `stat`, `%i` is the inode and `%h` the number of links. In the texts, `octubre` is October, `noviembre` is November and `diarios` are newspapers:

```
$ ls -l /srv/hemeroteca
total 8
drwxr-xr-x 2 root root 4096 Oct 30 17:40 2026-10
drwxr-xr-x 2 root root 4096 Nov  2 09:15 2026-11
lrwxrwxrwx 1 root root   23 Nov  2 08:00 actual -> /srv/hemeroteca/2026-11
$ cat /srv/hemeroteca/actual/lista.txt
noviembre 212 diarios
$ curl -s http://127.0.0.1:8086/
octubre 340 diarios
$ docker exec visor cat /datos/lista.txt
octubre 340 diarios
$ stat -c '%i %h %n' /srv/hemeroteca/2026-10/lista.txt /srv/hemeroteca/2026-11/lista.txt
393301 1 /srv/hemeroteca/2026-10/lista.txt
393388 1 /srv/hemeroteca/2026-11/lista.txt
$ docker exec visor stat -c '%i %h %n' /datos/lista.txt
393301 1 /datos/lista.txt
```

At the library they propose:

- Quimey: “You have to mount the folder, not a file.”
- Rena: “Restart the container on the first working day of each month.”
- Santi: “Delete `2026-10`, then it has no choice but to read November.”
- Tati: “Mount the whole of `/srv/hemeroteca` and have the program read `/datos/actual/lista.txt`.”

1. **Read the evidence.** Which folder is seen inside the container? Which fact proves it? What does it tell you that this file has 1 link and not 0? Separate what can be seen from what you deduce.
2. **Separate the causes.** Compare at least two causes: the link was left wrong, the program keeps the data in memory, the list was replaced with `mv`, the container was left with the old folder. Which one is left standing? Which fact rules out the others, and what would be seen if they were true?
3. **Repair.** What would you do today and what would you change for December? Say what each proposal achieves and what it does not. Say too what you would save before touching anything.
4. **Explain the mechanism.** When was the `actual` link followed to set up the mount? Why could changes to the list be seen in October, while the change to the link cannot?
5. **Predict and check.** They do what Tati said: they recreate the container with `-v /srv/hemeroteca:/datos:ro` and tell the program to read `/datos/actual/lista.txt`. They do not touch the link. Before reading “To compare”, write down what `docker exec visor cat /datos/actual/lista.txt` will give and what `cat /srv/hemeroteca/actual/lista.txt` will give outside. Say why.

### To compare (B2)

**New fact, also prepared.** With the container recreated and the link untouched:

```
$ docker exec visor cat /datos/actual/lista.txt
cat: /datos/actual/lista.txt: No such file or directory
$ cat /srv/hemeroteca/actual/lista.txt
noviembre 212 diarios
```

Then they change only the link, without restarting the container:

```
$ cd /srv/hemeroteca && ln -sfn 2026-11 actual
$ docker exec visor cat /datos/actual/lista.txt
noviembre 212 diarios
```

Were you right? Explain the match or the difference, and what this fact does not show. **Write it down before reading on.**

- **Read the evidence.** Inside, `2026-10` is seen: the inode of `/datos/lista.txt`, 393301, is that of `2026-10/lista.txt`, and the content matches. Its having 1 link says that its name is still in October's folder: nobody replaced it or deleted it. That the mount has been on that folder since the start is deduced from that and from the date it was launched. Classes 8 and 10.
- **Separate the causes.** The link is fine: `ls -l` and the `cat` outside lead to November. It is not the program's memory: `docker exec … cat` is another program and it reads October too, when with that problem it would have given November; besides, in October changes were seen. It is not an `mv` of the list: the file inside keeps its name, and with a folder mounted that change would have been seen. That leaves the mount on the previous folder, and the inodes separate it. Classes 8, 10 and 16.
- **Repair.** Before touching anything: save these outputs, above all the inodes seen inside, which change on a restart, and the `docker run` it was launched with. Today: `docker restart visor` sets up the mount again and follows the link again. This last point comes from reading Docker's code, in version 28.5.1; we did not run it. For December there are at least two valid fixes. One: have the monthly script restart the container after changing the link and check the page; it is Rena's idea without depending on someone remembering. Another: Tati's **with a relative link**, which needs no restart and in exchange leaves every month in the container's view. Quimey's is already done: what is mounted is a folder. Santi's destroys October's newspapers, and the container would not move on to November: it would be left looking at an empty folder. Classes 8, 10, 14 and 16.
- **Explain the mechanism.** The link was followed **once**, when the container started. The mount stayed on the folder it reached, `2026-10`, and not on the name `actual`. In October the changes happened inside that folder: the name `lista.txt` is looked up there on every request, which is why even an `mv` was seen. Changing the link, by contrast, is a change in the folder above, which the container does not look at again. Classes 8 and 10.
- **Predict and check.** Inside it gives `No such file or directory`, and outside, November. The link stores the text `/srv/hemeroteca/2026-11`, a path that starts at the root, and the root inside is a different one: there is no `/srv/hemeroteca` there. With `2026-11`, relative, it is looked up next to the link itself, and works on both sides. If you predicted that it would work because “now everything is mounted”, look at which path the link stores. The second fact shows that November is seen. It does not yet show that December's change will work by itself: it is best to try it beforehand, with a test month and looking at the page, not only at `cat`. Classes 8, 10 and 16.
