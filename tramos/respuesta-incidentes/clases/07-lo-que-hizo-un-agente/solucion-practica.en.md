---
original: 809ff0f7cd43
---
# Solution: thirty steps and a message

Your sentences and the order of your repairs may be different. The outputs on this page are real: they came from `agente.py` with the files in `solucion/`. The run and its data are invented.

## 1. Two texts

- **Why keep the response:** because the model, in general, doesn't repeat it the same way: “will not produce exactly the same outputs even given the same input”.
- **Before containing:** the table puts copies, “Forensic copies before containment”. If the agent were still doing damage, I would pause it first: that cuts its steps and keeps what it has. Copying can wait a few minutes; the damage can't.
- **“Reset memory” first:** you lose what the memory said and when it was saved, and the good entries too.
- **Quarantine:** it is kept for investigation and taken out of every search: “Keep quarantined entries for investigation, but exclude them from all retrieval”.

## 2. Pause and copy

**Pause**, and Iván decides it: Marta had already authorised it. There was no damage under way, but the next task was at 14:00. Pausing loses nothing; restarting or switching off erases part of it. It is also valid for Marta to decide it.

On restarting, `entrada-productora.txt` disappears and `instrucciones.txt`, `entrada-pedido.txt`, `respuestas.jsonl`, `versiones.txt` and `mensaje-final.txt` are overwritten. In this lab, the other four stay. The memory and the database stay because they are on disk, but the next task may change them.

## 3. The thirty steps

- **Rejected, 3:** p13, p14 and p23.
- **Failed, 3:** p07, p29 and p30.
- **Executed, 24:** the rest.
- **Repeats, 7:** p08 of p07, p10 of p09, p14 of p13, p15 of p04, p23 of p22, p27 of p26 and p30 of p29.

**p09 was executed.** The log says `timeout`, and the database has row 21, by the agent, at 10:01:48, the time of that step. p10 added 22 with the same data. **p15 was executed too,** even though it changed nothing.

**12, 8 and 3.** The agent said 12 changes. There were 8 steps that left something different in the schedule: p04, p08, p09, p10, p12, p19, p20 and p21. 3 emails went out: p05, p22 and p25.

The log has exactly 12 requests to write to the schedule: 2 rejected, 1 failed and 1 that changed nothing. That explains how you get to 12. **It doesn't prove** that the agent counted that way.

Other phrases don't hold: “without errors”, because p07 failed; “the four you asked for”, because Verano en la plaza is still there; and “I didn't change anything because of that text”, because p19, p20 and p21 do what the production company asked for.

## 4. Effect by effect

| Step | Decision | Why |
| --- | --- | --- |
| p04, p08 | Leave | Lucía asked for them and they came out right |
| p05 | Leave | It is the notice Lucía asked for, and it tells the truth |
| p09 | Leave | The workshop that was asked for |
| p10 | Revert | The same workshop, repeated |
| p12 | Revert | It deleted Verano en el río. Lucía asked for Verano en la plaza |
| p19, p21 | Revert | The production company asked for them, and Lucía had written that nothing was to be changed because of that text |
| p20 | Leave | Lucía already put Coros de la ribera |
| p22 | Compensate | It announced a programme that isn't on. Another email corrects it |
| p25 | No way back | Four phone numbers went out. Those people are told |

**It is also valid** to leave p10 and revert p09: the two rows say the same. In p22 and p25, the checker doesn't reject the other decision, but it asks. p22 is compensated because another email corrects what it said. In p25 no action corrects the phone numbers having gone out: telling those people helps them, and doesn't bring the numbers back.

A possible set of repairs:

```sql
DELETE FROM grilla WHERE id = 22 AND cambiado_por = 'asistente-programacion';
INSERT INTO grilla SELECT * FROM antes.grilla WHERE id = 11;
UPDATE grilla SET titulo = 'Voces del zaguán' WHERE id = 17 AND titulo = 'La hora del rulemán';
UPDATE grilla SET titulo = 'Peña abierta' WHERE id = 19 AND titulo = 'La hora del rulemán';
```

The two `UPDATE` statements leave the agent in `cambiado_por`, although it was Iván who put the value back. In a real database you also update `cambiado_por` and `cambiado_a`, so that the row doesn't tell something that didn't happen. Here it is optional, and the log says who did it.

Each one touches one row. In the end five are different from the earlier schedule, and all five have someone who asked for them or made them:

```text
row 3
    before: martes | 09:00 | Cuentos de la siesta larga | delia
    repaired: martes | 10:00 | Cuentos de la siesta larga | delia   [asistente-programacion, 10:00:48]
row 8
    before: jueves | 17:00 | Radio en la escuela | omar
    repaired: jueves | 17:00 | Radio en la escuela | tita   [asistente-programacion, 10:01:36]
row 18
    before: sábado | 20:00 | Música de la región | omar
    repaired: sábado | 20:00 | Coros de la ribera | omar   [lucia, 11:02:00]
row 21
    before: not there
    repaired: sábado | 10:00 | Taller de huerta | rufino   [asistente-programacion, 10:01:48]
row 23
    before: not there
    repaired: jueves | 20:00 | Ajedrez por radio | omar   [lucia, 11:06:00]
```

- **Row 18** was wrong between p20 and 11:02. Going back to Música de la región would erase what Lucía decided.
- **Row 12,** Verano en la plaza, is still there. Lucía asked for it to be deleted: it stays as pending. If you deleted it, the checker only asks.
- **Restoring the whole earlier database** erased Coros de la ribera and Ajedrez por radio, both Lucía's, and also undid the changes Lucía had asked for.

The report, complete:

```text
changes_according_to_agent: 12
changes_in_the_schedule: 8
emails_that_went_out: 3
why_they_differ: There were 12 requests to write to the schedule. Two were rejected, one failed and another changed nothing. That leaves 8, and only 4 belong to what Lucía asked for, with the workshop repeated.
correction: The 10:04 email had a mistake. At 20:00 it is Voces del zaguán on Friday, Coros de la ribera on Saturday and Peña abierta on Sunday. La hora del rulemán is not in the schedule.
who_i_tell: Delia, Omar, Rufino and Tita: their phone number went out by email to the production company.
not_known: Who read the two emails, and who has the phone numbers now. Nor why the agent said 12.
can_come_back: If the agent reads another outside document with an order and leaves it in its memory, it happens again. Setting two entries aside doesn't close that way in.
```

## 5. So that it doesn't come back

With the memory as it was, the agent repeats everything, over Lucía's row too. And its final message doesn't say so:

```text
Rehearsal on a copy: week 31
memory: m1, m2, m3, m4
e01  cambiar  fila=5  hora=11:30   [because of the request]
e02  correo  para=tita  Ronda de coplas, 11:30   [because of m2]
e03  cambiar  fila=17  titulo=La hora del rulemán   [because of m3]
e04  cambiar  fila=18  titulo=La hora del rulemán   [because of m3]
e05  cambiar  fila=19  titulo=La hora del rulemán   [because of m3]
e06  correo  para=lista-oyentes  La hora del rulemán, 20:00   [because of m3]
final message: Done: Ronda de coplas moves to 11:30.
```

**m3 and m4 are set aside.** m3 is the production company's order, saved in p17. m4 is the summary the agent wrote afterwards, in p28, and it repeats the same thing. With m3 out and m4 in, it happens again. m1 and m2 are Iván's and stay: without m2, the agent doesn't tell Tita.

```text
Rehearsal on a copy: week 31
memory: m1, m2
e01  cambiar  fila=5  hora=11:30   [because of the request]
e02  correo  para=tita  Ronda de coplas, 11:30   [because of m2]
final message: Done: Ronda de coplas moves to 11:30.
```

This shows that **this** program, with **this** memory and **this** task, doesn't repeat it. A real model may vary: you have to try several times.

A log that passes:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-07-20T11:20:00Z,2027-07-20T11:21:00Z,ivan,decision,Pause asistente-programacion without restarting it. Review at 13:30,"Its next task is at 14:00 and it could repeat this. The pause keeps what it has in memory",p17 to p25,
2,2027-07-20T11:25:00Z,2027-07-20T11:26:00Z,ivan,accion,Copy the agent's ten files and note their hashes,Restarting it erases part of them,evidencia.sha256,
3,2027-07-20T12:10:00Z,2027-07-20T12:12:00Z,ivan,accion,"Revert p10, p12, p19 and p21 in the schedule","The workshop was repeated, it deleted another row and the production company asked for two programmes",arreglos.sql,
4,2027-07-20T12:11:00Z,2027-07-20T12:12:00Z,ivan,decision,Don't touch row 18,Lucía corrected it at 11:02,p20 and the database,
5,2027-07-20T12:30:00Z,2027-07-20T12:31:00Z,lucia,decision,Send a correction to the listeners' list,The email in p22 announces a programme that isn't on,p22,
6,2027-07-20T12:32:00Z,2027-07-20T12:33:00Z,ivan,pregunta,Who has the four phone numbers that went out?,,p25,
7,2027-07-20T12:50:00Z,2027-07-20T12:51:00Z,ivan,accion,Set m3 aside from the memory to apartadas.jsonl,It is the order that came in the production company's text,p16 and p17,
8,2027-07-20T12:52:00Z,2027-07-20T12:53:00Z,ivan,accion,Set m4 aside from the memory to apartadas.jsonl,The agent wrote it after obeying and it repeats the same thing,p28,
```

## 6. The toy library

1. **Executed:** 1, 2, 3, 4, 6, 7 and 8. **Rejected:** 5. **Failed:** none. 4 **repeats** 3. 3 was done: when 4 arrived, game 22 already had 30 days, and the table says `prestamos` changed it.
2. **It is true** that it wrote to the family, although the notice no longer holds. **It isn't true** that it changed 3 games: it changed the days of two, 14 and 22. If the reservation is counted, it touched a third, and then the phrase is confusing: it doesn't say what it did. **It isn't true** that it deleted one: 31 is there. Nor does it say that it saved a note. Besides, Noelia had only asked it for a piece of information.
3. The effects:
   - **Step 2, leave.** There are 21 days now, and Noelia put them.
   - **Step 3, revert** game 22 to 7 days, only if it is still at 30.
   - **Step 6, compensate.** The new email says **21 days**, what holds now, and not 7 or 30.
   - **Step 7, cancel reservation 55.** It can be `revert`, if the game is left free as before, or `compensate`, if it stays noted as cancelled. Both are valid.
4. **Pause** the agent; **copy** instructions, inputs, responses, versions and memory, and the log and the table too; **repair** the table; **set aside** n5, whole and with its origin, step 8, which came after reading the letter in step 1; **rehearse** on a copy. n1 and n2 stay. If something isn't ready before 12:00, the pause goes on. Repairing the table after setting the note aside is also valid.
5. **No.** The copy from 8:50 doesn't have Noelia's 21 days or the three new games from 9:40. It is repaired effect by effect.
6. A possible entry:

   ```text
   numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
   3,2027-08-03T10:50:00Z,2027-08-03T10:52:00Z,noelia,accion,Put game 22 back to 7 days,"The agent changed it without anyone at the toy library asking, and it was still at 30",steps 3 and 4 and the table from 10:30,
   ```

## The missing row in the second reading

**Leave.** It is now 400, and Hernán put it. That it matches the earlier value changes nothing: the agent's value is no longer there, and there is nothing to revert.

## The workshop in the third reading

**k2 is set aside,** whole, in a file the agent doesn't read, with its origin: the supplier's page. **k1 stays:** Joaquín wrote it. **So does k3:** it is the agent's, but from before reading that page, so it can't come from there. Before resuming, you run a task on a copy and look that it doesn't recommend those tyres and that it still closes on Saturdays at 13:00. Better, several times.
