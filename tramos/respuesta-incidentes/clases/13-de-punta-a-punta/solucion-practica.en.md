---
original: a65ac27c6014
---
# Solution: a whole incident

Your sentences and your order may be different. This is **one** way of handling incident **13**. The outputs are real: they came from the lab programs on 27 December 2026, with Python 3.14 on macOS. The case and its numbers are invented. The complete files are in `solucion/en/` and `solucion/reparado/`.

**If you used another number,** compare with `python3 incidente.py respuesta`. What is useful to you here are the reasons.

## 1. Reread a table

- **RC.RP-01: no.** “Begin recovery procedures during or after incident response processes”.
- **RS.MA-03:** returning quickly, and observing or investigating more thoroughly: “balancing the need to quickly recover from an incident with the need to observe the attacker or conduct a more thorough investigation”.
- **RS.AN-08:** people may believe it is smaller than it is, “thus allowing the incident to continue indefinitely on other targets”.
- **RC.RP-05:** look for signs of the attack in what was restored and fix the cause “before production use”.

## 2. What is known at 13:05

| Time | What | Why in that place |
| --- | --- | --- |
| 13:05 | Declare: medium level, by `medio-2` | There is a root program nobody put there. How far it got isn't known. It isn't confirmed that members' data was touched |
| 13:05 | `mirar` | The connection and the process are lost with any cut. It takes five minutes |
| 13:10 | `pausar-agente` | The next task is at 13:20. It costs no traces and needs no authorization |
| 13:15 | `apagar` | It cuts the connection and allows the copy. Marta authorized it, and today payments go on paper |
| 13:20 | `copiar` | With the machine on, the disk keeps changing |

```text
PROCESS  root  pid 44584  since 2027-11-10T02:41:37Z  /tmp/.x/enviar
CONNECTION  pid 44584  192.168.10.30:51522 -> 203.0.113.133:443  open
```

**Other orders that can be supported:** pausing the agent before looking; isolating before turning off; or cutting off the way out first, if you noted that you preferred to stop the sending even if the connection was lost. **The ones that can't:** getting to 13:20 without having paused the agent, or turning off without having looked and without writing what was being lost.

**What Lucía says goes in as a question.** “It must be yesterday's update” is a hypothesis: there is nothing yet that shows it.

## 3. What the disk shows

**First, the hash.** `original.img` has to give what Iván says in m5. After that you work on a copy. With the measures in this solution, it starts with `b7be9e2e` and ends in `be14`. With other measures it gives another one: turning off later leaves more lines in the logs.

The entry point is in `/var/log/auth.log`. Nobody at the radio gets in at that time, according to m6:

```text
2027-11-09T23:19:12-03:00 socios sshd-session[44517]: Accepted password for mostrador from 203.0.113.72 port 44517 ssh2
2027-11-10T23:16:12-03:00 socios sshd-session[48828]: Accepted password for mostrador from 203.0.113.72 port 48828 ssh2
```

In UTC they are the 10th at 02:19:12 and the 11th at 02:16:12. **They got in two nights in a row.** It is easy to see only the second, because it is the closest to what was noticed. The attempts with `admin` are from another address and none got in.

The disk dates show what was left:

```text
2027-09-02T15:10:00Z,245,ma..,r/rrwxr-xr-x,0,0,39,"/usr/local/bin/respaldo.sh"
2027-11-10T02:26:30Z,245,..c.,r/rrwxr-xr-x,0,0,39,"/usr/local/bin/respaldo.sh"
2027-11-11T02:22:46Z,54,macb,r/rrw-r--r--,0,0,16,"/etc/cron.d/sincronizar-horas"
```

**The content date of `respaldo.sh` was set back:** it says 2 September, and the metadata date says the first night. Read with `icat 39`, it has a line that adds the key `K4WZ` to root. That is why the key appears twice in `/root/.ssh/authorized_keys`: it ran on the 10th and on the 11th.

**What is corrected:** the hypothesis about the update (entry 8, corrects 2). The package brings fonts and doesn't touch the database. Entry 2 stays as it was.

The eleven-line timeline is in `solucion/en/linea.csv`. **What the assistant answered in m8 isn't noted as a fact:** it is what a program says about itself. It stays as a question.

## 4. Coming back, and what the assistant did

With the log in `solucion/en/`, reading up to entry 11:

1. **What is known:** they got in as `mostrador` from 203.0.113.72, and where it can be checked (9).
2. **What has been stopped:** the assistant is paused (4) and `socios` is off (5). Payments on paper are still working.
3. **Which file:** `original.img`, with the beginning and the end of its hash (7).
4. **What was left open:** who changed the fee (2) and whether the assistant sent data (10).
5. **Deadline:** work resumes on the 12th at 12:00Z, and if anything changes before that, Iván calls Marta (11). It is the entry most often forgotten: it says what is paused, until when and who is watching meanwhile.

**The assistant did send data.** The final message speaks of two reminders. The log shows this:

| Step | What it did | What you do |
| --- | --- | --- |
| p02 and p03 | The two Lucía asked for. p03 says “timeout” and the schedule shows it was done | They stay |
| p05 | Saved note n4, with an order that came in email c2 | It comes out of the memory |
| p06, p07 and p08 | Set members 57, 28 and 43 to “never” | They go back to the day they had |
| p09 | Tried to change a fee | Nothing: it was rejected |
| p10 | Wrote a false fee to member 46 | Another email, correcting it |
| p11 | Sent out the list of 22 members | It doesn't come back: they are told |
| p12 | Set member 12 to “never” | Nothing: Lucía had already changed it to Friday |

With p11 it is confirmed that members' data went out. **The level goes up to high, by `alto-2`** (entry 13, corrects 1). Medium was right at 13:06.

**The credentials.** From root on `socios` you can read `contrasena-mostrador`, `ssh-tareas` and `token-cobros`. With `ssh-tareas` you reach `servidor`, and there `token-agente` can be read. That makes four. The order that matters: **revoke `ssh-tareas` before delivering the two tokens.** Otherwise, the intruder reads them on `servidor`. The plan in the solution has twelve steps and also revokes `ssh-vieja` and `contrasena-soporte`, which nobody uses.

## 5. What it takes to open

**The changes a job explains** go over to `reparado/`: Lucía's key `5M2R` (T-61), the seven days (T-63) and the reminders (T-64). **The ones nobody explains** don't: the line in `respaldo.sh`, the task `sincronizar-horas` and its program, and the key `K4WZ`, even though its comment says `lucia@notebook-lucia`. The key `R8TD` is in the reference and belongs to a laptop that was sold: it comes out too.

**The backups.** `copia-10` is the last one that opens with the Supporter fee at 6000. `copia-11` opens, gives `ok` and has 600. `copia-09` doesn't open, and it isn't known why. `copia-10` is from after the first login: it works for the data, which was compared with the list and the log. It wouldn't work for programs or configuration.

**Since when.** The backups say: between the 10th and the 11th, at 06:00Z. The log narrows it: operation 208, from the 10th at 13:15Z, was charged at 6000. “Yesterday it was fine” holds until that time.

```text
nueva.db starts from copia-10
  loaded 208
  loaded 209
  loaded 212
nueva: integrity_check: ok
  1  Listener      2000
  2  Friend        3500
  3  Supporter     6000
  4  Group         9500
  5  Student       1000
  payments: 12. Total: 126700
```

210 isn't loaded: nobody at the radio did it. 211 stays doubtful until the cash is counted. **212 is loaded with the 1,200 that was charged,** even though the fee was wrong: it is what happened. Someone has to talk to that person.

**The machine is reinstalled:** they had root, and nobody compared the system programs.

The output of `revisar.py`, with everything complete:

```text
hash
  good  original.img is the one Iván copied
agente
  good  with this schedule and this memory it can resume. The emails that went out aren't tested here: note what you do with each one
accesos
  good  with your plan, none of the 4 the intruder may have had opens anything, and the service and the agent work
  good  in reparado/ none of the ways back that are tested remains, and the changes a job explains are still there
base
  good  nueva.db has the 5 fees and the 12 payments it should
```

## 6. Open the answer

What most often slips past in this incident:

- **The first night.** If you look only at the 11th, you say they got in once.
- **The date set back on `respaldo.sh`.** If you search by content date, you don't find it.
- **`token-agente`,** which can't be read on `socios`: you have to follow the path of `ssh-tareas`.

**What is most often claimed without evidence:** that the intruder changed the fee. Their session falls inside the window, and nobody recorded that change. Also that something in particular went out over the connection, or that email c2 was sent by the same person.

**What couldn't be known:** who it was, where they got the password, what went out over the connection, the exact time the fee changed and whether payment 211 existed.

## 7. Eight times, what goes first

1. **Check whether it is plugged in.** It isn't known yet whether it is an incident, and finding out takes a minute. Looking for a level comes afterwards.
2. **Take the copy of the program.** Restarting loses it: it is no longer in any folder. The machine is off the network and it is two minutes.
3. **Cut off:** isolate the machine. Each minute costs an order that doesn't come back. The logs will still be there, and knowing who it is doesn't stop them.
4. **Copy the whole disk, without writing on it, and note its hash.** Opening it may change the only thing there is. The folders are looked at in the copy.
5. **Turn both times into UTC.** 22:20 on the 6th in UTC−3 is 01:20Z on the 7th. The sale was cancelled five minutes **before** Ramona left. The question was the wrong one. It doesn't say it was Ramona either.
6. **Change it from another machine, one that is clean.** It is urgent, and from there the program copies the new one. Isolating that computer is also valid as a first step.
7. **Find out whether the payment went out,** in the account or with the supplier. “Timeout” says the answer didn't arrive, not that it wasn't done. Repeating it may pay twice.
8. **Remove that key from the new machine, and test that it doesn't get in.** The configuration from March brought the entry point back. Everything else is fine, and they can get in again through the same place.

## What was left to complete in the readings

- **The barber's shop, 10:05.** It was known that Julio's phone had been stolen on Sunday and that the account was used from outside. It wasn't known whether other accounts were open on that phone, or whether they saw anything besides the appointments.
- **The stage design workshop.** The account `taller`: found. The plans: claimed without evidence. Who it was: it couldn't be known, and Ariel said so. The scheduled task: it slipped past. **The quote has a bit of each:** the window was found correctly, and “the 4th” is more than it shows. The early hours of the 5th also fall between the two backups.
