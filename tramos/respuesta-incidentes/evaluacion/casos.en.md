---
original: 507d8da0a411
---

# Cases to validate yourself in Incident response and digital forensics

Two cases, each with its variant. All of them are **fictional** and none comes from the classes: they mix what you saw from class 1 to class 8. No case tells you which class applies. Choosing it is part of the work.

**They are solved on paper.** You do not need to open a terminal. The organizations, the people, the logs, the keys and the hashes are invented, and the internet addresses are among those reserved for examples. The [README](README.md) says what we actually ran and what we did not.

**File names, account names and logs are left in Spanish**, as in the classes. Each case explains the words you need.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes, without searching and without help**, in writing or out loud while recording yourself. The questions go in order: answer each one before reading what comes next, because each part tells how the case went on. Allow between 100 and 150 minutes to answer and about 25 to check; it is an estimate, not a limit. You can do it over two days: questions 1 to 3 on one and 4 to 6 on another. Compare only when you finish all six.
2. **Write down your confidence.** Before comparing, give each question a number from 1 (very little) to 5 (a lot).
3. **Compare and tick.** In “To compare”, first read only the data for questions 4 and 5. Stop there and write whether you were right and which assumption failed. Then read the rest and tick the [checklist](lista.md) with your own sentence next to each box.
4. **Another day, the variant.** Without looking at the earlier one, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. The damage, the path and the decision change: do not expect the same answer.

If a criterion stays at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed.

Each case has six questions, one per criterion on the checklist. Anything you need that was not covered in the classes is explained in the case.

## Once, hands on

The final assessment also has a part on your computer, with the scene your project builds. You do it once, when the project is finished, without help and offline. The tools you already have and their manuals are allowed.

1. Ask your project's generator for a new scene, with a number the program chooses and does not show you. If you did class 13, its program works too.
2. Compute the hash of the image. Declare the incident, open the log, decide what you stop and write down what is lost.
3. Reconstruct five facts with their source, and write what cannot be known.
4. Put the credential changes in order, choose the backup and decide whether cleaning is enough or a reinstall is needed.
5. **Before each command and each decision, write down what you expect to see.**
6. Check: compare each prediction with what came out, compute the hash again, run the access test and only then open the saved answer. Write what you found, what slipped past you and what you claimed without evidence.

This part is marked by the scene itself. It has no checklist and adds no condition to the [rule](README.md).

## What holds for all four cases

- **Times** are in UTC, unless a log says otherwise. The clocks are right, except in question 6 if it says so.
- **The organization's sheet.** It is the same in all four cases, and it was written beforehand:

  | Level | Row | What is seen | Reviewed, at most, every |
  |---|---|---|---|
  | High | alto-1 | The main work cannot be done | 20 minutes |
  | | alto-2 | It has been confirmed that people's data went out | 20 minutes |
  | | alto-3 | Data that has no backup is being lost | 20 minutes |
  | Medium | medio-1 | Work goes on, with wrong data that someone has to fix | 45 minutes |
  | Low | bajo-1 | Something is wrong and none of the other rows is met | 3 hours |

  Whoever runs the organization authorizes the cuts. If they do not answer within 15 minutes, whoever leads the incident decides. Nobody decides alone about their own account. Each piece of work is written in a **notebook** before it is done.
- **The six measures.** Pausing the agent; suspending an account, which also closes its sessions; cutting a machine's outbound traffic to the internet, which does not stop what comes in from outside or the inside network; isolating it from every network; shutting it down cleanly, and pulling the power.
- **The traces.** On these machines, `/tmp` lives in memory and the system log is kept on the disk, unless the case says otherwise.
- **The log** (*bitácora*) has nine columns: `numero` (number), `hora_hecho` (time of the fact), `hora_anotado` (time noted), `quien` (who), `tipo` (type), `que` (what), `motivo` (reason), `evidencia` (evidence) and `corrige` (corrects). In `tipo` you put `hecho` (fact), `decision`, `accion` (action) or `pregunta` (question). Messages are cited as `m1`, `m2`.
- **File dates.** In `cronologia` (the file timeline), `m` is content, `a` access, `c` metadata and `b` creation. A dot means that date is a different one.
- **Fingerprints.** `SHA256:…` in a login identifies the SSH key used to get in. Two equal fingerprints are the same key. Hashes are cut short: if the beginning looks the same, they are the same in full.
- **Credential plans.** Each step takes five minutes. First the change is made and, straight away, whoever got in acts: they use everything they have, read everything they can reach and keep what they read. `crear` (create) makes a new one and the old one still works; `entregar` (deliver) gives it to whoever uses it; `anular` (revoke) makes the old one stop working; `cambiar` (change) a password does all three together; `cerrar` (close) ends that account's sessions. An account that cannot use `sudo` does not read what only `root` can read.
- **The backups and the operations record.** They are on another machine. From the affected machine backups can be added, but the ones already there cannot be changed or deleted.

---

## Case A · The basket factory

Three people work at a basket factory: Eulalia, who runs it; Fabio, who maintains the computers, and Zulma, who takes the orders. The computer `ventanilla` (service window) stores the order database and shows it on a page that opens only from the factory's network. It is Tuesday 9 March 2027.

```text
m1  14:05  Zulma    Six of the orders going out today have the quantity changed: they asked for 4 baskets and say 40.
m2  14:11  Fabio    There is no work on orders in the notebook. The changes were made with the ventas account.
                    The first one is from 13:28.
m3  14:13  Eulalia  Fabio, will you take charge?
m4  14:15  Fabio    Yes, I'm leading from now on.
```

The account `ventas` means “sales”. At 14:15 the log has three entries: 1 with the fact in m1; 2 with the one in m2, “The first change is from 13:28”, and 3 with the decision in m4, “Fabio leads”. Then these messages arrive:

```text
m5  14:18  Fabio    I'm copying the page's log to my computer now.
m6  14:29  Zulma    I forgot: at 12:52 ventanilla stopped responding for a while.
m7  14:33  Fabio    I haven't copied anything yet, I got stuck on the phone.
m8  14:35  Fabio    I misread it: the first change is from 13:08, not 13:28.
m9  14:38  Fabio    A program on ventanilla is sending customer records to the internet, with name and address.
                    The router's log says so. 300 out of 1,100 so far, about 15 a minute.
```

1. **Declare and write down.** (a) Write the 14:15 declaration, with its six facts and the row that supports it, and say whether there is anything that explains what is happening. (b) Write the log entries for m5, m6, m7 and m8, with their nine columns. (c) What changes in the declaration with m9, and what does not?

**It is 14:38.** The program is called `avisador` (notifier). It is still running, and its file is no longer in any folder. It sends the records through a connection with 203.0.113.40. In `/tmp` there is a list it created. Zulma and two other people enter orders on `ventanilla` over the factory's network, and do not use the internet for that. Eulalia got on a plane: Fabio wrote to Eulalia at 14:20 and there is no answer. Zulma says: “Switch it off right now, so nothing else is lost”.

2. **Stop it.** Which measure do you take, and what do you do before and after taking it, in order? Say whether the damage is still going on and whether it can be repaired, what path it takes, what is lost, who is left unable to work, who authorizes it, how it is undone, at what time it is reviewed and what you look at to know that it worked. Answer Zulma.

**The next day.** Fabio isolated `ventanilla` at 18:00, shut it down and took out the disk. Fabio copied it on another computer:

| What | Time, 10 March | Hash |
|---|---|---|
| Original | 09:10 | `b41e…` |
| Copy | 10:25 | `b41e…` |
| Original | 10:50 | `b41e…` |

This came out of the copy. `/etc/localtime` points to `America/La_Paz`, four hours behind UTC. Since January the notebook has said “automatic update of `ventanilla`, every Tuesday morning”. `tipografias` means “typefaces”.

```text
auth.log    2027-03-09T08:41:17-04:00 ventanilla sshd-session[612]: Accepted publickey for ventas from 203.0.113.77 port 50122 ssh2: ED25519 SHA256:Kd7p…
cronologia  2027-03-09T12:44:05Z  macb  /home/ventas/.config/avisador.conf
cron.log    2027-03-09T08:47:30-04:00 ventanilla crontab[655]: (ventas) REPLACE (ventas)
dpkg.log    2027-03-09 08:52:11 upgrade tipografias:all 3.1 3.2
cronologia  2027-03-09T12:52:14Z  .acb  /usr/share/tipografias/titulos.ttf   (and 210 more files in that folder)
auth.log    2027-03-09T09:16:02-04:00 ventanilla sshd-session[612]: session closed for user ventas
cron.log    2027-03-09T10:18:01-04:00 ventanilla CRON[790]: (ventas) CMD (/home/ventas/.config/avisador)
```

3. **Reconstruct.** (a) Can the copy be used? Say what the three hashes show and something they do not show. (b) Write five facts in UTC, from oldest to newest, each with its source, what is deduced and what is missing. (c) Zulma points at the 211 files that changed in the same minute: “There's the attack”. What does that line really tell? (d) Eulalia asks at what time the scheduled task launched the program, and which records went out, one by one. Which can be answered with this disk and which cannot? What source would be needed?

**The credentials.** It is 18:30 on Tuesday: `ventanilla` is already isolated and there is no sign of odd use of the credentials. The service `despacho` (dispatch) runs on another machine, `galpon` (shed), and asks the shipping company for labels all day. Fabio works from `notebook-fabio`, which is clean, and can also use the keyboard of `galpon`. The key used to get into `ventanilla` is not in the table: it goes in question 5.

| Credential | Type | Who uses it | What it opens | Where it can be read from |
|---|---|---|---|---|
| `ssh-galpon` | SSH key | Zulma | `galpon`, with the `carga` account | `ventanilla`, with the `ventas` account |
| `contrasena-zulma` | Password | Zulma | The billing program | `ventanilla`, with the `ventas` account |
| `sesion-zulma` | Open session | Zulma | The billing program | `ventanilla`, with the `ventas` account |
| `token-envios` | Token | `despacho` | The shipping company's page | `galpon`, with the `carga` account |
| `clave-sueldos` | Password | The payroll program | The payroll database | `galpon`, only with `root` |
| `contrasena-eulalia` | Password | Eulalia | The billing program | Eulalia's phone |

The `carga` account cannot use `sudo`. Fabio proposes this plan:

```text
18:30  crear token-envios
18:35  entregar token-envios
18:40  anular token-envios
18:45  crear ssh-galpon
18:50  entregar ssh-galpon
18:55  anular ssh-galpon
19:00  cerrar sesion-zulma
19:05  cambiar contrasena-zulma
```

4. **The credentials.** (a) Which are exposed, and by what path? Why are the others not? (b) **Before correcting it**, write what you expect from Fabio's plan: after the 18:40 step and at the end, which of these three can whoever got in enter: `galpon`, the shipping page and the billing program? How many minutes does `despacho` stop for? (c) Write your order, which machine you do it from and why. Is it worth cutting the service? (d) How do you check that it came out right?

**Opening again.** The `ventas` account cannot use `sudo`. It writes to `/home/ventas` and to `/srv/pedidos`, where the database and the page's programs are. The logs are copied as they are written to `archivo`, another machine, and do not show that more permissions were obtained. Fabio compared `/home/ventas` and that account's scheduled tasks with a reference from January, kept elsewhere, and saw two differences: `avisador.conf` and a new line in the scheduled tasks. No work explains them. In `authorized_keys`, the same on both sides, there are two keys:

| Comment | Fingerprint | What is known |
|---|---|---|
| `zulma@casa` | `SHA256:p0Xc…` | It is Zulma's |
| `fletero@viejo` | `SHA256:Kd7p…` | From a haulier (*fletero*) that stopped working for the factory in 2025 |

Fabio says: “I'll take out those two things and we open”. The database backups are from 17:30, and the printed price list matches all of them:

| Backup | `integrity_check` | What it has |
|---|---|---|
| 7 March | `ok` | 136 orders. Every quantity has its operation |
| 8 March | `ok` | 140 orders for 512,400 in total. Every quantity has its operation |
| 9 March | `ok` | Six orders say 40 baskets, and their original operation says 4 |

| Operation | Time | What | What is known |
|---|---|---|---|
| 71 | 8 March, 16:20 | Order for 28,800 | Paid |
| 72 | 9 March, 11:30 | Order for 9,000 | Paid |
| 73 | 9 March, 13:08 to 13:15 | Six orders go from 4 to 40 baskets | `ventas` account, from 203.0.113.77. The six customers say they asked for 4 |
| 74 | 9 March, 15:30 | Order for 7,200 | Paid |
| 75 | 9 March, 17:05 | Order for 6,300 | Not paid. The customer exists and has not answered yet |

5. **Go back to work.** (a) What was left behind, and how did they get in? What do you answer Fabio? (b) Is cleaning enough, or is a reinstall needed? Say it from the permissions whoever got in had and from what was not reviewed. (c) Which backup do you restore from, and why not from the newest? (d) What do you do with each of the five operations? **Write how many orders the new database will have and how much they will add up to**, and where you get it from.
6. **Two earlier stages.** **(a)** From *Detection and security operations*: Fabio compares that day's clocks. The one on `ventanilla` is 35 seconds ahead, with a margin of ±4. The router's is 20 seconds behind, with ±6. `ventanilla` recorded that it launched the program at 14:18:01. The router recorded the first record going out at 14:17:12. Is it known which happened first? **(b)** From *System security and identity*: the haulier only needed to run `/srv/pedidos/etiquetas.sh`, until the end of 2025. Which three options would you have put in front of its key in `authorized_keys`, and what does each one limit? Which one would have stopped the March login?

### To compare (A)

**Data for questions 4 and 5.** It came from running the plan with a program that follows the rules for plans, and from loading the operations into a SQLite database.

```text
What whoever got in can open       after 18:40            at the end
galpon, with the carga account         yes                    no
the shipping page                      yes                    yes
the billing program                    yes                    yes

Minutes despacho stops for: 0
New database: 142 orders, 528,600 in total
```

Were you right? Explain the match or the difference. **Write it before reading on.**

- **Declare and write down.** **(a)** No work in the notebook explains it, and there is wrong data: it is an incident. For example: “**Known:** six orders going out today say 40 baskets and asked for 4; the changes were made with the `ventas` account. **Since:** the first is from 13:28. **Level:** medium, by medio-1. **Leads:** Fabio. **Next check:** 15:00. **To close:** the six orders with their quantity, no new change without its order, and knowing who used the account and how”. The check can be earlier. “Someone stole the key” does not go in: nobody has checked it. **(b)** One possible version:

  ```text
  4,2027-03-09T14:18:00Z,2027-03-09T14:18:00Z,fabio,decision,Copy the page's log to Fabio's computer,no consta,m5,
  5,2027-03-09T12:52:00Z,2027-03-09T14:29:00Z,zulma,hecho,ventanilla stopped responding for a while,,m6,
  6,2027-03-09T14:33:00Z,2027-03-09T14:33:00Z,fabio,hecho,The page's log has not been copied yet,,m7,
  7,2027-03-09T13:08:00Z,2027-03-09T14:35:00Z,fabio,hecho,The first change is from 13:08,,m8,2
  ```

  `no consta` means “not stated”. m5 is an announcement: it goes in as a decision, not as an action. In 6, `corrige` can be empty: the decision existed, and what was missing was doing it. Entry 2 is not touched. **(c)** It goes up to high, by alto-2: the router shows records with name and address going out. The check moves to 14:58 at the latest, and the closing criterion adds that nothing else goes out. Fabio still leads. The 14:15 level was not wrong: it was what was known. Class 1.
- **Stop it.** **Cut `ventanilla`'s outbound traffic to the internet, now.** The damage is still going on and cannot be repaired: a record that went out does not come back. It goes through the connection with 203.0.113.40. That is why you do not wait to collect anything; if someone else writes down the connection while Fabio cuts, so much the better. What the cut takes with it is that connection. It leaves nobody unable to work: orders are entered over the inside network. Fabio decides, because Eulalia has not answered for 18 minutes and the sheet says 15. It is undone by allowing the traffic again, and not before removing the program. It is reviewed at 14:58 or earlier. To know whether it worked, you look at the router: no more records should go out. **Afterwards**, with the program still alive: the list of connections, in case it is still there; the program, from `/proc/PID/exe`; the processes, and the list in `/tmp`. Everything is kept off the machine, with its hash. **To Zulma:** switching it off also stops it, but it takes away the program, which no longer has a file, and what is in `/tmp`, and leaves three people unable to enter orders. Isolating also stops it, and leaves them just as stuck. Classes 2 and 3.
- **Reconstruct.** **(a)** It can. The copy has the same content as the original at 09:10, and copying did not change it. They do not show that the disk was intact before 09:10, or that what its files say is true. **(b)** Five of these:

  | UTC | Fact | Source | What is deduced, and what is missing |
  |---|---|---|---|
  | 12:41:17 | `ventas` logs in from 203.0.113.77, with the key `Kd7p…` | `auth.log` | It could be whoever changed the orders. Missing: which person it was |
  | 12:44:05 | `avisador.conf` appears | Dates | That session could have left it. Missing: who created it |
  | 12:47:30 | The scheduled tasks of `ventas` change | `cron.log` | It could be to launch the program. Missing: what they said before |
  | 12:52:11 | `tipografias` is updated | `dpkg.log`, in local time | It explains the 211 files |
  | 13:16:02 | The session closes | `auth.log` | The order changes fall within it. Missing: what was done inside |
  | 14:18:01 | The scheduled task launches `avisador` | `cron.log` | The sending could have started there. Missing: whether it worked: the router tells |

  **(c)** It is the automatic Tuesday update: it is in `dpkg.log` three seconds earlier, and in the notebook since January. It happened during the session, and that alone does not tie it to whoever got in. It also explains why `ventanilla` did not respond at 12:52. **(d)** The time, yes: 14:18:01, from `cron.log`. Which records went out, no: this disk did not record it, and the router counts how many. You would need something that keeps what was sent, such as a network capture or a log from the program itself. The list in `/tmp`, if it was collected, may help. Classes 4 and 5.
- **The credentials.** **(a)** Four. On `ventanilla`, `ssh-galpon`, `contrasena-zulma` and `sesion-zulma` could be read. `ssh-galpon` opens `galpon` as `carga`, and there `token-envios` can be read. `clave-sueldos` is not: only `root` reads it. `contrasena-eulalia` is not: it is on Eulalia's phone. Seeing no odd use does not take them off the list. **(b)** The new token is stored on `galpon` at 18:35, when `ssh-galpon` still works: whoever got in reads it and keeps it. And at 19:00 the session is closed with the old password alive: they open another, which goes on after 19:05. **(c)** From `notebook-fabio` or the keyboard of `galpon`. An order that closes everything: create, deliver and revoke `ssh-galpon`; create, deliver and revoke `token-envios`; change `contrasena-zulma`; close `sesion-zulma`. Another one counts if the new token is delivered with `ssh-galpon` already revoked and the sessions are closed after the password. There is no need to cut: no damage is seen in progress, and this way `despacho` stops for 0 minutes. **(d)** The four old ones do not open, tested on your own systems; `despacho` and Zulma work with the new ones; `clave-sueldos` and `contrasena-eulalia` stay the same. Class 6.
- **Go back to work.** **(a)** They left `avisador.conf` and the scheduled task. They got in with `fletero@viejo`: its fingerprint, `Kd7p…`, is the one in the 12:41:17 login. The comparison does not mark it because it was already in the reference. **To Fabio:** with both things out, that key still gets in. It has to be removed. **(b)** It cannot be called clean yet. It is an ordinary account, and nobody compared `/srv/pedidos`, where that account could change the page's programs. Either that is reviewed in full, or you reinstall. Reinstalling is still the most prudent; what goes on top comes from the reference and without the haulier's key. **(c)** From the one on the 8th: it is the last before the first altered record, the one on the 9th at 13:08. The one on the 9th gives `ok` because the check looks at the form of the database, not at how many baskets someone asked for. **(d)** 71 is already there. 72 and 74 are loaded. 73 is not: it is known to be the intruder's, and it is written down. 75 is doubtful: it is not loaded, and you write down that the customer's answer is missing. The sum: 140 + 2 = **142 orders**, and 512,400 + 9,000 + 7,200 = **528,600**. Class 8.
- **Two earlier stages.** **(a)** No. Corrected, they are 14:17:26 (±4) on `ventanilla` and 14:17:32 (±6) on the router: clocks that run ahead are subtracted from and clocks that run behind are added to. They are 6 seconds apart, and the margins add up to 10. Uncorrected, it looked as if the record had gone out before the program was launched. Detection, class 13. **(b)** `command="/srv/pedidos/etiquetas.sh"` limits what is run; `restrict` takes away forwarding and the terminal, and `expiry-time="20251231"` limits until when it can be used to log in. The last one would have stopped the March 2027 login. The other two would have limited what could be done inside. System security and identity, class 4.

---

## Case A2 · Variant (another day) · The worm farm

A worm farm raises earthworms and delivers the compost they produce. Three people work there: Casilda, who runs it; Nahuel, who maintains the computers, and Perla, who organizes the deliveries. An AI agent, `repartidor` (delivery driver), puts together the next day's route every afternoon: it writes to the deliveries table and nothing else. The table, the agent and the model it uses are on the computer `oficina` (office). It is Tuesday 16 February 2027.

```text
m1  15:20  Perla    The orders page won't open.
m2  15:24  Nahuel   It's been in the notebook since yesterday: today, 15:00 to 16:00, I'm changing that page's disk.
m3  15:31  Perla    Something else: eight of tomorrow's deliveries have the address changed. Nothing in the notebook.
m4  15:36  Nahuel   I'm leading. repartidor is changing them: one every five minutes since 14:52, and still going.
                    The right addresses are in yesterday's backup and on the signed orders. The deliveries leave
                    tomorrow at 11:00.
```

At 15:36 the log has three entries: 1 with the fact in m3; 2 with the one in m4, and 3 with the decision “Nahuel leads”. Then these messages arrive:

```text
m5  15:40  Casilda  No route sheets are to be printed today.
m6  15:44  Perla    How odd: at 15:05 I looked at the table and they were all fine.
m7  15:50  Nahuel   I'll get the table's history in a while.
m8  15:52  Perla    I was wrong: at 15:05 I looked at this morning's printed sheet, not at the table.
m9  15:55  Nahuel   I have to go. Perla, will you lead?
m10 16:03  Perla    Yes, I'm leading from now on.
```

1. **Declare and write down.** (a) One of Perla's two reports is not an incident. Which one, and how do you know? For the other, write the 15:36 declaration, with its six facts and the row that supports it. (b) Write the log entries for m5, m6, m7, m8 and the change of who leads, with their nine columns. Who leads at 15:58? (c) Suppose that at 17:30 there are no new changes and all the addresses are right, and that nobody knows why the agent changed them. What changes in the declaration, and what does not? Is it closed?

**It is 16:05.** `repartidor` is still changing one address every five minutes: fifteen so far. Last month they checked two things. Pausing it stops it at once and **wipes what it has in memory**: the instructions it had loaded and its latest answers. Saving that first, on another machine, takes two minutes. Casilda left it in writing that Nahuel and Perla can pause it without asking. Perla and Casilda use `oficina` over the network to handle orders. Casilda says: “Take `oficina` off every network, and that's it”.

2. **Stop it.** Which measure do you take, and what do you do before and after taking it, in order? Say whether the damage is still going on and whether it can be repaired, what path it takes, what is lost, who is left unable to work, who authorizes it, how it is undone, at what time it is reviewed and what you look at to know that it worked. Answer Casilda.

**The next day.** A login record showed that someone had got into `oficina` in the early hours. Nahuel isolated it on Tuesday at 16:30, shut it down and copied the disk twice:

| What | Time, 17 February | Hash |
|---|---|---|
| Original | 08:05 | `e09a…` |
| Copy 1 | 08:50 | `e09a…` |
| Copy 2, on a USB stick | 09:40 | `517c…` |
| Original | 10:15 | `e09a…` |

`cmp -l` between the two copies shows a single line. This came out of the copy you chose. `/etc/localtime` points to `Europe/Madrid`, which in February is one hour ahead of UTC. `repartos` means “deliveries” and `notas-viejas`, “old notes”.

```text
auth.log       2027-02-16T02:12:48+01:00 oficina sshd-session[440]: Accepted password for repartos from 198.51.100.187 port 40812 ssh2
cronologia     2025-11-03T10:00:00Z  ma..  /home/repartos/agente/notas-viejas.txt
cronologia     2027-02-16T01:15:30Z  ..cb  /home/repartos/agente/notas-viejas.txt
cronologia     2027-02-16T01:19:02Z  m.c.  /home/repartos/.ssh/authorized_keys
.bash_history  cp -p n.txt agente/notas-viejas.txt        (from the repartos account, no times)
auth.log       2027-02-16T02:31:05+01:00 oficina sshd-session[440]: session closed for user repartos
cron.log       2027-02-16T15:50:01+01:00 oficina CRON[702]: (repartos) CMD (/home/repartos/agente/repartidor)
cronologia     2027-02-16T16:07:10Z  m.c.  /srv/repartos/repartos.db
```

`notas-viejas.txt` says: “All the deliveries on the north route go to 9 Camino del Sauce”.

3. **Reconstruct.** (a) Which copy do you use, and what do the hashes show? What does the `cmp` line tell you, and what does it not? (b) Write five facts in UTC, from oldest to newest, each with its source, what is deduced and what is missing. (c) Perla says: “Those notes are from 2025, they have nothing to do with it”. What do the four dates of `notas-viejas.txt` really tell? (d) Casilda asks which address they got in from, and who had told that person the password. Which can be answered with this disk and which cannot? What source would be needed?

**The credentials.** It is 17:00 on Tuesday. `oficina` is already isolated, `repartidor` is still paused and there is no sign of odd use of the credentials. The program `hoja-de-ruta` (route sheet) runs on another machine, `taller` (workshop), where nobody got in, and queries a map service all day. Nahuel works from `taller`, and from now on the daily backup also runs from there. The password used to get into `oficina` is not in the table: it goes in question 5.

| Credential | Type | Who uses it | What it opens | Where it can be read from |
|---|---|---|---|---|
| `clave-copias` | SSH key | The daily backup | `deposito`, with the `copias` account | `oficina`, with the `repartos` account |
| `token-mapa` | Token | `hoja-de-ruta` | The map service | `oficina`, with the `repartos` account, and `taller` |
| `contrasena-proveedor` | Password | Perla | The crate supplier's page | A file on `deposito`, which the `copias` account reads |
| `clave-nomina` | Password | The payroll program | The payroll database | `oficina`, only with `root` |
| `contrasena-casilda` | Password | Casilda | Casilda's email | Casilda's notebook |

The `repartos` account cannot use `sudo`. The supplier's page asks for the password every time: it leaves no open sessions. When Perla changes that password, the new one is saved in the same file. Nahuel proposes this plan:

```text
17:00  anular token-mapa
17:05  cambiar contrasena-proveedor
17:10  crear token-mapa
17:15  entregar token-mapa
17:20  crear clave-copias
17:25  entregar clave-copias
17:30  anular clave-copias
```

4. **The credentials.** (a) Which are exposed, and by what path? Why are the others not? (b) **Before correcting it**, write what you expect from Nahuel's plan: after the 17:15 step and at the end, which of these three can whoever got in enter: `deposito`, the map service and the supplier's page? How many minutes does `hoja-de-ruta` stop for? (c) Write your order, which machine you do it from and why. Is it worth cutting the service? (d) How do you check that it came out right?

**Opening again.** The `repartos` account writes only to `/home/repartos` and `/srv/repartos`. The logs are copied as they are written to `taller` and do not show that more permissions were obtained. Nahuel compared those two folders in full, and the account's scheduled tasks, with a reference from Monday, kept elsewhere. Nahuel also compared the system programs with hashes kept on `taller`: they are the same. `/tmp` was empty. This is what turned up:

| File | Difference |
|---|---|
| `agente/notas-viejas.txt` | It is new |
| `.ssh/authorized_keys` | A new line: `…Q7ZL perla@casa`. Perla's key, which was already there, ends in `…M2VB` |
| `agente/ordenar.sh` | It sorts the stops by neighbourhood, and before it was by time |
| `/srv/repartos/repartos.db` | The addresses `repartidor` changed and the deliveries entered on Tuesday |

In the notebook, job 31 says: “Sort the route sheet by neighbourhood”. Casilda says: “Put back Tuesday's backup, which is the newest and passes the check, and fix it by hand”. The database backups are from 16:20:

| Backup | `integrity_check` | What it has |
|---|---|---|
| 13 February | `ok` | 35 deliveries. All the addresses are the ones on the orders |
| 14 February | Does not open | |
| 15 February | `ok` | 38 deliveries for 1,450 kg in total. All the addresses are the ones on the orders |
| 16 February | `ok` | Sixteen addresses that are not the ones on their orders |

| Operation | Time | What | What is known |
|---|---|---|---|
| 310 | 15 February, 10:10 | Delivery of 40 kg | Signed order |
| 311 | 16 February, 09:15 | Delivery of 25 kg | Signed order |
| 312 | 16 February, 10:30 | Delivery of 80 kg | Not signed. The customer exists and has not answered yet |
| 313 | 16 February, 11:40 | Delivery of 60 kg | Signed order |
| 314 | 16 February, 14:52 to 16:07 | Sixteen address changes | `repartidor` made them. Nobody asked for them |

5. **Go back to work.** (a) What was left behind, and how did they get in? How do you close each thing? (b) Is cleaning enough, or is a reinstall needed? Say it from the permissions whoever got in had and from what was reviewed. (c) Which backup do you restore from? Answer Casilda. What can you say about the one from the 14th? (d) What do you do with each of the five operations? **Write how many deliveries the new database will have and how many kilos they will add up to**, and where you get it from.
6. **Two earlier stages.** **(a)** From *Detection and security operations*: Nahuel tries out a rule that warns when an address is changed without permission. In the trial it warned on 18 of 20 changes without permission and, by mistake, on 3 of 100 normal ones. In a month there are 2,010 changes, and 10 are without permission. If it behaves the same way, how many warnings will it give, and what share will be true? Why is it so different from the trial? **(b)** From *System security and identity*: on `taller`, `/etc/mapa.conf` changed, and the audit log has this. Perla says: “It was root, so it didn't come from anybody's account”. What do you answer, what ties the three lines together and what do they not prove?

   ```text
   type=LOGIN    ...:71) : pid=820 uid=root old-auid=unset auid=nahuel ses=4 res=yes
   type=USER_CMD ...:83) : pid=861 uid=nahuel auid=nahuel ses=4 cmd=tee /etc/mapa.conf
   type=SYSCALL  ...:86) : syscall=openat success=yes ppid=865 pid=866 auid=nahuel uid=root ses=4 comm=tee
   ```

### To compare (A2)

**Data for questions 4 and 5.** It came from running the plan with a program that follows the rules for plans, and from loading the operations into a SQLite database.

```text
What whoever got in can open       after 17:15            at the end
deposito, with the copias account      yes                    no
the map service                        no                     no
the supplier's page                    yes                    yes

Minutes hoja-de-ruta stops for: 15
New database: 40 deliveries, 1,535 kg in total
```

Were you right? Explain the match or the difference. **Write it before reading on.**

- **Declare and write down.** **(a)** The page that will not open is not an incident: the notebook had said so since the day before, with the time. The addresses are. For example: “**Known:** `repartidor` changed eight or more addresses in tomorrow's deliveries, one every five minutes, and is still going. **Since:** 14:52. **Level:** medium, by medio-1. **Leads:** Nahuel. **Next check:** 16:15. **To close:** all the addresses as on the orders, no new change without its order, and knowing why it made them”. **(b)** One possible version:

  ```text
  4,2027-02-16T15:40:00Z,2027-02-16T15:40:00Z,casilda,decision,No route sheets are printed today,no consta,m5,
  5,2027-02-16T15:05:00Z,2027-02-16T15:44:00Z,perla,hecho,Perla looked at the table and the addresses were fine,,m6,
  6,2027-02-16T15:50:00Z,2027-02-16T15:50:00Z,nahuel,decision,Get the table's history,no consta,m7,
  7,2027-02-16T15:05:00Z,2027-02-16T15:52:00Z,perla,hecho,"Perla looked at the morning's printed sheet, not at the table",,m8,5
  8,2027-02-16T16:03:00Z,2027-02-16T16:03:00Z,perla,decision,Perla leads,Nahuel has to go,m9 m10,
  ```

  Casilda did not say why: the reason is `no consta` (not stated), even if it seems obvious. m7 is an announcement, and goes in as a decision. At 15:58 Nahuel leads: the change counts from when Perla says yes, at 16:03. **(c)** It goes down to low, by bajo-1: there is no wrong data any more, and something is still unexplained. The next check becomes 20:30 at the latest. It is not closed if your criterion asked for the cause to be known. If it did not, you can close according to what you wrote, and the task of finding it out remains. Class 1.
- **Stop it.** **Save what the agent has in memory and, straight away, pause it.** The damage is still going on and can be repaired: the right addresses are in the backup and on the orders, and the deliveries leave tomorrow. That is why there are two minutes to collect what the pause takes with it; it costs, at most, one more address. The damage goes through the agent's steps. What is lost, if it is not saved, is its instructions and its answers. The pause leaves nobody unable to handle orders; Perla puts together tomorrow's route. Perla decides: they have written permission and are leading. It is undone by resuming the agent, and not before finding what led it to do this. It is reviewed at 16:50 at the latest. To know whether it worked, you look at the table: no new change once the five minutes have passed. **Afterwards** you copy, with their hash, the table and the files the agent reads, before correcting anything. **To Casilda:** the agent, the model and the table are on the same machine. With no network it would go on changing addresses, and Casilda and Perla would be unable to handle orders. Classes 2 and 3.
- **Reconstruct.** **(a)** Copy 1. It has the same content as the original at 08:05, and copying did not change it: at 10:15 it was still the same. Copy 2 is not the same, and is not used. `cmp` says there is a single different byte and where it is. It does not say who changed it, when, or whether it was on purpose. Which one is good comes from comparing with the original. That they match does not show that the disk was intact before it was copied. **(b)** Five of these:

  | UTC | Fact | Source | What is deduced, and what is missing |
  |---|---|---|---|
  | 16 February, 01:12:48 | `repartos` logs in, with a password, from 198.51.100.187 | `auth.log` | Someone knew it. Missing: who and how |
  | 01:15:30 | `notas-viejas.txt` appears on this disk | Dates | It could be the `cp -p` in the history, which has no time |
  | 01:19:02 | The content of `authorized_keys` changes | Dates | They could have added a key. Missing: what it said before |
  | 01:31:05 | The session closes | `auth.log` | Missing: what else was done inside |
  | 14:50:01 | The scheduled task launches `repartidor` | `cron.log` | It could have read the notes. Missing: whether it did |
  | 16:07:10 | Last change to `repartos.db` | Dates | It is the last one, not the first: the table shows the one at 14:52 |

  **(c)** The file has been on that disk since 16 February at 01:15:30: `b` and `c` say so. The content date, from 2025, came with the file or was set on it. The history has a `cp -p`, which keeps the original's date. It was not there in 2025, and it appeared during the intruder's session. That the agent followed those notes is a deduction: it fits with the address and the time, and there is no record that says it. **(d)** The address, yes: 198.51.100.187. It does not say which person it was. How they got the password, no: this disk shows that it was used, not where it came from. You would need another source, such as asking the people who use it or the logs of other places where it was typed. Classes 4 and 5.
- **The credentials.** **(a)** Three. On `oficina`, with the `repartos` account, `clave-copias` and `token-mapa` could be read. `clave-copias` opens `deposito`, and there `contrasena-proveedor` can be read: it is exposed even though it was never on `oficina`. `clave-nomina` is not: only `root` reads it. `contrasena-casilda` is not: it is on paper. **(b)** The supplier's new password is saved on `deposito` at 17:05, and `clave-copias` works until 17:30: whoever got in reads it. And `hoja-de-ruta` is left without a token from 17:00 to 17:15, because the old one was revoked before the new one was delivered. **(c)** From `taller`. An order that closes everything: create, deliver and revoke `clave-copias`; change `contrasena-proveedor`; create, deliver and revoke `token-mapa`. Another one counts if the supplier's password is changed with `clave-copias` already revoked. There is no need to cut: no damage is seen in progress, and with that order `hoja-de-ruta` stops for 0 minutes. **(d)** The three old ones do not open; the daily backup, `hoja-de-ruta` and Perla work with the new ones; `clave-nomina` and `contrasena-casilda` stay the same. Class 6.
- **Go back to work.** **(a)** They left the note and the key `…Q7ZL`. It says `perla@casa`, but anyone can write that comment: Perla's ends in `…M2VB`. Job 31 explains `ordenar.sh`. They got in with the `repartos` password. The key is removed and the note is set aside as evidence, so that the agent does not read it. The password is changed and that account's sessions are closed: without that, they get in again even if you take out the rest. **(b)** Cleaning can be enough: they had an ordinary account, the logs kept elsewhere do not show more permissions, and everything that account could write to was compared. Reinstalling is valid too, and is the most prudent. **(c)** From the one on the 15th: it is the last before the first altered record, the one on the 16th at 14:52. **To Casilda:** the one from the 16th passes the check, which looks at the form of the database and not at whether an address is the right one. It carries sixteen wrong ones. About the one from the 14th you say that it does not open: it is not known whether its data was right. **(d)** 310 is already there. 311 and 313 are loaded. 312 is doubtful: it is not loaded, and you write down that the customer's answer is missing. 314 is not: nobody asked for it, and it is written down. The sum: 38 + 2 = **40 deliveries**, and 1,450 + 25 + 60 = **1,535 kg**. Classes 7 and 8.
- **Two earlier stages.** **(a)** 69 warnings are expected: 9 true ones, 90 % of 10, and 60 by mistake, 3 % of 2,000. 9 out of 69 are true, about 13 %. In the trial, one change in six was without permission; in the month, one in 201. With so few, the mistakes on normal changes outnumber the hits. Detection, class 7. **(b)** `uid=root` says which permissions `tee` ran with. `auid=nahuel` says which account the session was started with. The three lines share `ses=4`: Nahuel's account logged in, asked for `tee` with `sudo`, and that command opened the file. They do not prove it was the person: someone could have used the account. Nor what was written. System security and identity, class 11.

---

## Case B · The paragliding school

Three people work at a paragliding school: Leandra, who runs it; Tobías, who maintains the computers, and Ifigenia, who takes the bookings. A flight report (*parte de vuelo*) is what each instructor signs after flying. The reports and the page where people book are on the server `pista` (runway). It is Tuesday 5 October 2027.

```text
m1  09:10  Ifigenia  Flight reports are missing on pista: last night there were 512 and now there are 498.
                     They have no backup.
m2  09:16  Tobías    There's nothing in the notebook. An account is deleting them from the internet, through the
                     page: one every three minutes, and still going. The first is from 08:34. I'll take charge,
                     I'm leading.
m3  09:20  Tobías    The account is tobias, mine. It wasn't me.
m4  09:22  Leandra   Then I'm leading from now on.
```

At 09:16 the log has three entries: 1 with the fact in m1; 2 with the one in m2, “The first deletion is from 08:34”, and 3 with the decision “Tobías leads”. After m4 these messages arrive:

```text
m5  09:26  Ifigenia  At 08:20 Tobías phoned me: the page had logged them out of their account. I didn't think
                     much of it.
m6  09:28  Tobías    I'm going to look on my phone to see if I noted anything about that.
m7  09:31  Leandra   I looked at the log: the first deletion is from 08:31. Tobías had skipped a line.
```

1. **Declare and write down.** (a) Write the 09:16 declaration, with its six facts and the row that supports it, and say whether there is anything that explains what is happening. (b) Write the log entries for m4, m5, m6 and m7, with their nine columns. (c) What changes in the declaration with m3 and m4, and what does not? From what time? What can Tobías go on doing, and by what means?

**It is 09:32.** 21 reports have been deleted. All the requests to delete reach the page from 198.51.100.140, with the `tobias` account; the page's log already stores that address. Suspending an account on `pista` closes its sessions: they checked it in August. People book on that page all day, from the internet. Leandra is in the office. Ifigenia says: “Let's cut `pista`'s outbound traffic to the internet”.

2. **Stop it.** Which measure do you take, and what do you do before and after taking it, in order? Say whether the damage is still going on and whether it can be repaired, what path it takes, what is lost, who is left unable to work, who authorizes it, how it is undone, at what time it is reviewed and what you look at to know that it worked. Answer Ifigenia.

**The same day.** They suspended the account at 09:35. At 12:30 the power went out, and `pista` went off abruptly. Leandra took out the disk and copied it on another computer. At 14:20, Tobías mounted the original with the `ro` option “to look at something”, on a device that allows writing.

| What | Time, 5 October | Hash |
|---|---|---|
| Original | 13:00 | `3d70…` |
| Copy | 14:05 | `3d70…` |
| Original | 14:40 | `a8c2…` |

This came out of the copy. `/etc/localtime` points to `America/Guayaquil`, five hours behind UTC. Ifigenia says that at 11:20 they corrected the price of the flight in `precio.txt` (price): it said 4,800, and it is worth 48,000. `borra el parte` means “deletes report”.

```text
auth.log       2027-10-05T02:58:11-05:00 pista sshd-session[318]: Accepted password for tobias from 198.51.100.140 port 55310 ssh2
.bash_history  sudo -l                                      (from the tobias account, no times)
.bash_history  sudo nano /srv/web/precio.txt
cronologia     2027-10-05T08:09:12Z  macb  /home/tobias/.ssh/authorized_keys
cronologia     2027-10-05T08:12:47Z  macb  /etc/sudoers.d/turnos
web.log        2027-10-05 03:31:00 tobias borra el parte 2211
auth.log       2027-10-05T04:02:19-05:00 pista sshd-session[318]: session closed for user tobias
web.log        2027-10-05 04:34:00 tobias borra el parte 2190
cronologia     2027-10-05T11:20:45Z  m.c.  /srv/web/precio.txt
```

3. **Reconstruct.** (a) Can the copy be used? And the original? Say what the three hashes show, what could have happened in between and something they do not show. (b) Write five facts in UTC, from oldest to newest, each with its source, what is deduced and what is missing. (c) Tobías says: “The price was changed at 11:20:45, the date says so”. What does that date really tell? (d) Leandra asks which address they got in from over SSH, and at what exact time they set the price to 4,800. Which can be answered with this disk and which cannot? What source would be needed?

**The credentials.** It is 16:10, and `pista` is still off. On another server, `torre` (tower), runs `recordatorios` (reminders), a service that sends passengers the time of their flight. Since 15:40, someone has been using the same token to send fake messages: “your flight has been moved up to today”. There are people on their way to the mountain. Leandra is sitting next to `torre` and can use its keyboard; Tobías works from `notebook-tobias`, which is clean. The password of `tobias` on `pista` is not in the table: it goes in question 5.

| Credential | Type | Who uses it | What it opens | Where it can be read from |
|---|---|---|---|---|
| `ssh-torre` | SSH key | Tobías | `torre`, with the `tobias` account | `pista`, with the `tobias` account |
| `token-mensajes` | Token | `recordatorios` | Sending messages to passengers | `torre`, with the `tobias` account |
| `clave-archivo` | Backup key | The daily backup | `archivo`, where backups are added | `pista`, only with `root` |
| `clave-meteo` | Password | The forecast program | A weather service | `torre`, only with `root` |
| `contrasena-leandra` | Password | Leandra | The bank account | Leandra's computer |

On `pista`, the `tobias` account can use `sudo` for everything. On `torre`, it cannot. At each step of a plan six fake messages go out if, after the change, whoever got in can still use some token that works. Tobías proposes this plan, “so as not to cut anything”:

```text
16:10  crear token-mensajes
16:15  entregar token-mensajes
16:20  anular token-mensajes
16:25  crear ssh-torre
16:30  entregar ssh-torre
16:35  anular ssh-torre
16:40  crear clave-archivo
16:45  entregar clave-archivo
16:50  anular clave-archivo
```

4. **The credentials.** (a) Which are exposed, and by what path? Why are the others not? (b) **Before correcting it**, write what you expect from Tobías's plan: after the 16:20 step and at the end, which of these three can whoever got in enter: `torre`, sending messages and `archivo`? How many fake messages go out over the nine steps? (c) Write your order, which machine you do it from and why. Is it worth cutting the service? Who decides, and how many minutes does it stop for? (d) How do you check that it came out right?

**Opening again.** Tobías says that on Monday night they got a message that led to a page identical to the school's, and typed their password there. They compared `/etc` and `/home` from the copy of the disk with a reference from September, kept elsewhere. There are two differences, and the notebook explains neither: a new `authorized_keys` in `/home/tobias`, with a key nobody recognizes, and the new file `/etc/sudoers.d/turnos`, which gives `sudo` for everything to the account `turnos`. Tobías says: “I'll install everything again and copy `pista`'s old configuration on top, so I don't have to write it again”.

The bookings are in a separate database from the reports, and that one does have backups, from 12:00. There is also a signed price list: the flight is worth 48,000.

| Backup | `integrity_check` | What it has |
|---|---|---|
| 2 October | `ok` | 57 bookings. Prices and deposits, right |
| 3 October | `ok` | 59 bookings. Prices and deposits, right |
| 4 October | `ok` | 61 bookings for 2,880,000 in total. Prices and deposits, right |
| 5 October | `ok` | The price, 48,000. Booking 640 says a deposit of 3,000 was left |

| Operation | Time | What | What is known |
|---|---|---|---|
| 901 | 4 October, 09:00 | Booking for 96,000 | Paid |
| 902 | 5 October, 07:20 | Booking for 48,000 | Paid |
| 903 | 5 October, 08:45 | Booking for 4,800, with the changed price | Paid: 4,800 |
| 904 | 5 October, 08:50 | The deposit on booking 640 goes from 30,000 to 3,000 | `tobias` account, from 198.51.100.140. The customer has the receipt for 30,000 |
| 905 | 5 October, 10:30 | Booking for 144,000 | Not paid. The phone number they left does not answer |

5. **Go back to work.** (a) What was left behind, and how did they get in? How do you close each thing? (b) Is cleaning enough, or is a reinstall needed? Say it from the permissions whoever got in had and from what was not reviewed. Answer Tobías. (c) Ifigenia says the backup from the 5th is fine, because it has the right price. Which one do you restore from? (d) What do you do with each of the five operations? **Write how many bookings the new database will have and how much they will add up to**, and where you get it from.
6. **Two earlier stages.** **(a)** From *Detection and security operations*: Ifigenia wants to leave in writing when to call Leandra: “If a lot of reports get deleted and it looks odd”. What is wrong with that criterion? Rewrite it. With yours, at what time on that Tuesday would it have been met? **(b)** From *System security and identity*: on the new server, Tobías only needs to restart the page. They give them this rule, and `visudo -c` answers `parsed OK`:

   ```text
   tobias ALL=(root) /usr/bin/systemctl restart reservas.service
   ```

   What happens if they type `sudo systemctl restart reservas`, and if they type `sudo systemctl stop reservas.service`? Why? What does `parsed OK` not tell you?

### To compare (B)

**Data for questions 4 and 5.** It came from running the plan with a program that follows the rules for plans, and from loading the operations into a SQLite database.

```text
What whoever got in can open       after 16:20            at the end
torre, with the tobias account         yes                    no
sending messages                       yes                    yes
archivo                                yes                    no

Fake messages over the nine steps: 54, and they keep going out
New database: 63 bookings, 2,932,800 in total
```

Were you right? Explain the match or the difference. **Write it before reading on.**

- **Declare and write down.** **(a)** No work in the notebook explains it. For example: “**Known:** 14 flight reports are missing, with no backup; an account is deleting them from the internet, one every three minutes, and still going. **Since:** the first is from 08:34. **Level:** high, by alto-3. **Leads:** Tobías. **Next check:** 09:36. **To close:** no new deletion, knowing who used the account and how, and the remaining reports backed up”. **(b)** One possible version:

  ```text
  4,2027-10-05T09:22:00Z,2027-10-05T09:22:00Z,leandra,decision,Leandra leads,The account doing the deleting is Tobías's,m3 m4,
  5,2027-10-05T08:20:00Z,2027-10-05T09:26:00Z,ifigenia,hecho,Tobías phoned Ifigenia: the page had logged them out,,m5,
  6,2027-10-05T09:28:00Z,2027-10-05T09:28:00Z,tobias,decision,Look on the phone for any note about that,no consta,m6,
  7,2027-10-05T08:31:00Z,2027-10-05T09:31:00Z,leandra,hecho,The first deletion is from 08:31,,m7,2
  ```

  `no consta` means “not stated”. m6 is an announcement: it has not been done yet. Entry 2 stays as it is. **(c)** Who leads changes, from 09:22, and which account it is gets added. The level does not change: the row that is met is the same. It is not an accusation. Whoever is using that account could read what is decided, and nobody vouches for what their own account did. Tobías goes on helping and saying what they did, by phone or in person, without using `tobias`. They do not decide. Class 1.
- **Stop it.** **Suspend the `tobias` account, now.** The damage is still going on and cannot be repaired: the reports have no backup. All the deletions come in through that account. You do not wait to collect: what the suspension takes with it is the open session, and its address is already in the log. It leaves nobody unable to work except Tobías, and the page goes on taking bookings. Leandra authorizes it; Tobías cannot decide about their own account. It is undone by enabling the account, with a new password. It is reviewed at 09:52 at the latest. To know whether it worked, you look at the page's log, or count the reports: once three minutes have passed, no more are missing. **Afterwards:** copy the remaining reports and the logs elsewhere, and look for what else that account did on the machine, such as a program it left running. **To Ifigenia:** cutting outbound traffic does not stop what comes in from outside, and the requests come from outside. Isolating `pista` would stop it, and would leave everybody unable to book. Classes 2 and 3.
- **Reconstruct.** **(a)** The copy can be used: it has the same content as the original at 13:00. The original is no longer the one that was copied: it changed between 13:00 and 14:40. It could be from mounting it. `pista` went off abruptly and could have had pending changes; `ro` does not stop ext4 from completing them if the device allows writing. The hashes do not say what changed, how much, or who did it. You work with the copy, and write down what happened. **(b)** Five of these:

  | UTC | Fact | Source | What is deduced, and what is missing |
  |---|---|---|---|
  | 07:58:11 | `tobias` logs in over SSH, with a password, from 198.51.100.140 | `auth.log` | Someone knew it. Missing: which person it was |
  | 08:09:12 | `authorized_keys` appears in `/home/tobias` | Dates | They could have left a key to come back |
  | 08:12:47 | `/etc/sudoers.d/turnos` appears | Dates | They could have given another account permissions. Missing: who wrote it |
  | 08:31:00 | `tobias` deletes report 2211 | `web.log`, in local time | It is the first one seen. Missing: what it said |
  | 09:02:19 | The SSH session closes | `auth.log` | The deletions went on through the page |
  | 09:34:00 | `tobias` deletes report 2190 | `web.log` | It is the last, one minute before the account was suspended |
  | 11:20:45 | The content of `precio.txt` changes | Dates | It is Ifigenia's correction |

  `sudo nano /srv/web/precio.txt` goes in without a time. It could be the price change, during the SSH session. **(c)** It is the last time the content changed: the correction Ifigenia made. The change to 4,800 was earlier, and that date is gone. **(d)** The address, yes: 198.51.100.140. The exact time of the change to 4,800, no: the file keeps only the last one, and the history has no times. You would need an earlier copy of the file, or a log of changes. A `sudo` line in `auth.log` would say, if it is there, when the editor was opened, not when the price was saved. A sale at that price would at least say that it was already there by then. Classes 4 and 5.
- **The credentials.** **(a)** Three. On `pista`, `tobias` reads `ssh-torre`. With `sudo` for everything they can read what belongs to `root`: `clave-archivo` too. `ssh-torre` opens `torre` as `tobias`, and there `token-mensajes` can be read. `clave-meteo` is not: only `root` reads it, and on `torre` that account cannot use `sudo`. `contrasena-leandra` is not: it is on another computer. **(b)** The new token is delivered on `torre` at 16:15, with `ssh-torre` still alive: whoever got in reads it, and revoking the old one does not lock them out. Six messages go out at each of the nine steps. **(c)** First, **revoke `token-mensajes`**: the damage is still going on and cannot be repaired, because a message that arrived does not come back and people are travelling. Then revoke `ssh-torre`, and only then create and deliver the new token. At the end, a new `ssh-torre` and `clave-archivo`. It is done from the keyboard of `torre`. `recordatorios` stops, and that is right: 15 minutes with that order, from 16:10 to 16:25. Leandra decides, and how long and why is written down. Meanwhile, passengers are told by other means. With that order no fake message goes out from 16:10 on. **(d)** The three old ones do not open and no more fake messages go out; `recordatorios`, Tobías and the daily backup work with the new ones; `clave-meteo` and `contrasena-leandra` stay the same. Class 6.
- **Go back to work.** **(a)** They left a key in `/home/tobias/.ssh/authorized_keys` and a `sudo` rule for `turnos`. They got in with Tobías's password, typed into a fake page. That does not come from comparing folders: it comes from `auth.log` and from what Tobías says. The password is changed, that account's sessions are closed, and the new one is not reused anywhere else. **(b)** Reinstall. `tobias` could use `sudo` for everything, so whoever got in could touch anything. `/etc` and `/home` were compared; nobody looked at the system programs or the startup. **To Tobías:** the configuration `pista` had contains the key and the rule: both would come back. What goes on top is the reference, plus what the notebook explains. **(c)** From the one on the 4th: it is the last before the first altered record. In the one from the 5th the price is right because Ifigenia corrected it, and the deposit on booking 640 is still wrong: 3,000, with a receipt for 30,000. You have to look at all the data, not at the value you already know about. **(d)** 901 is already there. 902 is loaded. 903 is loaded with what was charged, 4,800: the sale existed. 904 is not: it is the intruder's, and it is written down. 905 is doubtful: it is not loaded, and you write down that whoever made it still has to be reached. The sum: 61 + 2 = **63 bookings**, and 2,880,000 + 48,000 + 4,800 = **2,932,800**. The deleted reports do not come back with any backup. Class 8.
- **Two earlier stages.** **(a)** “A lot” and “looks odd” cannot be checked: two people with the same data would answer differently. For example: “If 3 or more reports are deleted within an hour and the notebook does not explain it, call Leandra”. With that one, it was met at 08:37, with the third: 08:31, 08:34 and 08:37. With another number the time changes; it counts if it comes from the data. Detection, class 14. **(b)** Both are rejected. `sudo` compares what was typed with the rule: `reservas` is not `reservas.service`, even though they are the same to `systemctl`, and `stop` is not `restart`. `parsed OK` says the rule is well written. It does not say whether it lets too much or too little through: that is tested with Tobías's account. System security and identity, class 5.

---

## Case B2 · Variant (another day) · The alpaca farm

A farm raises alpacas and sells balls of wool. Three people work there: Hortensia, who runs it; Elías, who maintains the computers, and Magalí, who prepares the shipments. The order database is on the computer `envios` (shipments). It is Thursday 5 August 2027.

```text
m1  15:02  Magalí     Two customers got an offer for someone else's wool, with the details of their last order.
                      We don't give that information to anybody.
m2  15:12  Elías      The notebook shows no sending of data. The router's log shows that yesterday envios sent a
                      file to the internet with 1,900 orders, with name and address. It finished yesterday at
                      20:06, and nothing has gone out today. I'm leading.
```

At 15:12 the log has three entries: 1 with the fact in m1; 2 with the one in m2, and 3 with the decision “Elías leads”. Then these messages arrive:

```text
m3  15:16  Magalí     Yesterday at 19:05 I switched envios off, as always.
m4  15:21  Elías      At 20:06 it was on: the router saw it. Who switched it on?
m5  15:27  Elías      I'm going to save the router's log on my computer.
m6  15:34  Magalí     I went to look: yesterday I switched off the screen. The computer stayed on.
```

1. **Declare and write down.** (a) Write the 15:12 declaration, with its six facts and the row that supports it, and say whether there is anything that explains what is happening. (b) Write the log entries for m3, m4, m5 and m6, with their nine columns. (c) At 15:40, Hortensia says: “Nothing has gone out since yesterday. Let's close it and move on”. What changed in the declaration, and what did not? Is it closed?

**It is 15:45.** On `envios` runs a program nobody recognizes, `cosecha` (harvest), and its file is no longer in any folder. It has no open connection. On this machine, `/tmp` is on the disk and is emptied every time it starts: there is a file there, `nuevos.csv`, which keeps growing with today's orders. A scheduled task makes `cosecha` send what it has gathered every day at 20:00. Magalí and two more people use `envios` until 19:00 to enter the parcels on the transport company's page, over the internet; the lorry comes early tomorrow. Hortensia is in the office. Magalí says: “Pull the power now, before it sends again”.

2. **Stop it.** Which measure do you take, and what do you do before and after taking it, in order? Say whether the damage is still going on and whether it can be repaired, what path it takes, what is lost, who is left unable to work, who authorizes it, how it is undone, at what time it is reviewed and what you look at to know that it worked. Answer Magalí.

**The next day.** Elías isolated `envios` on Thursday at 19:05 and then shut it down. On Friday Elías copied the disk on another computer:

| What | Time, 6 August | Hash |
|---|---|---|
| Original | 08:20 | `9f62…` |
| Copy | 09:30 | `9f62…` |

Nobody computed the third hash. At 09:45, Magalí put the disk back and switched `envios` on, with no network, to look up a phone number. This came out of the copy. `/etc/localtime` points to `America/Costa_Rica`, six hours behind UTC. `clientes` means “customers”, and `despacho`, “dispatch”.

```text
auth.log       2027-08-03T21:47:52-06:00 envios sshd-session[377]: Accepted password for despacho from 198.51.100.203 port 47115 ssh2
cronologia     2027-08-04T03:55:26Z  macb  /home/despacho/.local/cosecha.conf
cron.log       2027-08-03T21:58:13-06:00 envios crontab[401]: (despacho) REPLACE (despacho)
cronologia     2027-07-30T15:12:00Z  m...  /srv/envios/clientes.csv
cronologia     2027-08-04T04:02:41Z  ..c.  /srv/envios/clientes.csv
.bash_history  chmod 644 /srv/envios/clientes.csv          (from the despacho account, no times)
auth.log       2027-08-03T22:51:30-06:00 envios sshd-session[377]: session closed for user despacho
cron.log       2027-08-04T14:00:01-06:00 envios CRON[655]: (despacho) CMD (/home/despacho/.local/cosecha)
```

3. **Reconstruct.** (a) Can the copy be used? Say what the two hashes show, what is no longer known because the third was not computed, and whether it can be computed now. (b) Write five facts in UTC, from oldest to newest, each with its source, what is deduced and what is missing. (c) Elías says: “At 04:02 they changed the data in `clientes.csv`”. What do that file's two dates really tell? (d) Hortensia asks at what time the program that sent the orders was launched, and how they got the `despacho` password. Which can be answered with this disk and which cannot? What source would be needed?

**The credentials.** Go back to Thursday at 16:00: `envios` **is still connected**, whoever got in is still there, and there is no sign of odd use of the credentials. The service `facturador` (invoicer) runs on another machine, `telar` (loom), where nobody got in. Every night, the configuration of `telar` is copied to `archivo`. The password used to get into `envios` is not in the table: it goes in question 5.

| Credential | Type | Who uses it | What it opens | Where it can be read from |
|---|---|---|---|---|
| `contrasena-magali` | Password | Magalí | The transport company's page | `envios`, with the `despacho` account |
| `contrasena-archivo` | Password | The nightly backup | `archivo`, with the `copias` account | `envios`, with the `despacho` account |
| `token-facturas` | Token | `facturador` | The invoicing page | The copy of the configuration, on `archivo`, with the `copias` account |
| `ssh-elias` | SSH key | Elías | `telar` | `notebook-elias` |
| `contrasena-hortensia` | Password | Hortensia | The bank account | A piece of paper on Hortensia's desk |

The transport company's page asks for the password every time: it leaves no open sessions. In this question, assume that from 16:00 on Magalí opens that page only from another computer, which is clean. `notebook-elias` is clean. Elías proposes taking these five steps **from `envios`**, “because that's where the old keys are”. Whoever is inside sees everything new that is created or typed on an affected machine:

```text
16:00  cambiar contrasena-magali
16:05  cambiar contrasena-archivo
16:10  crear token-facturas
16:15  entregar token-facturas
16:20  anular token-facturas
```

4. **The credentials.** (a) Which are exposed, and by what path? Why are the others not? (b) **Before correcting it**, write what you expect from the plan at the end: which of these three can whoever got in enter: the transport page, `archivo` and the invoicing page? And if the same five steps are taken from `notebook-elias`? How many minutes does `facturador` stop for? (c) Write your order, which machine you do it from and why. Is it worth cutting the service? What has to happen before tonight's backup? (d) How do you check that it came out right?

**Opening again.** The `despacho` account does not appear in any `sudo` rule. The logs of `envios` are kept only on `envios`. In `auth.log` there is, every day, at least one line every ten minutes. On the night of the login, there is none between 04:05 and 04:45 UTC. Elías compared `/home/despacho` and that account's scheduled tasks with a reference from July, kept elsewhere: there are two differences, `cosecha.conf` and the 20:00 task, and no work explains them. Elías says: “`despacho` can't use `sudo` and I've already compared its whole folder. I'll take out the two things, and that's it”.

The database backups are from 12:00. The bank account number that appears on the invoices is also in a paper contract.

| Backup | `integrity_check` | What it has |
|---|---|---|
| 2 August | `ok` | 201 orders. The bank account is the one in the contract |
| 3 August | `ok` | 205 orders for 1,230,000 in total. The bank account is the one in the contract |
| 4 August | `ok` | The bank account is a different one |
| 5 August | `row 812 missing from index por_fecha` | The bank account is a different one |

| Operation | Time | What | What is known |
|---|---|---|---|
| 501 | 3 August, 10:30 | Order for 36,000 | Paid |
| 502 | 4 August, 04:10 | The bank account on the invoices changes | `despacho` account, from 198.51.100.203. Hortensia did not ask for it |
| 503 | 4 August, 15:20 | Order for 15,000 | Paid in cash, with a receipt |
| 504 | 4 August, 18:40 | Order for 270,000 | Not paid. Nobody remembers entering it, and the customer has not answered yet |
| 505 | 5 August, 13:05 | Order for 60,000 | Paid by card |

5. **Go back to work.** (a) What was left behind, and how did they get in? How do you close each thing? (b) Is cleaning enough, or is a reinstall needed? Say it from the permissions whoever got in had and from what cannot be known. Answer Elías. (c) Magalí prefers the backup from the 4th: “It gives `ok` and we lose less”. Which one do you restore from, and what do you say about the one from the 5th? (d) What do you do with each of the five operations? **Write how many orders the new database will have and how much they will add up to**, and where you get it from.
6. **Two earlier stages.** **(a)** From *Detection and security operations*: go back to Thursday at 15:02, before looking at the router. There are three explanations: E1, a program on `envios` sent the orders; E2, they leaked at the transport company; E3, Magalí sent them by email, by mistake. Orders picked up at the farm do not go through the transport company. What would each query give under each explanation, and which would you run first? If the first query answers yes, which explanation falls?
   - “Was any of the orders the offer names picked up at the farm?”
   - “Have the two customers ever bought anything?”
   - “Where did a file with those orders leave the farm from: a program on `envios`, Magalí's email or neither?”

   **(b)** From *System security and identity*: on `telar` runs `visor` (viewer), a service nobody uses any more. Elías stopped it with `sudo systemctl stop visor`. The next day the machine was restarted, and `visor` was running again. Why? Which command was missing, and how do you check both things?

### To compare (B2)

**Data for questions 4 and 5.** It came from running the two plans with a program that follows the rules for plans, and from loading the operations into a SQLite database.

```text
What whoever got in can open, at the end      from envios    from notebook-elias
the transport page                                yes                no
archivo, with the copias account                  yes                no
the invoicing page                                yes                no

Minutes facturador stops for: 0 in both
New database: 207 orders, 1,305,000 in total
```

Were you right? Explain the match or the difference. **Write it before reading on.**

- **Declare and write down.** **(a)** No work in the notebook explains it. For example: “**Known:** `envios` sent a file with 1,900 orders to the internet, with name and address; two customers got an offer with their order. **Since:** the sending finished yesterday at 20:06; it is not known when it started. **Level:** high, by alto-2. **Leads:** Elías. **Next check:** 15:30. **To close:** knowing what sent the file and who put it there, that nothing can go out again, and having the list of who is affected”. **(b)** One possible version:

  ```text
  4,2027-08-04T19:05:00Z,2027-08-05T15:16:00Z,magali,hecho,"Magalí switched envios off, according to Magalí",,m3,
  5,2027-08-04T20:06:00Z,2027-08-05T15:21:00Z,elias,hecho,envios was on according to the router,,m4,
  6,2027-08-05T15:21:00Z,2027-08-05T15:21:00Z,elias,pregunta,Was envios off or on between 19:05 and 20:06? Who switched it on?,The two facts contradict each other,m3 m4,
  7,2027-08-05T15:27:00Z,2027-08-05T15:27:00Z,elias,decision,Save the router's log on Elías's computer,no consta,m5,
  8,2027-08-04T19:05:00Z,2027-08-05T15:34:00Z,magali,hecho,Magalí switched off the screen. The computer stayed on,,m6,4
  ```

  `no consta` means “not stated”. Both versions go in, each with its source, until something settles it. m5 is an announcement: it goes in as a decision. **(c)** Nothing that supports the level changed: it is still confirmed that people's data went out. That nothing goes out today was already known at 15:12. It is not closed: what the criterion asks for is missing, and nobody knows whether it can happen again. Class 1.
- **Stop it.** **Collect calmly now and, at 19:00, cut `envios`'s outbound traffic or isolate it.** Yesterday's sending is over, and nothing goes out until 20:00. The next one could not be repaired: you have to get there first. It goes through the outbound traffic, at a known time. Before cutting you collect the program, from `/proc/PID/exe`; the list of processes, and `nuevos.csv`. They are kept off the machine, with their hash. With that saved, the cut takes little with it. Between 19:00 and 20:00 it leaves nobody unable to work. Hortensia authorizes it. It is undone by allowing the network again, and not before removing what was left behind. The case is reviewed every 20 minutes, and the measure, at 20:10: you look at the router, and nothing should have gone out. **Cutting now stops it too:** it leaves three people unable to enter parcels for three hours, without saving anything that is leaving. It counts if you say why you prefer it and how tomorrow's parcels go out. **To Magalí:** without power you lose the program, which no longer has a file; what is in `/tmp`, which is emptied at startup, and perhaps the last lines of the log. Besides, the parcels do not go out. Classes 2 and 3.
- **Reconstruct.** **(a)** It can: it has the same content as the original at 08:20. Without the third hash you cannot show that copying did not change it. It cannot be known now: `envios` started up, and starting up already changes the disk. It is written down like that. **(b)** Five of these:

  | UTC | Fact | Source | What is deduced, and what is missing |
  |---|---|---|---|
  | 4 August, 03:47:52 | `despacho` logs in, with a password, from 198.51.100.203 | `auth.log` | Someone knew it. Missing: who |
  | 03:55:26 | `cosecha.conf` appears | Dates | That session could have left it |
  | 03:58:13 | The scheduled tasks of `despacho` change | `cron.log` | It could be to launch `cosecha`. Missing: what they said before |
  | 04:02:41 | The metadata of `clientes.csv` changes | Dates | It could be the `chmod` in the history, which has no time |
  | 04:51:30 | The session closes | `auth.log` | Missing: what else was done inside |
  | 20:00:01 | The scheduled task launches `cosecha` | `cron.log` | It could be the sending that finished at 20:06. Missing: what it sent |

  In local time, the login was on the night of the 3rd; in UTC it was already the 4th. **(c)** At 04:02:41 the metadata changed: permissions, owner, name or some date. It does not say the data changed: the last content date is from 30 July. That one can be set by hand, so it does not rule it out completely either. The `chmod 644` in the history, which lets every account read the file, is enough to explain it. **(d)** The time, yes: 20:00:01, from `cron.log`. How they got the password, no: this disk shows that it was used. You would need another source, such as asking the people who use it or the logs of other places where it was typed. Classes 4 and 5.
- **The credentials.** **(a)** Three. On `envios`, with the `despacho` account, `contrasena-magali` and `contrasena-archivo` could be read. The second opens `archivo`, and there is the copy of the configuration with `token-facturas`: it is exposed even though it was never on `envios`. `ssh-elias` is not: it is on another computer. `contrasena-hortensia` is not: it is on paper. **(b)** From `envios`, whoever is inside sees each one right then: they have the three new ones. From `notebook-elias`, the same steps leave them with nothing: `contrasena-archivo` is changed before the new token exists. **(c)** From `notebook-elias`, with `envios` off the network or without typing anything new on it. Any order works if `contrasena-archivo` is changed before tonight's backup, which will take the new token to `archivo`. For `token-facturas`: create, deliver and revoke. There is no need to cut: no damage is seen in progress with the credentials, and `facturador` stops for 0 minutes. **(d)** The three old ones do not open; Magalí, the backup and `facturador` work with the new ones; `ssh-elias` and `contrasena-hortensia` stay the same. Class 6.
- **Go back to work.** **(a)** They left `cosecha.conf` and the scheduled task. They got in with the `despacho` password. That does not come from comparing: it comes from `auth.log`. It is changed, that account's sessions are closed, and it is not reused anywhere else. **(b)** Reinstall. It is not known which permissions they obtained: 40 minutes of `auth.log` are missing during the session, and that log is only on the affected machine. **To Elías:** the gap does not prove they reached `root`, but it cannot be ruled out either. `/srv/envios` and the system programs were not compared either. What goes on top of the new machine is the reference, plus what the notebook explains. **(c)** From the one on the 3rd: it is the last before the first altered record, the one on the 4th at 04:10. **To Magalí:** the one from the 4th gives `ok` because its form is right. It carries a different bank account, and the invoices would send the payments there. The one from the 5th has that value wrong and, besides, a damaged index. **(d)** 501 is already there. 503 and 505 are loaded. 502 is not: it is the intruder's, and it is written down. 504 is doubtful: it is not loaded, and you write down that the customer's answer is missing. The sum: 205 + 2 = **207 orders**, and 1,230,000 + 15,000 + 60,000 = **1,305,000**. Class 8.
- **Two earlier stages.** **(a)** It looks like this:

  | Query | E1 | E2 | E3 | Different answers |
  |---|---|---|---|---|
  | Was any picked up at the farm? | yes or no | no | yes or no | 2 |
  | Have they ever bought? | yes | yes | yes | 1 |
  | Where did it leave from? | a program on `envios` | neither | Magalí's email | 3 |

  First, the third one: it gives a different answer under each explanation. The second one separates nothing. If the first answers yes, E2 falls: that company never had that order. Detection, class 12. **(b)** `stop` stops it now, and does not take it out of startup: it was enabled. `sudo systemctl disable visor` was missing, or `disable --now`, which does both. `systemctl is-active visor` says whether it is running, and `systemctl is-enabled visor`, whether it comes back at startup. System security and identity, class 6.
