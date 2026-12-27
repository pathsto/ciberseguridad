---
original: d6ab8e751415
---
# Solution: one hour, ten minutes at a time

Your plans and your sentences may be different. The output on this page is real: it came from `simular.py` and `revisar.py` with the files in `solucion/` (solution). The cases and their numbers are invented.

## 1. Two texts

- **What the decision is based on:** on the policies and procedures that already exist for containing, and on the risk the team estimates for that incident: “existing policies and procedures” and “the team's assessment of the risk”.
- **What to think about in advance:** what each way of containing does to the work: “The organization should also consider in advance the impact”.
- **Easier and faster:** having criteria and procedures: “if the organization has criteria and procedures in place”.
- **It doesn't say every one:** “Most incidents require some form of containment”. Most, not all. Case 5 is one of the others.

## 2. The table

| Measure | What it stops | What goes on | What is lost |
| --- | --- | --- | --- |
| Pause the agent | What the agent does | Everything else | `nothing` |
| Suspend the account | What someone does with that account | Programs that have already started and the other accounts | `sessions` |
| Cut outbound traffic | What the machine sends to the internet | What happens inside and what comes in from outside | `connections` |
| Isolate the machine | What goes out and what comes in | The programs running inside | `connections sessions` |
| Shut down cleanly | Everything, once it has finished shutting down | Nothing on that machine, but while closing something may delete traces | `connections sessions processes tmp` |
| Pull the power | Everything, at once | Nothing on that machine | `connections sessions processes tmp log` |

- **Who is left without work:** pausing, whoever is waiting for what the agent builds. Suspending, whoever uses that account. Cutting outbound traffic, whatever is published on the internet. The other three, everyone who uses the machine over the network.
- **Who authorises it:** Marta, or whoever leads if she doesn't answer. Iván can pause the agent without asking. Nobody decides about their own account.
- **How it is undone:** resume the agent; enable the account with a new password; remove the cut; reconnect; and switch on, after copying the disk. Switching on doesn't bring back what was in memory.

**A more cautious table is also valid,** such as putting `processes` for pausing the agent, because in another system the pause may close it. The checker asks you about it with a `look`, and it isn't a mistake.

## 3. Cases 1 and 2

**Case 1: cut outbound traffic, and then collect `processes` and `tmp`.** The damage goes on and can't be repaired, so you stop it first. The path is a connection to the internet.

```text
c1-t1  13:00  cut outbound traffic
    damage: stopped. 30 recordings copied outside
    lost: connections
    halted: publishing the schedule on the web page
```

The cost is one question: what address the copy was going to. At this radio there is no other source, because the router doesn't keep connections. It is noted and you go on. In the simulator the connection disappears at once; in Linux it may stay on the list for some minutes, and it is worth looking at it right after the cut.

- **Suspending `ivan` doesn't stop it:** the program is already running and doesn't need the account.
- **Isolating, shutting down cleanly and pulling the power are also valid.** Isolating also leaves Lucía without the schedule. The other two also take away the program and its list. With any of the three, the checker asks why cutting outbound traffic wasn't enough.
- **Collecting first isn't valid,** even if it is the connections: that is 20 more interviews.

**Case 2: collect `sessions` and then suspend `lucia`.** The damage goes on, but it is undone with a button. The address, on the other hand, can be seen only while the session is open. Waiting ten minutes costs two programme times in a draft.

- **Suspending first passes too:** that is two fewer changes, and the address is lost, which has to be in your table or in the log. The checker asks you why you didn't wait.
- **Cutting outbound traffic doesn't stop it:** the session comes in from outside.
- **Marta or Iván decides.** Lucía helps by saying what she did, but the account is hers.

## 4. Cases 3, 4 and 5

**Case 3: pause the agent, and then collect `processes` and `tmp`.** All six measures stop it. Pausing takes no trace away and halts only tomorrow's schedule. Besides, Iván already had permission. Suspending `avisos` is also valid: the agent goes on with the schedule, and it is Lucía who can't reply. The emails that have already gone out need another one to correct them; that isn't containing.

**Case 4: cut outbound traffic, and then collect `processes` and `tmp`.** It is the same measure as in case 1, with one difference: here no answer is lost, because there is another copy of the connections.

```text
  What address were the files going to?
    it can be answered: there is another copy, on the router
```

Reception uses the inside network and goes on working. **Isolating or switching off also stop it,** and leave 34 people with appointments that nobody can see. If you chose one of those, your reason has to say what you gained and how patients were seen in the meantime, for example with the list printed before reconnecting.

**Case 5: collect `processes`, then `tmp`, and cut nothing.** The damage ended at 03:40 and there is a backup that has been opened and checked. That doesn't mean there is nothing to do: the program ends at 12:30, so it goes first. Isolating, switching off or suspending `emision` before 12:15 keeps a programme off the air, and doesn't stop anything that is happening.

- **Cutting something after collecting is also valid,** if your reason is that nobody knows how they got in. That the damage is over doesn't say it can't come back. That question stays open in the log, with its review time.
- **If you collected `tmp` first** and `processes` within the first three turns, you made it all the same.

## One possible log

With these entries, the checker marks no `FAIL`:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-06-14T13:00:00Z,2027-06-14T13:01:00Z,marta,decision,Cut outbound traffic from grilla. Review at 14:00,"Every ten minutes 20 recordings go out and don't come back. The connections are lost, and the address with them",c1-t1,
2,2027-06-14T13:01:00Z,2027-06-14T13:02:00Z,ivan,pregunta,What address was the copy going to?,,c1-t1,
3,2027-06-15T15:00:00Z,2027-06-15T15:01:00Z,ivan,decision,Note the address of the other session before suspending the account lucia,What it changes can be undone with a button. The address is shown only while the session is open,c2-t1,
4,2027-06-15T15:10:00Z,2027-06-15T15:11:00Z,ivan,decision,Suspend the account lucia and close its sessions. Review at 16:00,It is already noted where it was used from,c2-t2,
5,2027-06-16T18:00:00Z,2027-06-16T18:01:00Z,ivan,decision,Pause asistente-programacion. Review at 18:30,"It is sending emails with the wrong date, and whoever reads one sets off for the radio. The pause is authorised in writing",c3-t1,
6,2027-06-17T11:00:00Z,2027-06-17T11:01:00Z,norma,decision,Cut outbound internet traffic from turnos. Review at 11:30,"Patient files are going out. Reception uses the centre's network and goes on working; isolating the machine would leave it without the appointments",c4-t1,
7,2027-06-18T12:00:00Z,2027-06-18T12:01:00Z,marta,decision,Cut nothing on archivo. Review at 12:30,"The damage ended at 03:40 and there is a backup. Cutting would keep the 12:15 programme off the air",c5-t1,
8,2027-06-18T12:01:00Z,2027-06-18T12:02:00Z,ivan,pregunta,How did they get into the account emision?,,c5-t1,
```

`pregunta` is the type for a question.

## 5. The reverse order

With case 1:

```text
fine   these are the steps of case 1, in the reverse order
       your plan: 30 recordings copied outside; lost: connections
       reversed: 70 recordings copied outside; lost: connections
```

**40 more recordings went out and not one answer was gained.** The program and its list were still on the machine after the cut: they could wait. The only thing the cut was taking away, the connections, was lost in both.

With case 2 something else happens: reversed, there are two fewer programme times changed and the address can no longer be known. There the order **does** change an answer, and what waiting costs can be undone.

## 6. The photo archive

1. **It isn't contained.** Between 15:40 and 15:45, 60 photos went. With the cable disconnected, another 60 went between 15:45 and 15:50, and 60 more by 15:55. The pace didn't change. The program works on the machine's own disk and doesn't need the network.
2. **Pull the power, now.** Renata or Ramiro decides: it is in writing. That is 12 photos a minute, and among them are some of the 400 new ones, which have no backup: they can't be repaired. You lose the processes, `/tmp` and the last few minutes of the log, and some file that was open may be damaged.
   - **Shutting down cleanly also stops it,** but takes about four minutes: that would be up to 48 more photos. It is valid if your reason is to look after the open files and you state that cost.
   - **Pausing, suspending and cutting outbound traffic are no use here:** there is no agent, nobody is using an account from outside and the machine no longer has a network.
   - **Closing only that program** isn't among the six. If you know how to do it in seconds, it also stops it, and keeps `/tmp`. It doesn't guarantee that something won't start it again: you have to go on counting.
   - **Collecting first isn't valid,** even though the machine is already off the network.
3. **It can no longer be known**, for example, what the program had in memory and what the list in `/tmp` said. **It can be known** which program it was, because its file is on the disk, and whatever the log managed to save.
4. One possible entry, one minute after deciding:

   ```text
   numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
   1,2027-07-06T15:56:00Z,2027-07-06T15:57:00Z,ramiro,decision,Pull the power on fotos. Review at 17:00,"Off the network, 12 photos a minute are still being deleted, and the new ones have no backup. The processes and /tmp are lost",Renata's count from 15:40 to 15:55,
   ```

5. **He shouldn't switch it on.** The program may start again and go on deleting. Besides, anything written to that disk may overwrite deleted photos that could perhaps still be recovered. First the disk is copied, without switching the machine on, and you work on the copy.

## The missing row in the second reading

**The sales are going to another computer in the same shop.** That path is the inside network, and cutting outbound internet traffic doesn't touch it. Isolating cuts both.

## The club in the third reading

**Cut outbound traffic.** The list is going out over the internet and doesn't come back; the people taking payments use the club's network and go on working. **Whoever leads** decides, because more than 10 minutes have gone by, and notes that the treasurer didn't answer. The open connections may be lost, and the address with them, unless they are still on the list or another machine keeps them. The review can be in an hour: if the program is still there, the cut stays. Isolating also stops it, but leaves the three people without work.
