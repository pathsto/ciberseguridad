---
original: 1b20703bcfc5
---
# A machine you can check again

The practice adds up to 200 minutes in six parts. You can stop at the end of any of them: “To pick up later” says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README, the manuals and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and note it down:

- **With a virtual machine:** one of your own, with Debian 13 and an account that can use `sudo`. Don’t use a machine from work or one someone else uses: the lab creates accounts, services and tasks, and then changes things at random.
- **With the snapshot file:** a file that holds what a real Debian 13 answered. The lab calls it `foto`, “photo”. Your script asks the photo instead of asking the machine. You write and run the same things on Linux or macOS, with Bash and Python 3. What you can’t do is repair with the real command: you write it down, and a program changes the photo.

**If something fails,** don’t go on to the next step. Note down the command and the message, and look at “If something fails” in the README.

**Don’t open** `cambios.py`, `revisar.py`, `armar.py`, `grabar.py`, `evidencia.sh`, `probar.py`, the `foto` folder or the solution: they have the answers.

The programs and their output are in Spanish. In the report, `igual` is “the same”, `DISTINTO` is “different”, `NO PUDE` is “I couldn’t”, `esperado` is “expected”, `observado` is “observed” and `nada` is “nothing”. The last lines count how many are the same, how many are different and how many areas weren’t checked. The seven areas are `cuentas` (accounts), `sudo`, `claves` (keys), `servicios` (services), `tareas` (scheduled tasks), `versiones` (versions) and `registros` (logs).

## 1. Read and set up the machine (25 min)

1. In [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), reread §§3.1 to 3.3. They’re pages 8 and 9. Answer:
   - What does whoever monitors a system gain when it has fewer pieces?
   - What does it say happens when someone gets through one of the barriers, and what is that good for?
2. In The Debian Administrator’s Handbook, reread [§14.3.4, “Detecting Changes”](https://debian-handbook.info/browse/en-US/stable/sect.supervision.html). The edition is for Debian 11. Answer:
   - `dpkg --verify` compares each file with a stored checksum. Where is it stored, and why is that a limit?
   - What does it suggest for AIDE’s database, and who does that protect against?
3. With a virtual machine, install whatever is missing. `apt update` downloads the list of available versions; your script is going to use it:

   ```sh
   sudo apt update
   sudo apt install python3 curl cron wget openssh-server
   ```

4. Get the lab and go into its folder. `tar` unpacks and `cd` changes folder:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/15-linea-de-base
   mkdir -p trabajo
   ```

   With the photo, if you don’t have `wget`, download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
5. Read `decisiones.en.md`: it’s what Calesitas Tornavira, a workshop that repairs merry-go-rounds, decided. That text is the only source for what’s expected.
6. With a virtual machine, read `taller.sh` before running it: it’s going to run as root. Then set up the machine and ask it for the agenda. `curl` makes a web request; `--retry` repeats it while the service finishes starting, so a warning may come out before the answer:

   ```sh
   sudo bash taller.sh crear
   curl -sS --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1:8045/
   ```

   Four lines with the town squares have to come out. Don’t look at anything else on the machine yet.

**To pick up later:** save your four answers.

## 2. Write what’s expected (30 min)

`decidido.json` (“decided”) is the baseline. It’s a **JSON** file: names and values in quotes, separated by a colon, with a comma between one line and the next, and none after the last. It already has the accounts, the sudo rules and the versions, and the tasks Debian installs.

1. Complete `claves`, `servicios`, `tareas` and `registros` with what `decisiones.en.md` says. **Don’t look at the machine to copy it.** The name of each row is in the comment of each function in `mirar.py`, where it says «Qué devuelve» (“What it returns”). For example:

   ```json
   "registros": {
     "Storage": "persistent"
   }
   ```

   There are 22 rows in all: 3 keys, 12 for services (six each), 4 tasks and 3 for logs.
2. This isn’t in the decisions because it’s systemd’s way of putting it:

   | Value | What it means |
   | --- | --- |
   | `UnitFileState` `enabled` | It starts by itself with the machine |
   | `UnitFileState` `static` | It can’t be enabled on its own: another unit starts it, such as a timer |
   | `ActiveState` `active`, `inactive` | It’s running, or waiting. A service that does one task and finishes ends up `inactive` |
   | `NeedDaemonReload` `no` | systemd has already read the latest version of the file |

   The backup runs at 2:30. Write the time the way the timer uses it: `*-*-* 02:30:00`, that is, every day at that time. The cron row is `0 6 * * 1 agenda /usr/bin/cp /srv/tornavira/agenda.csv /var/lib/copias-agenda/semana.csv`: at 6:00, on day 1 of the week, with the `agenda` account. The row that says whether `agenda` leaves something in the log takes `sí` (yes) or `no`.
3. Quotes inside a value are written `\"`. Selva’s key needs them: `"restrict,command=\"/usr/local/bin/ver-agenda\""`.
4. Alongside, in your notes, write **what’s left open** in each area. You’ll need it in part 5.
5. Check that the JSON is well written. This shows the file, or the line with the error:

   ```sh
   python3 -m json.tool decidido.json
   ```

**To pick up later:** save `decidido.json`.

## 3. Write the script that looks (55 min)

`mirar.py` (“look”) goes through seven areas. Three are worked out, one is half done and three you write yourself.

1. Run the script as it is, with `sudo python3 mirar.py`. With the photo: `python3 mirar.py --foto foto/equipo.json`. What does it say about the areas that are missing? Could it say “all fine”?
2. Read `sudo(e)`, which is worked out, and `comparar`. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `e.leer(ruta)` | The text of a file, or `None` if it doesn’t exist |
   | `e.listar(carpeta)` | A list with the names of its files |
   | `e.correr("systemctl", "show", …)` | What a command shows. Each word goes separately |
   | `renglones(texto)` | The lines, without comments or blank ones |
   | `texto.splitlines()` | Splits a text into lines |
   | `texto.split("=", 1)` | Splits at the first `=`: `"User=agenda"` gives `["User", "agenda"]` |
   | `nombre.endswith(".timer")` | Whether a text ends like that |
   | `" \| ".join(lista)` | Joins a list into a single text |
   | `f"{nombre} User"` | A text with the value of `nombre` inside |
   | `continue` | Moves on to the next turn of the loop |

   The first three warn with `NoPude` if they couldn’t look. **Don’t catch it** in your functions: if it comes up, it has to get as far as `comparar`.
3. Finish `claves`. Run `bash check.sh`: it tests your script with photos of a machine that has a single change each time, and says how many it saw in each area. It changes nothing. `bien` is “fine” and `REVISAR` is “review this”.
4. Write `servicios`. For each file ending in `.service`, ask for the properties and store one row per line.
5. Write `tareas`. It’s two things: the cron files, and the timers. Start with `/etc/crontab`, go on to the two folders and leave the `.timer` files for last.
6. Write `registros`. The configuration can be spread over several files and repeat a field: **the last one** counts. Go through every line and keep the last value of each.
7. Run `bash check.sh` after each function. At the end it has to say `BIEN` on the last line. If you’re stuck for more than 15 minutes on one, move on to the next and come back.

**To pick up later:** save `mirar.py` and `decidido.json`.

## 4. With permission, without it, and what was already there (15 min)

1. Predict which areas an ordinary account won’t be able to look at. Run the script **without** `sudo`:

   ```sh
   python3 mirar.py
   ```

   With the photo: `python3 mirar.py --foto foto/equipo.json --sin-sudo`. For each `NO PUDE`, write what was missing. What’s the last line of the report?
2. Now with full permission, and saving the report. `tee` shows the output and also writes it to a file:

   ```sh
   sudo python3 mirar.py | tee trabajo/informe-0.txt
   ```

   With the photo: `python3 mirar.py --foto foto/equipo.json | tee trabajo/informe-0.txt`.
3. On your machine there may be different rows that are **yours**: your account, `root`, a key you already used, another cron file. The case didn’t decide them, you do. `decidido.json` calls the account that administers the machine `estudiante`: put yours in that row and in `grupo sudo`. The others, if they’re the way you want them, add to `decidido.json` with your reason. For a cron file, `dpkg -S` and its path say which package brought it. In the photo there are none.
4. One difference is left that isn’t yours. Which decision does it break? The line with that key has a comment that gives a clue: look at it with `sudo python3 equipo.py leer /home/dardo/.ssh/authorized_keys`. With the photo, `python3 equipo.py --foto foto/equipo.json leer` and the same path. What would have happened if you’d copied the baseline from what was there?
5. Repair it. Open the file with `sudo nano /home/dardo/.ssh/authorized_keys`, delete **that line** and save with Ctrl+O, Enter and Ctrl+X. With the photo, write down what you’d delete and run `python3 cambiar.py --foto reparar claves`, which leaves the result in `trabajo/foto.json`.
6. Run everything again. From now on, with the photo always use `--foto trabajo/foto.json`. It has to say `Distintas: 0. Áreas sin comprobar: 0.`
7. Keep a copy of `mirar.py`, `equipo.py` and `decidido.json` outside the machine. Who does it protect you from? With a virtual machine, now take the **snapshot**: a copy of its state to go back to.

**To pick up later:** save the reports and note down the snapshot’s name.

## 5. Find what changed (40 min)

1. Make the changes. The program picks them at random, doesn’t say which and stores the answer separately. On the virtual machine it asks you to confirm by typing `es una copia` (“it’s a copy”):

   ```sh
   sudo python3 cambiar.py
   ```

   With the photo: `python3 cambiar.py --foto`.
2. Run your script and save the output in `trabajo/informe-1.txt`, with `tee` as before.
3. Create `trabajo/hallazgos.txt` (“findings”) with `nano`. For each difference, write: what changed, which decision it touches, whether it **breaks** it or falls within what was left open, and what you’re going to do. Two rows can come from the same change.
4. Before repairing, put them in order: which goes first, and why?
5. Repair them one at a time. The README has a table with the command for each area; `man` and its name show the manual. After each one, test **both sides**, where there are two. For example, for a sudo rule, that it no longer allows what’s surplus and still allows the restart: `sudo -l -U dardo` shows what it can do. For a service, that it answers `curl` and that the **process** uses the right account:

   ```sh
   ps -o user= -p "$(systemctl show agenda.service -p MainPID --value)"
   ```

   `systemctl show` gives the process number and `ps` shows which account it runs with. With the photo, write down the command and the test, and run `python3 cambiar.py --foto reparar` and the name of the area.
6. With whatever breaks nothing, decide: leave it and change that row in `decidido.json`, with the date and the reason in your notes, or change it back. With the photo, `reparar` changes back what your script saw in that area: if you’d rather leave the change, don’t run it.
7. Run everything again and save it in `trabajo/informe-2.txt`. It has to give zero differences.
8. **Only now**, ask for the answer with `sudo python3 cambiar.py respuesta`, or `python3 cambiar.py --foto respuesta`. In it, `Rompe la decisión` is “breaks decision” and `No rompe`, “doesn’t break”. Compare with your findings. Which change didn’t your script see? Was your report lying, or was it saying something else?
9. Repair that one too, the same way as the others. Check the fifteen decisions with `sudo bash check.sh equipo`, or `bash check.sh foto`. With the photo, if you had left a change in that area, `reparar` changes it back too: change its row back in `decidido.json`.
10. Write the row you’d add to the baseline to see it next time: what thing, how it has to be, why and what’s left open. You don’t need to program it.

**To pick up later:** save the three reports and your findings.

## 6. Without help (35 min)

No notes, no search engine and no AI. You can keep `decisiones.en.md` and the README’s table of commands in view.

### Another round (15 min)

If you left a change that broke nothing, change it back on the machine and in `decidido.json`; with the photo, with `reparar`. Then repeat part 5 with new changes, up to `check.sh`. Start a new `trabajo/hallazgos.txt`. Note down what you found without hesitating and what you didn’t.

### The typewriter museum (20 min)

On paper. Fictional case. A typewriter museum keeps its collection’s record cards on a machine.

| | Evidence |
| --- | --- |
| A | What was decided: only Olinda and Gaspar log in, each with one key. The `fichas` service uses the `fichas` account. There’s one backup a night, between 0:00 and 6:00; the exact time is open. The logs are kept for 60 days |
| B | Report from 10 December, 9:00, with `sudo`: everything the same, no area left unchecked. The script looks at the keys in `authorized_keys`, at what each service’s unit file says, at the timers and at the logs. It doesn’t look at the processes |
| C | Report from 17 December, 9:00, without `sudo`: `NO PUDE` for accounts and keys. `DISTINTO copia.timer`: expected `*-*-* 02:00:00`, observed `*-*-* 04:30:00`. The rest, the same |
| D | Report from 17 December, 11:00, with `sudo`: the same difference in `copia.timer` and another in keys, `gaspar SHA256:Qe7…`: expected nothing, observed no limits. The rest, the same |
| E | Complete log of the SSH logins, from the 10th to the 17th. On 15 December at 22:14: `Accepted publickey for gaspar`, with the key `SHA256:Qe7…`. The others use the keys that were decided |

This is the summary going around:

1. “The change in the backup’s time breaks a decision.”
2. “The 9:00 report from the 17th shows that the keys were as decided.”
3. “The `Qe7…` key was added to `authorized_keys` after the report from the 10th.”
4. “Gaspar added that key.”
5. “On the 15th someone logged in to the `gaspar` account with that key.”
6. “The `fichas` process is running with the `fichas` account.”

Hand in:

- a verdict on each point and which evidence backs it: **correct** if the evidence shows it, **wrong** if some evidence contradicts it, **unsupported** if none shows it or contradicts it;
- what you do with each of the two differences, and in what order;
- how you’d check that the key is fixed, with something that has to be rejected and something that has to be accepted;
- what you can’t know from this evidence.

**To finish:** with a virtual machine, `sudo bash taller.sh borrar` removes what the lab created. You can also go back to the snapshot, which has the machine set up, and remove it there. Save your verdict before opening the solution.

## Output to compare with

Open it after you have your own. It’s from the lab’s run on 23 December 2026, on a Debian 13 inside a container with systemd, which GitHub sets up and throws away. The `estudiante` account is the one that administers that machine.

**Output A.** The script as it comes, in part 3:

```text
Mirado: 2026-12-23T22:11:00+00:00
== cuentas
  igual      dardo
  igual      elvio
  igual      estudiante
  igual      malvina
  igual      root
  igual      selva
== sudo
  igual      /etc/sudoers
  igual      /etc/sudoers.d/agenda-dardo
  igual      grupo sudo
== claves
  NO PUDE    la función todavía no está escrita
== servicios
  NO PUDE    la función todavía no está escrita
== tareas
  NO PUDE    la función todavía no está escrita
== versiones
  igual      cron
  igual      paquetes retenidos
  igual      sudo
  igual      systemd
== registros
  NO PUDE    la función todavía no está escrita

Iguales: 13. Distintas: 0. Áreas sin comprobar: 4.
No lo pude comprobar: claves, servicios, tareas, registros. De eso, este informe no dice nada.
```

**Output B.** The report with permission, in part 4, from `claves` on. Everything before that is the same:

```text
== claves
  igual      dardo SHA256:IIJEO6fxqNISAS5lXoNk6kDlJK0PjQ6+VnP3qPoDBf0
  DISTINTO   dardo SHA256:OQhEE0NUodUdHCQvcxU2oX51MWx1tDznuAIlBRXzZv8
             esperado:  nada
             observado: sin límites
  igual      malvina SHA256:zKEbmuPt+6ynIri/e9EX9e8N6F6/wBRAFNu5hgfwiOw
  igual      selva SHA256:c8u/kFiLO9iyPSp1xVHGfPXksELuNLB4wN0YuXWuW4c
== servicios
  igual      agenda.service ActiveState
  igual      agenda.service NeedDaemonReload
  igual      agenda.service NoNewPrivileges
  igual      agenda.service ProtectSystem
  igual      agenda.service UnitFileState
  igual      agenda.service User
  igual      copia-agenda.service ActiveState
  igual      copia-agenda.service NeedDaemonReload
  igual      copia-agenda.service NoNewPrivileges
  igual      copia-agenda.service ProtectSystem
  igual      copia-agenda.service UnitFileState
  igual      copia-agenda.service User
== tareas
  igual      /etc/cron.d/e2scrub_all
  igual      /etc/cron.d/tornavira
  igual      /etc/crontab
  igual      copia-agenda.timer ActiveState
  igual      copia-agenda.timer OnCalendar
  igual      copia-agenda.timer UnitFileState
== versiones
  igual      cron
  igual      paquetes retenidos
  igual      sudo
  igual      systemd
== registros
  igual      MaxRetentionSec
  igual      Storage
  igual      agenda deja registro

Iguales: 37. Distintas: 1. Áreas sin comprobar: 0.
```

**Output C.** The same script, without `sudo`:

```text
Mirado: 2026-12-23T22:11:04+00:00
== cuentas
  NO PUDE    /etc/shadow: Permission denied
== sudo
  NO PUDE    /etc/sudoers: Permission denied
== claves
  NO PUDE    /root/.ssh/authorized_keys: Permission denied
== servicios
  igual      agenda.service ActiveState
  igual      agenda.service NeedDaemonReload
  igual      agenda.service NoNewPrivileges
  igual      agenda.service ProtectSystem
  igual      agenda.service UnitFileState
  igual      agenda.service User
  igual      copia-agenda.service ActiveState
  igual      copia-agenda.service NeedDaemonReload
  igual      copia-agenda.service NoNewPrivileges
  igual      copia-agenda.service ProtectSystem
  igual      copia-agenda.service UnitFileState
  igual      copia-agenda.service User
== tareas
  NO PUDE    /var/spool/cron/crontabs: Permission denied
== versiones
  igual      cron
  igual      paquetes retenidos
  igual      sudo
  igual      systemd
== registros
  NO PUDE    journalctl -u agenda.service -n 1 -o cat: esta cuenta no puede leer los mensajes de los servicios

Iguales: 16. Distintas: 0. Áreas sin comprobar: 5.
No lo pude comprobar: cuentas, sudo, claves, tareas, registros. De eso, este informe no dice nada.
```

On your machine it may change: an account in the `adm` group, for example, does read the logs.

**Output D.** `agenda` was running as root because of a file added to the unit. That file was deleted, `systemctl daemon-reload` was run and the service wasn’t restarted. The first two lines, what the unit says and which account the process has, are from that moment; the last, from after `systemctl restart`:

```text
la unidad: User=agenda
el proceso: root
el proceso, después de restart: agenda
```

> **Source:** the first reading is from [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), by ANSSI, [Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/). The second, from [The Debian Administrator’s Handbook](https://debian-handbook.info/browse/en-US/stable/sect.supervision.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The systemd properties, from [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html), which is only linked. The lab and the cases are our own.
