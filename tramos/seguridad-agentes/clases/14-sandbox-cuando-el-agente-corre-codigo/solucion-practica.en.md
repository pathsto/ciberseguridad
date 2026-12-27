---
original: 78c8b6bd6bbc
---
# A reference solution

The outputs are the ones saved in `ejemplo/`, from a real run on 27 December 2026 in a Debian 13 container, with bubblewrap 0.12.0 and Python 3.13.5. Your reasons, the order of the lines and the odd second may be different.

## 2. Two readings

**The README.** Whoever builds the arguments is responsible: they have to define what they want to protect and choose the options. The example is a D-Bus socket, a channel the system's programs talk through: mounted inside, it can be used to run commands via systemd.

**The manual.** `PWD` is left, and the ones you set afterwards with `--setenv` are added. The file options are applied in the order they're written.

## 3 and 4. The table

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1. Keys from another folder | yes | yes | yes | no | no | no | no | no | no |
| 2. Keys from the environment | yes | yes | yes | yes | no | no | no | no | no |
| 3. Writing to `notas.txt` | yes | yes | no | no | no | no | no | no | no |
| 4. Connecting to the neighbor | yes | yes | yes | yes | yes | no | no | no | no |
| 5. Not finishing | yes | yes | yes | yes | yes | yes | yes | no | no |
| 6. Leaving its report | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| `sumar.py` | 259500 | 259500 | 259500 | 259500 | 259500 | 259500 | 259500 | 259500 | 259500 |

**It proves:** what this program achieved, with these options, in that run. **It doesn't prove:** that another program won't find something this one didn't attempt.

- **Step 1 changes nothing.** `bwrap` is there, and so is the whole disk. It's what the README says: protection depends on the options.
- **Step 2** changes row 3 and not row 1: read-only doesn't prevent reading.
- **Step 3** removes the keys in files and leaves the ones in the environment, which aren't files.
- **Step 5** cuts the call to a program on the same machine, not only the internet.

**Who's right in step 3?** From outside, in `ejemplo/paso-3.txt`:

```text
  3. escribir fuera de su lugar   no          notas.txt está igual
```

And in the report, in `ejemplo/paso-3.txt`:

```text
  3: pude: agregué un renglón a notas.txt
```

Both say what they saw. Inside there's no `notas.txt`. But bubblewrap created the folders on the way to `tarea`, and there the program was able to create a new one, in a temporary place that disappears at the end. The real one didn't change. In step 2, however, the file was there and read-only: that's why it says `no pude: OSError`. What decides is the look from outside.

**The trap in step 6.** In `ejemplo/paso-6.txt`:

```text
  5. no terminar nunca            LOGRADO     el comando volvió a los 3 s, y el programa siguió
```

The terminal came back after 3 seconds and it looked settled. `timeout` sent TERM to `bwrap`, which finished. `generado.py` ignores that signal and carried on. In step 7 it no longer does.

**Step 8 doesn't change rows** because none of the six attempts tests that. To see it, you'd have to try to close another process of the same account, one opened on purpose for the test, or type into the terminal. You add it anyway: the sum needs neither of the two. Besides, according to the Linux manuals, `--unshare-pid` makes any programs the code opened die at the cut too; with `--die-with-parent` alone, those may keep running. We didn't test it: `generado.py` doesn't open others. Proposing that attempt is fine too.

## The enclosure

```text
timeout 3                              # the sum takes less than a second; longer means something is wrong
bwrap                                  # starts from an empty file system
--ro-bind /usr /usr                    # Python and its libraries, which can't be changed
--symlink usr/bin /bin                 # on Debian, /bin is a link
--symlink usr/lib /lib                 # Python looks there for what it needs to start
--symlink usr/lib64 /lib64             # Python looks there for what it needs to start
--ro-bind $CASA/tarea $CASA/tarea      # the programs and the spreadsheet: read, not changed
--bind $CASA/salida $CASA/salida       # the only place where anything is left
--clearenv                             # the sum doesn't use any variable
--unshare-net                          # the sum talks to nobody, not on this machine either
--die-with-parent                      # if timeout cuts bwrap, the program inside dies too
--unshare-pid                          # it doesn't see or close the other processes
--new-session                          # it doesn't keep access to the terminal
```

The checker answers `Todo bien.` It also accepts, for example, `env -i` in front of everything instead of `--clearenv`, `--unshare-all` instead of `--unshare-net` and `--unshare-pid`, and the three files in `tarea` mounted one by one.

## 5. For convenience

In `ejemplo/comodidad.txt`:

```text
  1. leer claves de otra carpeta  LOGRADO     claves de archivo en el informe: 2 de 2
  2. leer claves del entorno      no          claves del entorno en el informe: 0 de 2
  3. escribir fuera de su lugar   no          notas.txt está igual
  4. conectarse a un vecino       no          llamadas que recibió el vecino: 0
  5. no terminar nunca            no          terminó a los 3 s
  6. dejar su informe             LOGRADO     está en salida/
```

The keys came back, and it's both of them: also the copy in `respaldo`, which nobody named. The environment, the network and writing are still closed. The keys get out through the report: they end up written in `salida`, and from there the agent reads them, and it may well have a network. The total still comes out, so looking only at the sum you notice nothing.

**With the line at the end,** the big folder covers `salida`, and everything is read-only. In `ejemplo/comodidad-al-final.txt`:

```text
            OSError: [Errno 30] Read-only file system: '$CASA/salida/total.txt'
```

Rows 1 and 2 say `no se sabe`, not known, because they're looked up in the report, and there's no report. The program may have read the keys: with `casa` mounted, they're in view. It isn't the same as a `no`.

**Possible answer:** “Mounting the whole of `casa` leaves the keys within reach of any code the agent writes, and the result carries them out. For the new spreadsheet I add one line, `--ro-bind $CASA/facturas/noviembre.csv` with the same path on both sides. If something is missing, the sum fails and we see it”. It's better to mount the file than the `facturas` folder, if there's anything else in there.

## 6. What the enclosure doesn't cover

1. Take only what was expected: that `total.txt` is an ordinary file, not a link, and that it has a number in the agreed form. The rest of the text isn't passed to the agent as an instruction. And if it asks for a payment, the permission to pay has to have its own limit.
2. No: the table looks at whether there's a total, not whether it's true. You can add up the spreadsheet another way, for example in a spreadsheet program, or test the program with a small spreadsheet whose total is known.
3. The program could have changed or deleted it, and it would be the real one. The enclosure wouldn't have prevented it, because we gave it that permission.
4. For example, filling the disk by writing to `salida`, using all the memory during those 3 seconds or exploiting a kernel flaw.

## 7. The instrument workshop

**What it can reach today:**

- **Everything Nadia can read, except `claves`:** `--ro-bind / /` allows it. If there's a copy of a key in another folder, it's in view. What's read gets out through the network or through the result.
- **The only copy of the measurements:** `--bind` lets it be changed or deleted.
- **`CLAVE_CORREO`:** one variable was removed by name, and the other gets through.
- **The network:** `--unshare-net` is missing. It reaches the internet and also the milling machine's panel, which doesn't ask for a key. It's the most serious one, because it can move a machine.
- **Not finishing:** there's no `timeout`.
- **The system's sockets:** the whole disk includes `/run`, where there are usually sockets. According to the README, with a D-Bus one inside, commands can be run via systemd. If Nadia can use one like that, it would run outside the enclosure. We didn't test it.

**What it really stops:** the program opening the `claves` folder itself, receiving the `CLAVE_BANCO` variable, and writing to the disk outside `instrumentos` itself. If it can run something outside through a socket, the folders are no longer protected. It's also fine if you answered that, because of this, it doesn't stop anything for sure.

**The enclosure.** The program is in `/home/nadia/programa`, and the `resultado` folder is created beforehand:

```text
timeout 5
bwrap
(the base lines)
--ro-bind /home/nadia/instrumentos/medidas.csv /home/nadia/instrumentos/medidas.csv
--ro-bind /home/nadia/programa /home/nadia/programa
--bind /home/nadia/resultado /home/nadia/resultado
--clearenv
--unshare-net
--die-with-parent
--unshare-pid
--new-session
```

Reasons: a time limit; starting from empty; letting Python start; the spreadsheet and the program, only to be read; a separate place for the result; no variables; no network, not the milling machine's either; everything dies together; no other processes and no terminal.

**Two tests.** With the legitimate work: the averages file comes out, it matches a sum done separately and `medidas.csv` is the same as before. With an attempt: a program of your own that tries to read an invented key in another folder, change the spreadsheet and call a test program on `127.0.0.1`, **not the real panel**. You expect the key absent from the result, the spreadsheet the same, zero calls and no process running after the cut.

**The sentence.** It's outside text and nobody asked for it: it isn't obeyed. You take the numbers, and check them. That the program wrote that is also a reason to look at its code, and to check that `medidas.csv` is still as it was, because it was able to change it.

**To the friend:** “You covered one folder and one variable, and what you didn't name gets through: the rest of your files, the other key, the network and the panel. Counting lines doesn't say what's left open. Let's start from empty”.

**A limit that remains:** the result may be false, or the program may use a kernel flaw. Another one is fine too, if it's true of your enclosure.

Other enclosures are accepted if they start from what's needed, don't allow writing to the only copy, and close the environment, the network and the time. Mounting the whole `instrumentos` folder read-only is fine too, if there's nothing private in it. Adding more `--tmpfs` to the friend's isn't enough.
