---
original: 952688c51387
---
# Solution: the early hours at the booth

Your sentences and your choice of lines may be different. The image is the same for everyone, so the inodes, the times and the hashes have to match. Those in parts 3 and 6 come from a real run of Sleuth Kit 4.12.1 on Debian 13, from 27 December 2026, which is complete in `ejemplo/sleuthkit.txt`. With `leer.py` they are the same.

## 1. Read about the tools

- **`fls -m`** writes the names and the dates in the format `mactime` reads, to build a timeline.
- **`-y`** shows the dates in ISO 8601 format. The manual warns that `-z` “Does not work with -y”: with `-y`, the times always come out in UTC.
- **The five places:** `.bash_history`; the files created, changed or read recently; the programs someone installed, looked at with `strings`; the logs in `/var/log/`, and what can be recovered of what was deleted.
- **The creation of the first suspicious files** usually coincides with the logs that show the intrusion. That is what you are going to do: compare files and logs.

## 2. Receive the image

The three hashes are the one in `imagen/cabina.sha256`. That they match says your copy is the same as the image you were given. It doesn't say the machine was intact before.

## 3. All the dates, in order

```text
$ cut -c1-16 trabajo/cronologia.csv | sort | uniq -c | sort -rn | head -n 4
    184 2027-06-23T09:40
    180 2027-06-10T15:00
     22 2027-05-03T13:00
      6 2027-06-23T09:00
```

The minute with most lines is the update, four hours after what we are looking for. A lot of movement isn't the same as a lot of importance. The 180 lines from 10 June are **the same files**: that is the content date the package brought. The six at 09:00 are reads of the schedule files, one second after a launch of `actualizar.sh`. That task or another program could have read them: the date doesn't say which. It is valid as a line too.

```text
$ grep actualizar.sh trabajo/cronologia.csv
2025-03-10T12:00:00Z,161,m...,r/rrwxr-xr-x,1000,1000,22,"/home/turno/.cache/actualizar.sh"
2027-06-23T05:20:31Z,161,...b,r/rrwxr-xr-x,1000,1000,22,"/home/turno/.cache/actualizar.sh"
2027-06-23T05:21:50Z,161,..c.,r/rrwxr-xr-x,1000,1000,22,"/home/turno/.cache/actualizar.sh"
2027-06-23T05:30:01Z,161,.a..,r/rrwxr-xr-x,1000,1000,22,"/home/turno/.cache/actualizar.sh"
```

The content says March 2025 and the creation, June 2027. The file wasn't on this disk in 2025. A copy that keeps dates leaves that too; here, the history shows something else.

## 4. What the logs say

- **`auth.log` and `cron.log` say their time zone:** each time ends in `-03:00`. **`dpkg.log` and `cambios.txt` don't say it.** **`.bash_history` has no times**; the list of tasks doesn't say when it was written either.
- **The two clues:** `/etc/localtime` points to `America/Argentina/Buenos_Aires`, three hours behind UTC. And `dpkg.log` says 06:40:05 for the same thing the file dates put at 09:40:05Z.
- **The update** started at 06:40:05 local time: `2027-06-23T09:40:05Z`.

## 5. Ten lines

A submission that passes the checker:

```csv
numero,hora,hecho,fuente,cita,se_deduce,falta
1,2027-06-23T05:12:40Z,A login to turno from 203.0.113.45 fails,/var/log/auth.log,Failed password for turno from 203.0.113.45 port 40112 ssh2,It is the first trace from those early hours in these sources,Who was using that address
2,2027-06-23T05:13:05Z,Someone comes in with turno's password from that address,/var/log/auth.log,Accepted password for turno from 203.0.113.45,It could all have started here: nobody from the station used the machine that night,Where they got the password from
3,2027-06-23T05:20:31Z,actualizar.sh is created,dates,/home/turno/.cache/actualizar.sh,Whoever came in could have created it: the session was open,Who created it: the date doesn't say
4,no time,A command that sets the content date to 2025 is typed,/home/turno/.bash_history,"touch -d ""2025-03-10 09:00"" .cache/actualizar.sh",The 2025 date is no use for placing that file,When it was typed and in which session
5,2027-06-23T05:21:50Z,The metadata of actualizar.sh changes,dates,/home/turno/.cache/actualizar.sh,It could be the effect of that command: touch sets back the content date and not this one,What changed: this date keeps only the last time
6,2027-06-23T05:24:02Z,The list of tasks of turno is replaced,/var/log/cron.log,crontab[1894]: (turno) REPLACE (turno),It could be so that the file runs on its own every fifteen minutes,What the previous list said
7,2027-06-23T05:30:01Z,actualizar.sh is launched for the first time,/var/log/cron.log,CRON[1901]: (turno) CMD (/home/turno/.cache/actualizar.sh),It went on every fifteen minutes until the machine was shut down,What it did: the log says it was launched and nothing else
8,2027-06-23T05:41:10Z,That session is closed,/var/log/auth.log,sshd-session[1821]: pam_unix(sshd:session): session closed for user turno,It lasted 28 minutes. There is no other login in the log afterwards,Whether they came back another way
9,2027-06-23T09:40:05Z,The update of iconos-cabina starts,/var/log/dpkg.log,upgrade iconos-cabina:all 2.1-1 2.2-1,It explains the 180 files in that minute. The log is in local time,Who asked for it
10,2027-06-23T11:04:44Z,miercoles.txt is saved for the last time,dates,/home/turno/programacion/miercoles.txt,It could be Lucía's correction: she noted it a minute later,At what time the change she found was made
```

- **Line 4** goes there because the file already existed at 05:20:31, and its metadata changed at 05:21:50. It is a deduction. `between 2027-06-23T05:20:31Z and 2027-06-23T05:21:50Z` is valid too.
- **Line 10** shows the second edit. The first is deduced from Lucía's notes: on the 22nd at 18:10 the times were fine, and on the 23rd at 08:05 one was wrong. In the history, someone opened that file with `nano`. The disk doesn't keep what time that was.
- **Other choices that are valid:** the second failure, at 05:12:47Z; the creation of `/var/spool/cron/crontabs/turno`, at 05:24:02Z; Lucía's note, at 11:05Z; the date of `.bash_history`, at 05:41:10Z, or the shutdown, at 12:41:00Z.

## 6. The file nobody recognises

```text
ruta: /home/turno/.cache/actualizar.sh
inodo: 22
sha256: 4d31869d3fe04a16cac87a48a6fa24b074b82909d3beef673bad759f8731f7c0
guardado_en: sospechoso.txt
por_que: It was created during a session nobody from the station recognises, its content date is set back and a scheduled task launches it every fifteen minutes.
no_se_sabe: Who wrote it, what it did the times it was launched and whether there is another copy on another machine.
```

What is handed over is the file, this record and the hash of the image it came from. The hash makes it possible to check that whoever studies it receives the same one. It doesn't say it is harmful.

## 7. Five questions, and how the image was built

| | Can it be answered? | Answer | Lines |
| --- | --- | --- | --- |
| 1 | Yes | The failed login at 05:12:40Z, from 203.0.113.45. The 2025 date is older, but someone set it | 1, 4 |
| 2 | Yes | They could have come in over SSH, the connection for using another machine remotely, with `turno`'s password. After two failures, the log shows an accepted login | 1, 2 |
| 3 | Yes | `actualizar.sh` was created and the list of tasks was replaced: both have a time and fall within the session. `miercoles.txt` is less certain: the history says it was opened, and not when | 3, 5, 6, 10 |
| 4 | Yes | Nothing on this disk links them. The package log names the update, the package's list names the 180 files and the times fit. It was four hours after the session | 9 |
| 5 | **No** | They could have guessed it, seen it or got it from another service where it was reused. Two failures aren't enough to choose | 1, 2 |

**What would be needed for 5:** asking the people who use the account whether the password is reused somewhere else or whether they typed it into an odd page, and looking at those services' logs. It may not be known even then.

In 4, “nothing links them” isn't “the package is good”. The log says what was installed, not what it brings.

**The file you built by hand.** From `ejemplo/armar.txt`, with the dates in this order: access, content, metadata and creation.

```text
$ python3 leer.py fls trabajo/chica.img | grep nota
0|/nota.txt|13|r/rrw-rw-r--|1000|1000|5|1741608000|1741608000|1798346288|1798346288
$ date -u -d "2025-03-10 12:00" +%s
1741608000
$ /usr/sbin/debugfs -w -R "set_inode_field /nota.txt ctime @1741608000" trabajo/chica.img
debugfs 1.47.2 (1-Jan-2025)
$ python3 leer.py fls trabajo/chica.img | grep nota
0|/nota.txt|13|r/rrw-rw-r--|1000|1000|5|1741608000|1741608000|1741608000|1798346288
```

- **At first**, only the access and content dates are from 2025. `touch` changed those two, and `mke2fs -d` kept them. The other two are from the moment the image was built.
- **After `debugfs`**, the metadata date is from 2025 too.
- **`touch` isn't enough** because the metadata date is set by the system every time the file changes, also when what changes is another date.
- **On trusting it:** it is harder to fake than the content date, and it isn't impossible. Whoever can write directly to the disk sets it wherever they like. That is why each time is compared with another source.

## 8. Another night

| Time | Fact | Source |
| --- | --- | --- |
| 2027-04-13T22:10:00Z | Last time the content `precios.csv` has today was written | Content date |
| 2027-04-14T06:58:20Z | `ventas` comes in from 198.51.100.7 | `auth.log`, 01:58:20 in Lima |
| 2027-04-14T07:05:10Z | The update of `fuentes-letra` starts | `dpkg.log`, 02:05:10 with no time zone |
| 2027-04-14T07:05:12Z | 96 files of that package change | Dates |
| 2027-04-14T07:11:37Z | The metadata of `precios.csv` changes | Metadata date |
| No time | `mv precios-nuevos.csv precios.csv` | History |
| 2027-04-14T07:20:44Z | The session is closed | `auth.log` |

**What you answer.** The list could have been put in place at 07:11:37Z, with the session open: `mv` changes a file's name, and that moves the metadata date and not the content one. The content is older than the session: going by its date, it was written about nine hours before. **It isn't right to say that someone edited the prices that night.**

**What can't be known with this:**

- who used `ventas`, or whether that login was an outsider's: it may be someone from the cooperative working from somewhere else;
- who wrote the content, or whether that content date is true;
- whether the `mv` in the history is from that session;
- what the previous list said.

The update fell in the middle of the session. That doesn't link it to the prices: it explains the 96 files, and you would have to ask who requested it.

## The row that was missing in the second reading

**`2027-05-11T17:32:00Z`.** The package log is in local time, three hours behind UTC: you add three to 14:32.
