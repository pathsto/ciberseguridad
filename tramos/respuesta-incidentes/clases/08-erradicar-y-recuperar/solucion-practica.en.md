---
original: e921886a5c26
---
# Solution: open the shop again

Your sentences may be different. The outputs on this page are real: they came from `equipo.py`, `base.py` and `find` with the lab files. The case and its numbers are invented. The full files are in `solucion/`; the ones in English end in `.en`.

## 1. Three texts

- **Backups from after the attack:** “Care should be taken not to reinstall the machine from backups taken later than the compromise”.
- **RS.MI-02** talks about eliminating “persistence mechanisms and entry points”: what was left for coming back and the ways in.
- **RC.RP-03,** before using the backups: look in them for signs of the attack, damaged files and other problems. **RC.RP-05,** before putting it into production: check what has already been restored and fix the cause, “remediate the root causes of the incident before production use”.
- **§2.3.4:** know the basics of what the intruder was after, or have an experienced person confirm that it isn't apparent, and be highly confident that you know how they keep their access, or that they didn't mean to stay. **You don't always need the full cause:** “discovering the full root cause is not always achievable”. You can go on investigating while you recover.

## 2. Two trees

They got into `root` with the key ending in `W3PN`, from a laptop Iván no longer has.

```text
$ find trabajo/sospechoso -type f -newermt 2027-08-01 | sort
trabajo/sospechoso/etc/cron.d/sincronizar
trabajo/sospechoso/etc/sudoers.d/tienda
trabajo/sospechoso/home/lucia/.ssh/authorized_keys
trabajo/sospechoso/root/.ssh/authorized_keys
trabajo/sospechoso/usr/local/lib/sincronizar.sh
```

**Of the files with a change nobody explains, `respaldo.sh` is missing.** Four with legitimate changes are missing too: they are from before August, or the file was deleted.

Ten files changed and there are thirteen changes. A job explains seven:

| File | Change | Job |
| --- | --- | --- |
| `/etc/tienda.conf` | The notices also go to Omar | T-31 |
| `/usr/local/bin/respaldo.sh` | Seven days instead of five | T-33 |
| `/usr/local/bin/reporte-semanal.sh` and its task in `/etc/cron.d/` | New: they count as two changes | T-34 |
| `/home/lucia/.ssh/authorized_keys` | The `7Q2M` key | T-36 |
| `/etc/cron.d/aviso-viejo` | It was deleted | T-38 |
| `/etc/sudoers.d/tienda` | Lucía can reload the shop | T-39 |

**Nobody explains the other six.** They are the four ways back in:

1. **An added key,** `K9XD`, in `lucia` and in `root`. In `lucia` it is next to the one from T-36, and its comment says `lucia@notebook`, the same as the real one. Anyone can write the comment.
2. **A scheduled task,** `sincronizar`, with the program it runs: two files.
3. **A `sudo` rule:** `lucia ALL=(ALL) NOPASSWD: ALL`, which allows everything without a password. It is below the legitimate rule.
4. **A line in `respaldo.sh`,** which adds the `K9XD` key to `root` every morning. That is why it appears there three times: it ran on the 15th, 16th and 17th.

**T-35 doesn't appear** because it updated programs in `/usr/bin` and other places that aren't in the folders. **What didn't change matters too:** the `W3PN` key is in both trees.

**The two dates of `respaldo.sh`.** The content one says `2027-05-20T15:10:00Z`, exactly that of T-33. The metadata one, `2027-08-14T22:55:18Z`, with the foreign session open. Someone set the first one back, so it would look like Iván's job. `touch` doesn't set the second one back. It doesn't prove what changed: `diff` showed that.

## 3. Remove, close and decide

- **`radio`: reinstall.** They had `root` permissions and nobody looked at the system programs, the boot files or the memory. They could have changed any of those things.
- **`club`: cleaning may be enough.** The account could write in two folders, and both were compared in full. So were the system programs, and the logs kept elsewhere show no further permissions. **Reinstalling is valid too:** it is more cautious and costs more work. What isn't valid is choosing by what was found: a single foreign file doesn't say there is only one.

In `sospechoso/` all five open:

```text
Each way back, on trabajo/sospechoso
  the key they got in with                OPENS root
  a key nobody explains                   OPENS root (K9XD), lucia (K9XD)
  a task nobody explains                  RUNS */30 * * * * root /usr/local/lib/sincronizar.sh
  a sudo permission nobody explains       ALLOWS lucia: ALL, without a password
  tonight, when respaldo.sh runs          ADDS a key to root
```

In `reparado/`, with the seven legitimate changes and without touching the entry point:

```text
Each way back, on trabajo/reparado
  the key they got in with                OPENS root
  a key nobody explains                   no
  a task nobody explains                  no
  a sudo permission nobody explains       no
  tonight, when respaldo.sh runs          no
```

**They can come back anyway,** with every permission. Nothing they left remained, and the new machine would have been born with the same old door. You close it by removing one line from `root/.ssh/authorized_keys`, the one ending in `W3PN`. Iván's, `2B6H`, stays.

**Three files couldn't be copied whole:** Lucía's `authorized_keys`, the `sudo` rule and `respaldo.sh`. Each has a legitimate change and a foreign one. Copying them from `sospechoso/` brings the way back with them; leaving the one from `referencia/` loses a job. Starting from `sospechoso/` and removing is valid too: the checker looks at how it ended up, not where you started.

## 4. Four backups

| Backup | Opens | `integrity_check` | Altered data | Usable |
| --- | --- | --- | --- | --- |
| `copia-14` | Yes | `ok` | None: it matches the list and the log | **Yes** |
| `copia-15` | Yes | `ok` | Taza (mug): 600 | No |
| `copia-16` | No | Didn't answer | Not known | No |
| `copia-17` | Yes | `ok` | Taza: 600. Remera (T-shirt): 1,800. Disco de coplas (record): 1,200, because of operation 110 | No |

- **The first altered record is the price of the Taza,** in `copia-15`. It changed between 06:00 on the 14th and 06:00 on the 15th. The exact time isn't known: it didn't go through the log. It is reasonable to think it was while the session was open, from 22:40. That is a deduction.
- **The Cuaderno (notebook) at 5,500 isn't altered:** 105 explains it.
- **`copia-16` may have had good or bad data.** That it doesn't open doesn't say the intruder broke it.
- **Why trust `copia-14`?** It is from before the entry, it couldn't be changed from `tienda` and it matches a printed list.

## 5. A new database

- **Already there:** 101, 102 and 103. 103 is from 05:50, ten minutes before the backup.
- **Loaded:** 104, 105, 106, 108, 109, 111, 112, 113 and 114. 114 isn't in any backup: only in the log.
- **Not loaded:** 110. Lucía didn't do it, and it came from the foreign address.
- **Doubtful:** 107.

The sum: `copia-14` adds up to 80,000. The seven sales that are loaded are 16,000 + 22,000 + 1,200 + 12,000 + 2,400 + 9,500 + 8,000 = 71,100.

```text
nueva: integrity_check: ok
  1  Remera            18000
  2  Bolsa de tela      8000
  3  Cuaderno           5500
  4  Taza               6000
  5  Disco de coplas   12000
  6  Calco               900
  7  Gorra              9500
  sales: 14, from 97 to 114. Total: 151100
```

**`copia-17` also has 14 sales, and they aren't the same ones:** 107 is there and 114 is missing. That is why you compare the rows and the total, not just the number.

**108 is loaded at 600** because that is what was charged. Putting 6,000 would record money that never came in. 112 is the same. Those two people have to be talked to: Marta decides what to tell them, and it isn't fixed in the database.

## 6. Before opening

A possible report:

```text
doubtful: 107, three T-shirts for 54000, from the 14th at 23:05Z. That day's till still has to be counted, and someone has to see whether the T-shirts were collected
to_open: The W3PN key doesn't get in, tried from another machine; tienda is freshly installed and up to date, with what is in reparado/ on top; the prices are those on the list plus 105 and 111; Lucía gets in and records a test sale, and it is deleted
go_back_if: A key, a task or a permission appears that isn't on the list of jobs, or a price changes without its operation. It is isolated again and Iván raises the alert
watch_until: 2027-08-26T12:00Z. It includes seven nights of backups and one Monday report
```

- **107** isn't loaded, and it isn't erased from the story either. It is from when the foreign session was open, and it may also have been a cash sale.
- **Until when:** the backup runs every day at 06:00 and the report, on Mondays at 11:00. The first Monday after opening is the 23rd. Watching until before then also passes, with a question: that task would not have been seen running even once.

A possible log:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-08-18T13:00:00Z,2027-08-18T13:02:00Z,marta,decision,Reinstall tienda instead of cleaning it,"They got in as root and there are parts nobody looked at, such as the system programs",linea-de-tiempo.csv and alcance.txt,
2,2027-08-18T14:10:00Z,2027-08-18T14:12:00Z,ivan,accion,Take the W3PN key out of what will go onto the new machine,It is the key they got in with and nobody at the radio uses it,equipo.py regresos reparado: all five say no,
3,2027-08-18T16:30:00Z,2027-08-18T16:31:00Z,ivan,decision,Restore from copia-14,It is the last backup without altered data and it is from before the entry,base.py ver and copias.csv,
4,2027-08-18T17:15:00Z,2027-08-18T17:16:00Z,ivan,accion,Load nine operations into the new database,They are confirmed and weren't in copia-14,decisiones.csv,
5,2027-08-18T17:20:00Z,2027-08-18T17:22:00Z,ivan,pregunta,Did sale 107 happen?,It has no recorded payment and that day's till wasn't counted,confirmaciones.csv,
```

**What this doesn't prove.** The checker looked at folders and a database. It installed nothing, tried no connections and doesn't say who got in or what they took.

## 7. The tool library

1. **That the reference is from after the entry.** It was stored almost eleven hours later: whatever they left that night is on both sides, and `diff` doesn't show it. The `inventario` task is on the list, and it is worth reading it to see whether that is all it does. The `soporte@remoto` key is the same on both sides and nobody knows it: not having changed doesn't explain it.
2. **Reinstall.** With `sudo` for everything, the intruder could act as `root`. The system programs weren't reviewed, and there is no earlier reference. The configuration is built again, and it has to be possible to explain every line.
3. **The one from 3 September.** It is from before the entry, and the deposit is the right one. The first altered record appears in the one from the 4th. It isn't known what the one from the 5th had. The one from the 6th is well formed, and the deposit is wrong.
4. - **200:** it is already in the backup from the 3rd.
   - **201:** it is loaded.
   - **202:** doubtful. It is from after they had got in and has no signature. Someone has to look at the shelf.
   - **203:** it is loaded. It is from after the entry, and the signed card confirms it.
5. **With the `mostrador` password,** which nobody changed. And with the `soporte@remoto` key, if it comes back with the configuration.
6. For example. **To open:** the old `mostrador` password doesn't get in, and only Carla's key is in `root`'s `authorized_keys`. **Go back:** a deposit that changes without its operation; Carla isolates the machine. **Watch:** one week, until 14 September at 12:00 UTC, if it opens on the 7th, and `inventario` must have run at least once.

## The missing machine from the second reading

**`sonido`: reinstall.** The account is ordinary in name, but it can use `sudo` for everything: the intruder could act as `root`. Looking at its whole folder isn't enough, because that wasn't all they could change.

## The nursery from the third reading

**From Tuesday's backup:** it is the last one with lavender at 900, and it is from before the entry. **Load** the sale from Tuesday at 10:00, which has its payment and is later than that backup. **Note as doubtful** the one from Wednesday at 2:00, with what is missing to settle it. Wednesday's gives `ok` and is no use: the check doesn't know how much lavender costs.
