---
original: 6c58e49a952c
---
# Solution: before switching off the schedule computer

Your order and your sentences may be different. The output on this page is real: it came from the lab's example run, on 27 December 2026. It was in an isolated space on Ubuntu 26.04, which was closed and opened again; **it is neither a Debian 13 nor a full restart**. We changed the machine's name in the log. On your machine the PIDs, ports, times and hashes will be different.

## 1. Two guides

- **The process list in the RFC:** it is on the second line, together with the routing table, the ARP cache, the kernel statistics and memory.
- **Why NIST puts connections first:** “network connections may time out or be disconnected”, and who is connected changes from one moment to the next.
- **From §2.2 you have to be careful about** two of these: not switching off before finishing, not trusting the machine's programs, not running programs that change the access date of every file, and knowing that disconnecting the network may trigger something that wipes evidence. This practice doesn't meet the second one, and that is why it gets noted.
- **Deciding fast:** switching off or disconnecting may remove the chance to collect important information. It recommends having the criteria for the decision documented in advance.

## 2 and 3. The table

This is how it looks on a new installation of Debian 13:

| Trace | Where it lives | Does it survive? | Why |
| --- | --- | --- | --- |
| `conexion` | Memory | No | The kernel keeps it while the machine is on |
| `proceso` | Memory | No | A restart ends every process |
| `programa` | Disk, with no name in any folder | No | Linux keeps the contents while the process uses them. After that, the space is free |
| `nota` | Memory: `findmnt` says `tmpfs` | No | `/tmp` starts empty |
| `registro` | Disk: `/var/log/journal` exists | Yes | The journal stays in a file |

- **The note depends on your machine.** With `/tmp` on disk and the rule `D /tmp`, it doesn't survive either. With `/tmp` on disk and without that rule, it does.
- **For the program, “memory” is also right** in `donde_vive`: while it runs, Linux has the parts it uses in memory. What matters is that afterwards there is no way left to read it.
- **If you put that the program survives** because something may stay on the disk: it is true that it may, but the column asks about ordinary commands, and those don't get there.

## 4. Collecting

A possible order, with six commands:

| Place | Command | Reason |
| --- | --- | --- |
| 1 | `ss -tnp` | The other side can close a connection at any moment |
| 2 | `TZ=UTC0 ps -eo …` | A process may end on its own, and its PID is needed |
| 3 | `cat /proc/PID/exe` | It can be read while the process lives |
| 4 | `cat /tmp/totoral-nota.txt` | It is lost on a restart, but doesn't go on its own |
| 5 | `date -u +%FT%TZ` | It says how far off the machine's clock is. No hurry: it can be looked at again |
| 6 | `journalctl -t totoral …` | It is on the disk |

**`find … sha256sum` is left out.** It reads every file in the folder: it may change many access dates and brings none of the five traces.

**`ps` isn't redundant even though `ss -tnp` shows the name and the PID:** of the two, only `ps` says when the process began, what started it and with what command. That is why the checker asks for a process list.

**Also valid:** starting with the processes, if your reason is to find the PID; asking for the time first; and leaving the time out, if you noted that you don't know how far off the clock is. Saving the log before the program isn't valid if the log is on disk: it spends on what can wait the time of what can't.

The connections, in `ejemplo/antes/conexiones.txt`:

```text
State Recv-Q Send-Q Local Address:Port  Peer Address:Port Process                            
ESTAB 0      0          127.0.0.1:38013    127.0.0.1:45866 users:(("copia-sleep",pid=5,fd=5))
ESTAB 0      0          127.0.0.1:45866    127.0.0.1:38013 users:(("copia-sleep",pid=5,fd=4))
```

They are two lines of **a single** connection: both ends are on the same machine. `Local Address` is its own and `Peer Address`, the other side's.

The processes, in `ejemplo/antes/procesos.txt`:

```text
    PID    PPID USER                      STARTED COMMAND
      1       0 radio    Sun Dec 27 03:07:30 2026 bash /mnt/uno.sh
      5       1 radio    Sun Dec 27 03:07:30 2026 /home/radio/totoral-escena/copia-sleep 86400
     15       1 radio    Sun Dec 27 03:07:39 2026 python3 -B guardar.py antes procesos.txt TZ=UTC0 ps -eo pid,ppid,user,lstart,args
     16      15 radio    Sun Dec 27 03:07:39 2026 ps -eo pid,ppid,user,lstart,args
```

On your machine the list is much longer.

`python3 revisar.py antes` answers:

```text
fine   6 commands, out of 6 at most
fine   the connection: it is in command 1
fine   the process: it is in command 2
fine   the deleted program: it is in command 3
fine   the note in /tmp: it is in command 4
fine   the message in the system log: it is in command 6
fine   the order: what survives didn't go before what is lost
```

## 5. What you added

1. **Processes:** the `ps` command and what started it. In the example run they are 15 and 16, which began at the time of the second command. Number 1 also belongs to the practice: it is the program that ran the steps. On your machine you will see your `sshd-session`. **Connections:** the one from your SSH, to port 22.
2. **You read the note.** From `ejemplo/agregado.txt`:

   ```text
   $ TZ=UTC0 stat -c '%x  %y' /tmp/totoral-nota.txt
   2026-12-27 03:07:44.787473921 +0000  2026-12-27 03:07:32.172184643 +0000
   ```

   The last read is at 03:07:44, the time of command 4 in `recoleccion.csv`. In Debian 13's in-memory `/tmp`, every read overwrites the earlier date: if someone had read it before, that can no longer be seen.
3. **It depends on how the folder is mounted.** In the example run it didn't change, because that `/tmp` has `relatime`. In Debian 13's in-memory `/tmp` it should change on every read: it uses the opposite option, `strictatime`.
4. **The history keeps what you typed in a session.** `python3 escena.py empezar en` is there, if you have already closed that session with `exit`: Bash writes the file on leaving. The commands you sent with `guardar.py` aren't there, because they don't open a session for typing. A command not being in the history doesn't say it wasn't run.
5. **Only that it isn't an exact copy of that `sleep`.** Two different hashes say that the contents are different. They don't say how much, or whether the program does something else, or whether it is harmful. Here, what changes is a line that does nothing.
6. Three possible entries, with the data from the example run:

   ```text
   numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
   1,2026-12-27T03:07:35Z,2026-12-27T03:07:35Z,ivan,decision,Collect what is volatile before switching off grilla,The program and the connections are lost on switching off,trabajo/tabla-antes-de-mirar.csv,
   2,2026-12-27T03:07:42Z,2026-12-27T03:08:30Z,ivan,accion,Calculated the hash of the deleted program of process 5,It can be read only while the process goes on,"programa-hash.txt, sha256 0efe6e92…",
   3,2026-12-27T03:09:00Z,2026-12-27T03:09:00Z,ivan,pregunta,Who started copia-sleep and when was its file deleted?,,,
   ```

   The first entry is noted when the decision is made, before the first command. In yours, the noting time is that of the moment you write. With a virtual machine, the second one is “Saved the program”.

## 6. What was left

`python3 revisar.py despues`, with the table above:

```text
fine   the connection: it was not left. You had predicted it
fine   the process: it was not left. You had predicted it
fine   the deleted program: it was not left. You had predicted it
fine   the note in /tmp: it was not left. You had predicted it
fine   the message in the system log: it was left. You had predicted it
```

- **The note.** `ejemplo/despues/nota.txt` says:

  ```text
  cat: /tmp/totoral-nota.txt: No such file or directory
  ```

  That error does let you write “it isn't there”: the command was able to look and the file doesn't exist. “Permission denied” wouldn't.
- **The log** has the same message, with the same time and the same mark. In the example run the journal service never stopped: there the evidence is weaker than on your machine.
- **In the folder** was left `inicio.json`, the notebook, which was saved on the disk with its name. `copia-sleep` no longer had a name.
- **If the process ended on its own,** the connection would go with it, because it had it open, and so would the deleted program, because nobody else was using it.
- **Three things that can no longer be found out:** what data the process had in memory, whether it had changed anything about itself after starting, and what remained of processes that had already ended. Others are valid, if they were only in memory.

## 7. Eight minutes

1. **G, E, F, B and C:** they add up to 7 minutes.
   - **G, connections:** the other side can close them.
   - **E, processes:** they may end on their own, and the PID for F comes from there.
   - **F, the deleted program:** it can be read while the process lives.
   - **B, the journal:** on this server it lives in memory. At 15:00 it is lost.
   - **C, the file in `/tmp`:** it is on the disk, but start-up empties it.
   - **Left out: A,** which doesn't fit in 8 minutes and can be done later, and **D,** which is already on another computer.

   Other orders are valid between G and E, and between B and C, with their reason. B or C before G, E and F isn't a good idea: neither of them goes before 15:00, and the other three may. D doesn't fit together with the five either: that would be 10 minutes.
2. **B goes in:** on many machines the journal is on the disk and can wait. **D can wait:** without the data sheet nobody would know there is a copy outside. It is also valid to say that C goes in thanks to the sheet, because it is on the disk and is lost even so.
3. Any two like these are valid:
   - That the program is no longer there: it may start again on its own, and not seeing it in a list is about one moment.
   - Who put it there.
   - That it was harmful, because nobody recognises it.
   - That there was nothing else: the server's own programs were used to look.
   - What the program had in memory.

**If it were a power cut instead of a restart** and the machine stayed off, C would still be on the disk, until the next start-up. This server starts again on its own.

## The missing row in the second reading

The login log goes last because **there is already another copy outside**: even if the machine is switched off, it isn't lost.
