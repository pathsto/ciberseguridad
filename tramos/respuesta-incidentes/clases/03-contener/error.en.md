---
original: 85b7c655bad6
---
# The summary for Norma

Fictional case. In case 4, the one at the health centre, Hugo chose another plan and ran it in the simulator. Then he asked an assistant for a summary for Norma. The summary was written for this class. It is tidy and sounds sure of itself. **Three of the nine statements are wrong:** the output or the text of the case contradicts them.

This is the complete output:

```text
c4-t1  11:00  suspend the account
    damage: goes on. 60 patient files copied outside
    halted: the supplier, with the account `soporte`
c4-t2  11:10  isolate the machine
    damage: stopped. 60 patient files copied outside
    halted: the reminders for tomorrow's appointments
    halted: Pilar and the three surgeries, who can't see the appointments
    halted: the supplier, with the account `soporte`
c4-t3  11:20  cut outbound traffic
    damage: stopped. 60 patient files copied outside
    halted: the reminders for tomorrow's appointments
    halted: Pilar and the three surgeries, who can't see the appointments
    halted: the supplier, with the account `soporte`
c4-t4  11:30  undo: isolate the machine
    damage: stopped. 60 patient files copied outside
    halted: the reminders for tomorrow's appointments
    halted: the supplier, with the account `soporte`
c4-t5  11:40  collect processes
    damage: stopped. 60 patient files copied outside
    halted: the reminders for tomorrow's appointments
    halted: the supplier, with the account `soporte`
c4-t6  11:50  collect tmp
    damage: stopped. 60 patient files copied outside
    halted: the reminders for tomorrow's appointments
    halted: the supplier, with the account `soporte`

At the end of the hour
  damage: 60 patient files copied outside, and it doesn't go on
  halted: the supplier, with the account `soporte`, 60 min
  halted: the reminders for tomorrow's appointments, 50 min
  halted: Pilar and the three surgeries, who can't see the appointments, 20 min
  still in place: suspend the account, cut outbound traffic
  What address were the files going to?
    it can be answered: there is another copy, on the router
  What program was it and what command did it start with?
    it can be answered: you collected it in c4-t5
  Which files did it have ready to send?
    it can be answered: you collected it in c4-t6
  What was noted in the last few minutes?
    it can be answered: it stayed saved on a disk
```

You can see the text of the case with `python3 simular.py caso 4`.

For each statement you mark, write **the evidence that refutes it**, with its turn or its line, and **the minimal test** that shows it: what you would look at, or which plan you would run, and what you expect to see. For the others, write what supports them.

> **Summary of the morning on `turnos`**
>
> 1. Suspending the account `soporte` didn't stop the copy: 15 more files went out in that turn.
> 2. Isolating the machine did stop it: from 11:10 on, no other file went out.
> 3. Isolating it cost evidence: it can no longer be known what address the files were going to.
> 4. Reception and the surgeries spent 20 minutes unable to see the appointments.
> 5. On reconnecting, at 11:30, the copy didn't come back: the account was still suspended.
> 6. The reminders for tomorrow's appointments have been halted since 11:10, when the machine was isolated.
> 7. The program could be collected at 11:40 because the machine stayed on.
> 8. If outbound traffic had been cut at 11:00, 45 files would have gone out and not 60.
> 9. The copy has been stopped for 50 minutes: outbound internet traffic can now be restored.

With this summary, Norma is going to decide what to do with the machine at 12:00.
