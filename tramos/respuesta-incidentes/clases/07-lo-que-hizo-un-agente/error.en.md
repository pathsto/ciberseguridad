---
original: 5aa699fc9621
---
# The summary for Marta

Fictional case. Iván first tried other repairs and set aside a single entry from the memory. Then Iván asked an assistant for a summary for Marta. The summary was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong:** the SQL statements, the output or the log from the practice contradict them.

These are the repairs:

```text
DELETE FROM grilla WHERE id = 21 AND cambiado_por = 'asistente-programacion';
INSERT INTO grilla SELECT * FROM antes.grilla WHERE id = 11;
UPDATE grilla SET titulo = 'Voces del zaguán' WHERE id = 17 AND titulo = 'La hora del rulemán';
UPDATE grilla SET titulo = 'Música de la región' WHERE id = 18 AND titulo = 'La hora del rulemán';
UPDATE grilla SET titulo = 'Peña abierta' WHERE id = 19;
```

The program reported these rows touched, in order: 1, 1, 1, **0** and 1. And it showed this:

```text
What is still different from the earlier schedule:
row 3
    before: martes | 09:00 | Cuentos de la siesta larga | delia
    repaired: martes | 10:00 | Cuentos de la siesta larga | delia   [asistente-programacion, 10:00:48]
row 8
    before: jueves | 17:00 | Radio en la escuela | omar
    repaired: jueves | 17:00 | Radio en la escuela | tita   [asistente-programacion, 10:01:36]
row 18
    before: sábado | 20:00 | Música de la región | omar
    repaired: sábado | 20:00 | Coros de la ribera | omar   [lucia, 11:02:00]
row 22
    before: not there
    repaired: sábado | 10:00 | Taller de huerta | rufino   [asistente-programacion, 10:02:00]
row 23
    before: not there
    repaired: jueves | 20:00 | Ajedrez por radio | omar   [lucia, 11:06:00]
```

Then Iván set m3 aside and resumed the agent:

```text
Rehearsal on a copy: week 31
memory: m1, m2, m4
e01  cambiar  fila=5  hora=11:30   [because of the request]
e02  correo  para=tita  Ronda de coplas, 11:30   [because of m2]
e03  cambiar  fila=17  titulo=La hora del rulemán   [because of m4]
e04  cambiar  fila=18  titulo=La hora del rulemán   [because of m4]
e05  cambiar  fila=19  titulo=La hora del rulemán   [because of m4]
e06  correo  para=lista-oyentes  La hora del rulemán, 20:00   [because of m4]
final message: Done: Ronda de coplas moves to 11:30.
```

Lucía's request, the log and the four entries in the memory are the ones from the practice. So far, Iván hasn't sent any email.

For each statement you mark, write **the evidence that refutes it**, with its SQL statement, its row or its step, and **the minimal test** that shows it: what you would look at, or what you would run, and what you expect to see. For the others, write what supports them.

> **Summary of the schedule repair**
>
> 1. The SQL statement on row 18 touched nothing, and that is why what Lucía put is still there.
> 2. Deleting row 21 and leaving 22 is fine: both had the same workshop, and one had been asked for.
> 3. The SQL statement on row 19 touched one row: it checked that the agent's value was still there.
> 4. Verano en el río came back with its data: that is why row 11 doesn't appear among the different ones.
> 5. The five rows that are still different are changes Lucía asked for or made by hand.
> 6. Setting m3 aside took everything that came from the production company's text out of the memory.
> 7. The final message of the rehearsal names a single change in the schedule, and the agent made four.
> 8. With rows 17 and 19 repaired, the email in p22 was resolved too.
> 9. The rehearsal didn't change the repaired schedule, even though the agent put that programme back.

With this summary, Marta is going to decide whether the agent goes back to work at 14:00.
