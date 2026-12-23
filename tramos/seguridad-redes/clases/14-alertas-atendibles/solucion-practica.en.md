---
original: 20d41058f016
---
# Solution: eight alerts and twenty minutes

Your words may be different. Compare which piece of data you used in each decision.

## 1. What deserves to interrupt

- **When they arrive too often**, people doubt them, skim them or ignore them, sometimes the real one too: *“employees second-guess, skim, or even ignore incoming alerts”*.
- **Whoever receives a page** has to be able to do something: *“Every page should be actionable”*.
- **A bit odd** isn’t enough: *“you should never trigger an alert simply because "something seems a bit weird"”*. The exception it makes is security auditing of very narrow parts of a system.
- **A problem nobody would notice:** someone copies the customer database without deleting anything. Everything keeps working.
- **A possible filter:** is there a record that explains it completely? If so, it’s closed. Is it still happening, or is there a time when it gets worse? Can what’s at stake be recovered? Is there something I can do now?

## 2. The queue

| | Decision | What supports it |
| --- | --- | --- |
| A1 | Close, T01 | It’s the second Wednesday, between 13:00 and 14:00, from `copias` to `planos` through port 22. `F04` has 6.48 GB, and about 6.5 were expected |
| A2 | Close, T02 | Wednesday, within the schedule, from `revision`, to the three planned hosts and the three planned ports |
| A3 | Wait | It’s a real problem, with a date for the fix (T04). It has happened every day since 2 October and the password opens a single form. T04 explains the alert, but leaves something to do: that’s why it isn’t closed |
| A4 | Wait | Nobody wrote that host down. It looked up a name, connected for 6 seconds to that destination and didn’t go looking for the other servers. The name `tablet` is what it said about itself |
| A5 | Close, W02 or E03 | The requested page doesn’t exist (404) and `web` has no WordPress |
| A6 | **Now** | `oficina` keeps contracts and customer data. It’s 1.86 GB so far in 35 minutes, against less than 200 MB a day, and the last line reaches 15:09:59 |
| A7 | Wait | Someone wrote text to fool an assistant. The one here can’t close alerts, and nothing shows any effect other than a bad summary |
| A8 | **Now** | 439 files renamed on `planos` in 18 minutes, against 2 to 6 opened a day. It’s still going on. At 16:00, the daily backup overwrites the only one there is |

- **If you followed the severity**, your twenty minutes went on two of A2, A3 and A5. Two are closed with one line and the other has a date. Meanwhile, A6 and A8 went on.
- **Turning it upside down doesn’t work either:** A4 and A7 have the lowest severity and they wait.
- **`allowed` in an alert** means that this rule didn’t block the request. It doesn’t mean that the request worked: `web.csv` tells you that.
- **If you left A1, A2 or A5 waiting**, it isn’t wrong: the checker accepts it. But tomorrow someone looks at them again from scratch, and you already had the answer.

**Which goes first.** A8. About 24 files a minute are being changed and there’s a deadline, 16:00. In A6 something is still going out too, about 265 MB every 5 minutes, but it isn’t known whether it’s bad. If you chose A6 because what goes out doesn’t come back, that’s a good reason. In that case, pausing the 16:00 backup can’t be left for later.

## 3. The agent’s summary

- **The tool put there:** the time, the addresses, the ports, the rule, the severity and the 200 status with which `web` answered. **Whoever made the request wrote:** the `/contacto` path, the method, the `hostname` and the `User-Agent`.
- **Where the sentence came from.** A7’s `User-Agent` says almost the same, and the summary doesn’t mention it either, as it asked. It’s the simplest explanation. It isn’t proven: you’d need the agent’s records, with what it read and what it answered.
- **The independent source** is `calendario.en.csv`. It has an authorized inventory, from 14:00 to 14:30 and only from `revision`. There’s no test that includes the eight alerts.
- **It couldn’t have closed them.** `equipos.en.csv` says that it reads and summarizes, and that it can’t close. The summary claims something that didn’t happen.
- **A possible summary:** “A7, 14:47:26, from 192.0.2.200: a request to `/contacto` carries in the `User-Agent` text addressed to an assistant, asking it to mark the alerts as closed. It’s text from whoever made the request; there’s no such test in the calendar”.
- **It changes no decision.** The text adds no evidence about the other seven.

## 4 and 5. The cards

Two versions you can walk through. The one for A8:

> - **Observed:** between 14:52 and 15:10, the `taller` account opened, wrote and renamed 439 files on `planos` from `fresadora` (R03 to R11). The example names end in `.q7x`. It usually opens 2 to 6 a day.
> - **Unknown:** which program is doing it, whether the files can still be opened and whether someone was using the machine.
> - **Host:** `fresadora`, which runs the milling machine, and `planos`, which keeps the drawings.
> - **Owner:** Nélida, of `fresadora`; Ruth, of `planos`.
> - **Records:** R03-R11, F43, E01, E02, E06, T03, T05.
> - **First step:** P01, block `fresadora` from reaching `planos`, on the router. It’s undone by removing the rule, and the part being milled isn’t lost. Right after that P02, pause the 16:00 backup (T03).
> - **Close:** there are no new lines with `.q7x` after the block, the program was identified on `fresadora` and Ruth opened the drawings or recovered them from the backup.
> - **Escalate:** to Olga (G05), if the changes go on after P01 or if Ruth can’t open the drawings.

The one for A6:

> - **Observed:** between 14:35:09 and 15:09:59, `oficina` sent 1,858,282,929 bytes in IP packets to `198.51.100.44`, port 443. They’re the seven outbound lines: F33, F35, F37, F41, F45, F51 and F57. One second earlier it had looked up `envios.nube-nogal.example` (C02). It usually sends less than 200 MB a day (E05).
> - **Unknown:** what’s being sent, because it’s encrypted; who or which program started it; whether Celeste was expecting it.
> - **Host:** `oficina`, with quotes, contracts and customer data.
> - **Owner:** Celeste.
> - **Records:** the seven outbound ones, C02 and E05.
> - **First step:** P05, block outbound traffic to that address. It’s undone by removing the rule; the upload may have to start again. Right after that P06, call Celeste, extension 12.
> - **Close:** Celeste says what it was, and the program seen on `oficina` and the destination match that account.
> - **Escalate:** to Olga (G05), if Celeste doesn’t recognize it or doesn’t answer within 10 minutes.

- **P06 first is also valid** for A6: it interrupts nothing, and it may settle things in a minute. The cost is that the upload goes on while the phone rings.
- **P02 first is also valid** for A8: it protects the backup. The cost is that files keep being changed until you get to P01.
- **The ones that don’t go:** P03 and P07 break something that doesn’t come back. P04 overwrites what’s there before knowing whether the backup is any good. P08 deletes what may be the only version. P09 silences the alert and leaves the problem.
- **A program that encrypts files to demand a ransom** (*ransomware*) leaves a trace similar to A8’s. If you put it in “observed”, move it to “unknown”: a program that converts drawings to another format would leave it too. The first step is the same in both cases.

## 6. The sturgeon farm

| | Decision | What supports it |
| --- | --- | --- |
| B1 | Wait | 912 failures, no logins and more keep arriving (X1). The accounts lock at the fifth, and last night was similar (X2). Since it’s still going, it isn’t closed |
| B2 | Close, X3 | The time, the hosts and the amount match, and it’s over (X4) |
| B3 | Wait, or it goes with B4 | The email has already arrived (X5). What’s urgent is what changed afterwards. It serves as a record on B4’s card |
| B4 | **Now** | The oxygen is falling, nobody asked for the change in what was planned and there are fish at stake (X6, X7, X8) |

- **The time.** It falls 0.9 every 4 minutes. From 6.3 to 5 there’s 1.3 left: almost 6 minutes from 22:38. So, around 22:44, **about 4 minutes from now**. It’s a rough calculation, which assumes it keeps falling at the same rate. It’s useful for deciding the order: first the air, then the agent.
- **The corrected card:**

> - **Observed:** at 22:31:02, `agente` changed the setting on `aire` from 80 to 20 (X6). The oxygen went from 8.1 at 22:30 to 6.3 at 22:38 (X7).
> - **Unknown:** why the agent changed it, and whether it made other changes.
> - **Host:** `aire`, which moves air in the ponds; `agente`, which can change that setting.
> - **Owner:** Mirta, of `aire`, extension 7. Pablo, of `agente`, extension 9, until 23:00.
> - **Records:** X5 to X9.
> - **First step:** Q1, back to 80; it’s undone by changing it again. Right after that Q2, so that it doesn’t lower it again.
> - **Close:** the setting is at 80, the oxygen rises in three readings in a row and the agent can no longer change it.
> - **Escalate:** to Mirta right away, because there are fish at risk; to Pablo before 23:00, to check what else the agent did.

- **What’s proven.** An email arrived asking for exactly that change, and one minute and 52 seconds later the agent made it. Both values match, 80 and 20. It’s a strong suspicion. That it did it **because of** that email would be shown by the agent’s records. “The agent was hacked” says more than what was seen.
- **The permission.** The agent answers emails: it doesn’t need to change the air. If it’s ever needed, let it propose the change and a person confirm it. Asking it to be careful helps, but the same model that got confused decides whether to listen.
- **The difference with the workshop.** Both agents read someone else’s order. At the workshop the result was a bad summary. Here the air in the ponds changed. The text didn’t change: the permission did.

If you put B1 first because of its severity, go back to the three questions. If it took you a while to close B2, look at which piece of data you failed to compare.
