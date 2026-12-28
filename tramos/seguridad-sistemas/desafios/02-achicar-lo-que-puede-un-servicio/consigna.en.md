---
original: ec491f8bd9ea
---

An orchestra's sheet music archive works well, and that is the problem: nobody looked at how much more it can do. You write the unit it should have, say who stops each request, decide whether a fix is already running and change a key that was left in plain sight. At every step, the service has to keep working.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** AppArmor uses class 7, to go deeper: in part 2 you can skip a and b, and in part 5, the tests of the profile. So the eight tests in part 5 are not needed: four are enough, one that works and one that fails for the unit, and the same for the key. Do everything else.
-->

- **Help allowed: documentation.** The readings of classes 6 to 10 and the pages they link to are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. You do not need Debian, Windows or a virtual machine.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. The names are in Spanish. The orchestra has three machines with Debian 13 and one with Windows. Today is Thursday, February 18, 2027. All times are in UTC. In the listings, `…` is a cut of ours.

### The `partituras` service

`partituras` means sheet music. It runs on the machine `atril` (music stand) and puts together the booklets for each concert. It is a Python program. This is **everything** it does:

| What it does | With what |
| --- | --- |
| Answers requests | Port 8470 on `127.0.0.1` |
| Reads sheet music | `/srv/atril/originales`, open to every account for reading |
| Reads borrowed sheet music | `/srv/atril/originales/prestadas`, `drwxr-x---`, owned by `root`, group `prestamos`. Its files are `-rw-r-----`, with the same owner and group |
| Saves booklets | `/srv/atril/cuadernillos`, owned by the `partituras` account |
| Builds temporary files | `/var/tmp` |
| Asks for the tuning of each piece | `http://192.0.2.40:9200`, on the machine `afinador` (tuner), with a key |
| Joins the pages | It calls the program `qpdf`, which does not use the key |

To find the key it first looks at the file `clave-afinador` in the folder named by `CREDENTIALS_DIRECTORY`. If that variable is not there, it uses `AFINADOR_CLAVE`.

**What it must not be able to do**, even if a flaw lets someone else control it:

- read `/srv/atril/contratos` (the contracts), which is open to every account for reading. The administration uses it, with other accounts;
- read the personal folders, in `/home`;
- write in another folder of the machine, outside its own and the temporary files. The ones systemd always leaves writable, such as `/dev/shm`, do not count;
- gain new permissions by running another program;
- show the key to another account, or pass it to `qpdf` in the environment.

This is today's unit:

```ini
[Unit]
Description=Cuadernillos de la orquesta

[Service]
User=partituras
AmbientCapabilities=CAP_DAC_READ_SEARCH
Environment=AFINADOR_CLAVE=orq_…
ProtectSystem=full
ReadWritePaths=-/srv/atril/cuadernilos
ExecStart=/usr/bin/python3 /opt/atril/partituras.py

[Install]
WantedBy=multi-user.target
```

`CAP_DAC_READ_SEARCH` allows reading any file, without looking at its permissions. `ProtectSystem=full` makes `/usr`, `/boot`, `/efi` and `/etc` read-only, and nothing else.

### The `metronomo` service

It is also on `atril` and nobody uses it any more. This morning someone turned it off and took it out of startup. Half an hour later it was running again:

```text
$ sudo systemctl disable --now metronomo.service
$ systemctl is-active metronomo.service        (half an hour later)
active
$ systemctl is-enabled metronomo.service
disabled
$ systemctl list-timers
… metronomo.timer   metronomo.service
```

### The program `indice.py`

It is at `/opt/atril/indice.py`, it is executable, it starts with `#!/usr/bin/python3` and it runs as root. It reads the titles of the sheet music and the names of the instruments, and writes the index, `/srv/atril/indice.txt`. If it cannot open a file, it says so and goes on with the next one. This is its AppArmor profile:

```text
abi <abi/4.0>,
include <tunables/global>

profile indice /opt/atril/indice.py flags=(complain) {
  include <abstractions/base>
  include <abstractions/python>

  /opt/atril/indice.py r,
  /srv/atril/originales/ r,
  /srv/atril/originales/*.pdf r,
  /srv/atril/indice.txt w,
}
```

This month a new folder arrived, `/srv/atril/originales/1890`, and the index has to include it. In a test run, in complain mode, the log recorded this:

| | `operation` | `name` | `denied_mask` | `fsuid` | `ouid` |
| --- | --- | --- | --- | --- | --- |
| A | `open` | `/srv/atril/originales/1890/` | `r` | 0 | 0 |
| B | `open` | `/srv/atril/originales/1890/vals.pdf` | `r` | 0 | 0 |
| C | `open` | `/srv/atril/originales/1890/misa.pdf` | `r` | 0 | 1002 |
| D | `capable` | there is none. `capname="dac_read_search"` | | | |
| E | `open` | `/etc/atril/instrumentos.csv` | `r` | 0 | 0 |
| F | `open` | `/srv/atril/contratos/solistas.csv` | `r` | 0 | 0 |

`misa.pdf` has `-rw-------` permissions and belongs to `delfina`, who uploaded it with those permissions by mistake: it is sheet music like the rest. Any account can read the other files. The program opens `solistas.csv` because an old version showed the names of the soloists; today the index does not use them.

## What you have to do

### 1. The unit

- **a.** Name at least four things that are wrong or too much in today's unit, and what each one allows or breaks. One of them goes unnoticed today, and it will break the service when you change another one.
- **b.** Write the new `[Service]` section. If something is fixed outside the unit, a file, a permission or a group, write what you change. Separately, what each line is there for: systemd does not accept a comment at the end of a line.
- **c.** Why did `metronomo` come back? What do you do so it does not come back, and how do you check it?

### 2. Who stopped what

**a. On `atril`.** For each line, from A to F: do you allow it? If so, with which change, the smallest one that is enough. If not, why.

**b.** You switch the profile to enforce and load it. The nightly task runs `python3 /opt/atril/indice.py`, as root. The next day, the program had read `solistas.csv` and there is no line in the log. What happened and what do you change?

**c. On Windows.** The machine is called `PODIO`. A file has this list:

```text
C:\Atril> icacls gira.txt
1  gira.txt PODIO\Suplentes:(DENY)(WD,AD)
2           PODIO\Musicos:(R)
3           PODIO\Copistas:(WD,AD)
4           BUILTIN\Administrators:(F)
```

`RD` is reading the content, `WD` changing it and `AD` adding to it. `(R)` includes `RD` and does not include `WD` or `AD`. `(F)` includes everything. Amparo is in `Musicos` and `Copistas`. Bruno, in `Musicos`, `Copistas` and `Suplentes`. Cora, only in `Administrators`. Nothing else on the machine plays a part.

For each request, say **whether it is allowed** and **what decides it**: one entry, several, or what is missing.

| | Request |
| --- | --- |
| g | Amparo opens `gira.txt` with an editor that asks for `RD`, `WD` and `AD` |
| h | Bruno opens it with the same editor |
| i | Bruno opens it with a viewer that asks only for `RD` |
| j | Cora opens it from an ordinary console with a viewer that asks for `RD`. `whoami /all` shows `BUILTIN\Administrators … Group used for deny only` |
| k | The `visor` service asks for `RD`. It has been running since yesterday with the `visor` account, which until today was in no group. At 10:00 it was added to `Musicos` and nobody restarted anything |

### 3. Is the fix running yet?

The library `libpliego`, a made-up one, has a security flaw. The table in Debian's tracker says:

```text
Release      Fixed Version
trixie       2.3.1-4+deb13u11
(unstable)   2.5.0-2
```

The three machines run Debian 13, which is `trixie`. On each one there is a service that uses the library. This is what could be seen **today at 10:00**:

| Machine | Installed version | What else is known |
| --- | --- | --- |
| `atril` | `2.3.1-4+deb13u12` | It was installed today at 7:00, replacing `2.3.1-4+deb13u10`, which had been there since January. `partituras` has been running since Monday. Its `/proc/PID/maps` says `/usr/lib/x86_64-linux-gnu/libpliego.so.2 (deleted)` |
| `tablero` | `2.3.1-4+deb13u8` | The service has been running since 8:00 today. In its `maps`, the library appears without `(deleted)` |
| `afinador` | `5.4.0-1` | The service has been running since 9:00 today and it appears without `(deleted)`. Someone downloaded the `.deb` from a forum. Its SHA-256 is not in Debian's `Packages`, which offers `2.3.1-4+deb13u12` |

For each machine: does what is running carry the fix? Answer **yes**, **no** or **cannot be known**, with the fact that decides it and what you do.

### 4. A key in plain sight

The key `partituras` uses is called `a1`. The service on the machine `tablero` (the board) uses it too, with the same configuration. It only allows reading tunings. The orchestra decided this: **another one is issued, both services keep working, and `a1` is withdrawn as soon as both use the new one.**

`afinador` records each request with the name of the key. It is the only one that accepts them. `atril` is `192.0.2.42` and `tablero`, `192.0.2.41`. This is its log for today, complete from 11:00 to 12:05:

```text
R1  11:00:04  192.0.2.41  a1  accepted
R2  11:06:31  192.0.2.42  a1  accepted
R3  11:15:00  administration: a2 was issued
R4  11:30:05  192.0.2.41  a1  accepted
R5  11:36:18  192.0.2.42  a2  accepted
R6  11:47:52  192.0.2.42  a1  accepted
R7  12:00:04  192.0.2.41  a2  accepted
```

`partituras` was restarted only once, at 11:35, already with `a2`. It reads the key when it starts.

- **a.** Where could `a1` be seen on `atril`? Name two places or ways, and who could.
- **b.** At 11:40 someone says: “Done, `partituras` is already working with the new one”. What is missing?
- **c.** Write the steps in order, from issuing `a2` to the end.
- **d.** Which is the first line that allows withdrawing `a1`, according to what was decided? What does R6 show and what does it not?

### 5. Both sides

- **a.** At least eight tests for after all your changes, with what you expect to see: four that have to work and four that have to fail. Include some for the unit, for the profile and for the key.
- **b.** Something your tests do not prove.

## What you submit

A single text with the five numbered parts.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has a unit that meets the requirements, the answers to each part and how to decide whether yours works too.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment and says what each objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **The unit:** pick two rows of the table and two things from the list of what it must not be able to do, and follow them line by line. If you are not sure about a directive, look it up in the manual.
   - **A refusal:** point to the rule, the entry or the fact that decides it.
   - **A fix:** compare the version with the `trixie` row and look at which file the process is using.
   - **The key:** after each step, look at which key each service uses and whether `afinador` still accepts it.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact for each.<!-- con-niveles  In the essential version all four count, without what you skipped.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has the results inside, and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all five parts in a single message.<!-- con-niveles  In the essential version, leave out what you skipped.-->
- **For each objective it answers** “achieved” or “not yet”, with a specific fact.<!-- con-niveles  What you skipped in the essential version goes as “not applicable”.--> If something is missing, it names it and gives you a hint, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can make up a directive, require a line that is not needed or call something achieved when it is not. Do not believe it without looking:

- **If it says your unit breaks something,** ask which row of the table stops working and because of which line. Look that line up in the manual.
- **If it asks for one more directive,** ask which thing on the list the service can still do without it.
- **If it disputes a refusal,** ask for the rule, the entry or the fact that decides it.
- **If it says “achieved”,** check one fact yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know which directive gives and which one limits.** Go back to [reading 2 of class 6](../../clases/06-solo-lo-necesario/lectura-2.en.md).
- **The service can read something it should not.** Read-only does not hide. Go back to [reading 3 of class 6](../../clases/06-solo-lo-necesario/lectura-3.en.md).
- **An AppArmor line has no path.** Go back to [reading 3 of class 7](../../clases/07-una-regla-del-sistema/lectura-3.en.md).
- **You do not know which Windows entry decides.** Keep count of what is still missing. Go back to [reading 2 of class 8](../../clases/08-cuentas-y-permisos-windows/lectura-2.en.md).
- **The version is higher and you are not convinced.** Go back to readings [1](../../clases/09-que-version-corre/lectura-1.en.md) and [2](../../clases/09-que-version-corre/lectura-2.en.md) of class 9.
- **You do not know when to withdraw the key.** Go back to [reading 3 of class 10](../../clases/10-el-secreto-de-un-servicio/lectura-3.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part you are stuck on.

> **Source:** the case, the machines, the library `libpliego`, the lists and the logs are our own. The AppArmor lines have the format of a test of ours, and we put the table together ourselves. That a model can state something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
