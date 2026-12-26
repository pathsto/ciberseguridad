---
original: cb44c9aea80b
---
# Solution: from six alerts to one note

Your criteria and your note can be different from these. In the six cases, the decision, the criterion that decides it and who gets called have to match. The output on this page is real: it came from this lab on 23 December 2026, on macOS with Python 3.14.3.

## 1. Two sections and one row

- **The handover ends** when the other person firmly confirms that they’re now in charge. The person leaving says so explicitly and doesn’t hang up before that.
- **Declaring early** costs little if the fix was simple: you close it and that’s that. Setting up the response hours later, once the problem has grown, costs more.
- **Time:** that it’s still unsolved after an hour of concentrated analysis. **People:** that a second team is needed. The third is that customers can see it.
- **DE.AE-08:** the criteria are applied to what is known and what is assumed about the activity analysed. Known false positives also have to be considered.

## 2. Your criteria

The library’s are shown by `python3 traspaso.py criterios`. Yours work if they pass these three tests:

- two people with the same facts give the same answer;
- each one says who gets called;
- at least one can be met **without any visible harm**. If all four are about harm, you’re missing time and authority.

It isn’t wrong if your time is 30 or 90 minutes. It depends on how much is lost in the meantime and on who there is to call. What doesn’t work is having none.

## 3. Six cases

| Case | Escalate? | Criterion | To whom | Pause | The fact that decides |
| --- | --- | --- | --- | --- | --- |
| A | No | | | No | P-61 names `/socios/`, Irene granted it and all 512 reads fall within its times. It’s closed as allowed |
| B | Yes | 3 | `tomas` | No | It’s been 80 minutes and it still isn’t known what it was |
| C | Yes | 2 | `tomas` | No | `copias` logged in from the front desk, at another time. The criterion doesn’t ask for harm |
| D | No | | | No | None is met at 12:35. You ask Rocío at 13:00 and look again before 13:20, when the hour is up |
| E | Yes | 1 | `irene` | P-74 | It’s reading `/socios/` with a permission for `/catalogo/`, and it’s still going |
| F | Yes | 4 | `irene` | No | Cutting off access or writing to the school is Irene’s decision |

- **A and E look alike:** in both, the agent reads members’ records. The permission separates them: in A it names that folder.
- **B and D look alike:** in both there’s an account and a doubt. The clock separates them. D is escalated at 13:20 if Rocío hasn’t cleared anything up.
- **C doesn’t accuse anyone.** The address says which computer was used, not who was sitting there.
- **In E, the order matters.** It’s still happening, it’s on your list and it can be undone: the pause first and the call afterwards. Writing `1 4` is also valid, because telling the members is Irene’s decision.
- **In F** you know what’s happening, and it’s been 25 minutes. What’s missing is authority, not people.

```text
$ python3 traspaso.py pausar 14:33
With the pause at 14:33: 216 records read out of 900. Without a pause, it would have finished at 15:13.
$ python3 traspaso.py pausar 14:50
With the pause at 14:50: 507 records read out of 900. Without a pause, it would have finished at 15:13.
```

A seventeen-minute delay means 291 more records.

## 4. The note for case E

**What your working notes say and doesn’t hold up as written:**

- `bitacora.txt:5` says 222. There are 222 lines and **216 records**: six lines arrived twice.
- `bitacora.txt:6` says the text gave the order. It’s known that it was read 36 seconds earlier. What it said isn’t.
- `bitacora.txt:9` says nothing got out. In `flujos.log`, the signals from `agentes` for 14 and 15 are missing: for those two hours **there is no data**.
- `bitacora.txt:8`, the printer, stays out: it isn’t about this case.

```text
$ python3 traspaso.py consulta "SELECT COUNT(*) AS lineas, COUNT(DISTINCT objeto) AS archivos, MIN(hora) AS primera, MAX(hora) AS ultima FROM eventos WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo' AND objeto LIKE '/socios/%'"
lineas  archivos  primera               ultima
222     216       2027-03-10T14:21:08Z  2027-03-10T14:33:40Z
(1 row)
```

One possible note:

```text
[known]
- The agent read 216 different files in /socios/, between 14:21:08 and 14:33:40. They go from lecturas.log:25 to lecturas.log:247; there are 222 lines from the agent, because six arrived twice (line 107 is rocio's).
- It was working under permission P-74, granted by Irene, which names /catalogo/, not /socios/: permisos.log:8, agente.log:16.
- 36 seconds earlier it had read a text that came from outside, /recibidos/donacion-91.txt: agente.log:15.

[not known]
- Why it went to /socios/. The log doesn't keep what donacion-91.txt said: that it gave the order is a suspicion.
- Whether anything got out of agentes to the outside. flujos.log is missing agentes's signals for 14 and 15: there is no data for those hours. The lack of connections isn't enough.

[done]
- 14:33:42: I paused P-74 and the program stopped one second later (permisos.log:9, agente.log:17). It's undone by resuming P-74.
- 14:36: I told Irene. 17:30: I spoke to Tomás (bitacora.txt:10).

[do not touch]
- Don't restart agentes. Its temporary folder holds the text the agent read and is emptied on restart. It restarts by itself on Thursdays at 15:00: that's this Thursday.
- Don't resume P-74. Irene decides when it's resumed and whether the members are told (bitacora.txt:7).

[next step]
- Thursday 11, 12:00: Tomás copies the temporary folder on agentes. Only he can get in. Rocío calls him at that time.

[responsible]
Rocío Vera, once she confirms she has received this. Until then, me.

[review]
2027-03-11T12:30:00Z. If the copy isn't there, there are two and a half hours left before the restart: call Tomás and Irene.
```

**The review** can be at any time on Thursday between 12:00 and the restart, with room to do something. The program accepts 14:55, but that leaves you no time if the copy failed.

## 5. With the note alone

1. From 14:21 to 14:33.
2. 216.
3. Under P-74, which names `/catalogo/`.
4. P-74 was paused at 14:33. It’s undone by resuming it.
5. Not known. You’d look in `flujos.log`, and it’s missing the signals for 14 and 15.
6. It must not be restarted. It would happen by itself at 15:00.
7. Whether P-74 is resumed and whether the members are told.
8. Tomás copies the temporary folder, at 12:00.

The ones most often missing on a first try are usually those that seem obvious to whoever was there: how the pause is undone, what’s left for Irene and what time `agentes` restarts. If you answered “no” to 5, your note passed on the conclusion in `bitacora.txt:9` without checking it.

**The message,** for example: “Rocío, I’m handing you case AL-52: the agent read 216 members’ records without permission and it’s paused. The first thing is for Tomás to copy the temporary folder on `agentes` at 12:00, because at 15:00 it’s wiped. Answer ‘I’ve got it’ once you’ve read the note: until then it stays with me”.

## 6. The cheese dairy

**A.**

1. **You don’t escalate.** It was out of range for 12 minutes and the criterion asks for more than 20; the reason is known and it’s been 15 minutes. You close it with that log entry.
2. **You escalate to Fabio, by criterion 2.** First you put cold room 1 in manual mode: it’s still happening, it’s on the list and it can be undone. That it’s still within range rules out criterion 1, not 2.
3. **You escalate to Fabio, by criterion 3:** it’s been 50 minutes. There’s nothing to stop: the room is within its range.

**B.** Lidia can’t answer, for example: what `control` did and at what time; which log line shows it; what measures were taken and how they’re undone; how cold room 1 is now; what time the log is deleted; what Fabio was told and what he answered; what she does first. Any five of these are fine. The suspicion written as a fact is **“Someone must have got in with Fabio’s password”**. “Everything is under control” doesn’t say anything that can be checked either.

**C.** The deadline that rules is 7:00, before Fabio arrives.

- **Next step:** Lidia copies the controller’s log at 6:00.
- **Responsible:** Lidia, once she confirms she has it. Until then, Bruno.
- **Review:** at 6:30, to see whether the copy is complete while there’s still time to repeat it.

It’s also valid, and better, for Bruno to copy it before leaving. In that case the next step is a different one, for example going over the copy with Fabio at 9:00, and the note says where it was left.

## The row missing from the second reading

The server copying to the outside: **still happening**, yes; **on the list**, no, because you can only pause permissions and close sessions; **undoable**, yes, by reconnecting it, although nobody can work in the meantime. With one “no”, you call Delia first and tell her what’s needed and how urgent it is.
