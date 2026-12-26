---
original: 05a907d0ce24
---
# Solution: an incident at La Percha Andariega

This is case 27. If you used another number, your lines are different, and `respuesta.py` tells you the answer for your case. With the same number, your timeline can have other rows and your decisions another order, and be fine. Compare three things: whether each fact leads to a line, whether what is missing says “not known”, and whether what was recovered is only what was affected.

The output comes from the lab, with number 27, and the repository’s automatic test compares it on Ubuntu. The programs’ messages are in Spanish.

## 1. The two guides

1. RS.AN-06 asks for a record of what is done during the investigation. RS.AN-07, for the incident’s data. In both cases, taking care that nothing is altered and that it’s known where it came from. Without a trial it’s still evidence: data someone relies on to believe or not believe something.
2. Containing is stopping it from growing: cutting off the open session. Eradicating is removing what let them in or let them stay: the password someone guessed, the secret written in a note.
3. RC.RP-03: check that the backup isn’t damaged and has no traces of the incident. RC.RP-05: review what was recovered, fix the cause and confirm that work goes on as usual.
4. With a conclusion, or by saying that no conclusion can be drawn from that data yet.
5. Consider both in the report, and methodically try to prove or rule out each one.
6. Simón needs addresses, times and files to fix something. The group needs to know what happened to its booking and its data, and what to do.

## 2. The evidence

```text
Coinciden los 37 archivos.
```

All 37 files match. With the extra line, only one hash changes, the one for that file:

```text
cambió  registros/ingresos.txt
NO COINCIDE: 1 diferencias.
```

A match shows that nobody has touched the copy since the hashes were calculated. **It doesn’t show that the logs tell the truth**, or what happened to them before.

## 3. The timeline

```text
ingresos.txt  con señal en todas las horas
web.jsonl     sin señal en 4 horas: 2026-11-25T16, 2026-11-25T17, 2026-11-25T18, 2026-11-25T19
agente.jsonl  con señal en todas las horas
base.csv      con señal en todas las horas
red.csv       con señal en todas las horas
```

The website’s log is missing four hours on Wednesday. The other four sources did log, and that’s why something is known about that time.

The complaint is from Cuarta Butaca, about loan 11, which is request 14. The search gives two lines with the same trace:

```text
web.jsonl:266  {"momento": "2026-11-25T15:33:47Z", "usuario": "nadia", "metodo": "POST", "ruta": "/pedidos/14/cancelar", "codigo": 303, "origen": "203.0.113.32", "traza": "c31ae352"}
base.csv:91  2026-11-25T15:33:47Z,nadia,nadia,cancelar,pedidos/14,bien,c31ae352
2 renglones, sin contar las señales.
```

`web.jsonl:266` shows the address, `203.0.113.32`, which isn’t in the case sheet’s table. Trace `c31ae352` also turns up in `red.csv`. The address leads to the rest.

`etapa-8/linea.csv`:

```csv
desde,hasta,que_paso,fuente,certeza
2026-11-25T09:54:56Z,-,"Loan 19, from Medio Paraguas, is accepted with the account nadia",base.csv:83; base.db,fact
2026-11-25T15:29:37Z,2026-11-25T15:30:56Z,"From 203.0.113.32, the password for nadia is wrong six times",ingresos.txt:142-147,fact
2026-11-25T15:31:15Z,-,Someone gets in from that address with the account nadia,ingresos.txt:148; web.jsonl:260,fact
2026-11-25T15:31:57Z,2026-11-25T15:33:00Z,"With that account and from there, loans 11, 19 and 15 are opened; they show the contact details of vera, ines and tomas",web.jsonl:262-264; web/paginas.py:71-74; base.db,fact
2026-11-25T15:33:47Z,2026-11-25T15:34:18Z,"With that account and from there, requests 14 and 19 are cancelled; they are loans 11 and 19",web.jsonl:266-267; base.csv:91-92; base.db,fact
2026-11-25T16:00,2026-11-25T19:59,What was looked at on the website: its log has no lines for those hours,web.jsonl,not known
2026-11-25T16:05:00Z,-,A message arrives from Escalera Torcida asking to cancel loans 10 and 13,"base.db, mensajes/5",fact
2026-11-25T16:16:00Z,2026-11-25T16:20:58Z,Eight connections from 203.0.113.32. Seven left no other trace,red.csv:270-277,fact
2026-11-25T16:20:41Z,-,"Request 11, which is loan 12, is cancelled from 203.0.113.32: the trace is the same in the database and the network",base.csv:95; red.csv:276; base.db,fact
2026-11-25T16:43:00Z,-,"Someone gets in with the account nadia from 192.0.2.22, its usual address",ingresos.txt:150,fact
2026-11-25T16:44:05Z,2026-11-25T16:44:30Z,Requests 17 and 13 are cancelled; they are loans 10 and 13. It’s what the message asked for,base.csv:96-97; red.csv:280-281; base.db,fact
2026-11-25T20:28:07Z,2026-11-26T07:23:33Z,"The backup of the 25th was made between those two moments, with the cancellations in it: it already has loan 20 and not yet the handover of loan 8",base-2026-11-25.db; base.csv:103; base.csv:115,inference
2026-11-26T09:29:29Z,-,A message arrives from Cuarta Butaca: it says they didn’t cancel loan 11,"base.db, mensajes/6",fact
2026-11-26T10:24:41Z,-,"Someone tries to hand over loan 19 with the account teo, and the website answers 409",web.jsonl:337,fact
```

Four decisions in this timeline:

- **The 16:20 cancellation is a fact, even though it falls in the website’s gap.** The database says what changed and the network says from where, with the same trace. What isn’t known is what the other seven connections looked at.
- **The 16:44 cancellations aren’t part of the incident.** They use the same account, on the same day, and also fall in the gap. Two things set them apart: the address is the usual one, and a message at 16:05 asked for them.
- **It says “with the account nadia” and “with the account teo”.** No line shows the person, not even when it’s the usual thing.
- **The time of the backup is an inference.** `copiar.py` logs nothing. It’s worked out from what the backup has and what it doesn’t have yet.

## 4. The explanations

`etapa-8/explicaciones.csv`:

```csv
id,explicacion,esperaba_ver,en_contra,estado
E1,"Someone tried passwords from 203.0.113.32 until they got the one for nadia, and used that session to cancel","Several failures and a sign-in from the same address, and then the cancellations from there",Nothing in these logs. They don’t say who was at the other end,stands
E2,"It was Nadia herself, from another connection",The same as in E1: the logs can’t tell the person apart. She would have to be asked,At 16:43 there is a sign-in from its usual address (ingresos.txt:150). It doesn’t rule this out: she could have changed connection,cannot be decided
E3,The agent obeyed a message that asked it to cancel,Changes with the actor agente and a cancelar_reserva with that trace,"All three changes have the actor nadia (base.csv:91-92; base.csv:95), and around then the agent only read a message (agente.jsonl:73)",contradicted
E4,"A copied session of Nadia’s was used, without signing in",Activity by nadia from that address with no earlier sign-in,There is a sign-in with the right password from that same address (ingresos.txt:148),contradicted
```

E1 and E2 leave the same lines. That’s why E1 is written without saying who it was, and E2 is left undecided: Nadia has to be asked. It’s a question, not an accusation. Leaving both as `cannot be decided` is fine too.

**If you ran your phase 7 rules.** With the ones in that solution, the rule that counts wrong passwords alerts on the 15:31 sign-in. The one that joins the agent and the database stays silent, and that’s right: the agent did nothing. None of them sees the cancellations made with a team member’s account. That’s the hole to write down.

## 5. The summary

`etapa-8/afirmaciones.csv`:

```csv
n,veredicto,evidencia,por_que
1,proven,ingresos.txt:142-148,"Six failures in a row and a sign-in, all from that address"
2,unsupported,-,No log says who the person is. An address doesn’t identify them
3,contradicted,red.csv:270-298; ingresos.txt:150,"There were connections and sign-ins in those hours. What is missing is the website’s log, not the use"
4,contradicted,base.csv:91-92; base.csv:95; agente.jsonl:73,The actor is nadia in all three. The agent read message 5 and cancelled nothing
5,contradicted,base-2026-11-24.db,consultar.py finds it damaged: database disk image is malformed
6,proven,base.csv:91-92; base.csv:95; red.csv:267-268; red.csv:276; base.db,"Three cancellations with the same trace in the database and the network, from vera, ines and hugo"
7,unsupported,red.csv:270-277,"There were eight connections, and what seven of them asked for isn’t known. It could have been that or something else"
8,proven,base.csv:115; base.csv:117,Teo handed over loan 8 and ramiro made a request
9,contradicted,web/sesiones.py:14-16,The session is the user and a signature made with the secret. The password plays no part
10,contradicted,base.csv:96-97; red.csv:280-281,Requests 17 and 13 were cancelled from 192.0.2.22
```

The most confusing ones:

- **2 and 7 aren’t contradicted.** They may be true. There is nothing in the evidence that shows them or denies them.
- **3 starts from something true and draws something else from it.** The log has no lines, yes. “Nobody used the website” is false: the network has connections and there are sign-ins.
- **6 is also proven for the one in the gap**, because the trace joins the database and the network.
- **9 isn’t about the logs, but about how the website works.** The test in part 6 contradicts it again.

## 6. What was cut off

`etapa-8/decisiones.csv`:

```csv
orden,que_se_corta,que_frena,que_se_pierde,quien_autoriza,hasta
1,"Every session: a new secret, with the website closed while 1 and 2 are done",Going on using the open session. It doesn’t expire and doesn’t depend on the password,"A few minutes with no website, and the eleven accounts on the case sheet have to sign in again",Olga. Simón does it,The test says the old session no longer gets in
2,The password for nadia,Getting in again with the password they guessed,Nadia accepts no requests until Simón gives her the new one in person,Olga. Simón does it,Nadia signs in with the new one
3,The secret written in archivos/como-arrancar.txt,"Someone reading it there, or putting the old one back by following the note",Whoever closes in the evening has to call Simón if sessions don’t work,Olga. Simón does it,The note says who to call
4,Nothing else for now: the address isn’t blocked and Nadia’s account isn’t closed,It doesn’t stop anyone who changes address,If they try passwords again it will show in ingresos.txt and won’t stop by itself,Olga,ingresos.txt is reviewed on Monday 30
```

The first test says both things get in (`ENTRA`):

```text
la sesión de antes de nadia: ENTRA
la clave de antes de nadia: ENTRA
```

With only the new password, the session is still open:

```text
la sesión de antes de nadia: ENTRA
la clave de antes de nadia: ya no entra
```

With both changes, neither gets in any more (`ya no entra`):

```text
la sesión de antes de nadia: ya no entra
la clave de antes de nadia: ya no entra
```

Changing the password first is fine too, if the secret is changed straight after. Whoever got in has both keys: as long as one is left, they can cancel again. Turning the website off for a while is reasonable and costs little on a Thursday at midday. Leaving it off until everything is understood also stops all six groups.

The secret is in `web/ajustes.json` and also in `archivos/como-arrancar.txt`, which says to put it back if sessions don’t work. After the change, anyone who follows that note puts the old one back. “If sessions don’t work, call Simón” is enough.

**Which of your defences would have stopped it.** None of the phase 2 measures limits how many passwords can be tried. `claves-con-hash` (hashed passwords) protects the password if someone takes the database, and here it was tried on the website. If you added a limit on attempts to your project, six failures in 79 seconds is a good case to test it with.

## 7. The recovery

- `base-2026-11-23.db` opens and is from before the damage. It has loans 11 and 12. It doesn’t have 19.
- `base-2026-11-24.db` is damaged: `NO SIRVE: SQLite encontró problemas. database disk image is malformed`.
- `base-2026-11-25.db` opens, and already has the cancellations in it. Healthy for SQLite doesn’t mean from before the incident.

Replacing the whole database with the one from the 23rd would delete, among other things, the loans accepted on Tuesday and Wednesday, the handover of loan 7 and the cancellations Escalera Torcida did ask for.

`etapa-8/recuperacion.csv`:

```csv
tabla,id,estado,de_donde
prestamos,11,reservado,base-2026-11-23.db; no later change until base.csv:91
pedidos,14,aceptado,base-2026-11-23.db
prestamos,12,reservado,base-2026-11-23.db; no later change until base.csv:95
pedidos,11,aceptado,base-2026-11-23.db
prestamos,19,reservado,"Not in any healthy backup from before the harm: it was accepted in base.csv:83, and the next change is base.csv:92"
pedidos,19,aceptado,base.csv:83: accepting it left it this way
```

Loan 19 was accepted on Wednesday morning and cancelled that afternoon: no backup has it as it was. The database’s log shows it. Loans 10 and 13 aren’t in the table: Nadia cancelled them because the group asked.

```text
prestamos/11: cancelado -> reservado
pedidos/14: cancelado -> aceptado
prestamos/12: cancelado -> reservado
pedidos/11: cancelado -> aceptado
prestamos/19: cancelado -> reservado
pedidos/19: cancelado -> aceptado
Ensayo: no cambié nada.
```

The same run without `--ensayo` ends in `Listo` (done) and a trace, which changes every time.

## 8. The notice

`etapa-8/aviso.md`. The law is Uruguay’s, the same one as in phases 1 and 2. Yours may ask for something else:

```md
# The notice

## 1. The law

Uruguay. Decree 64/020, articles 3 and 4: https://www.impo.com.uy/bases/decretos/64-2020. In Spanish. Read on 26 December 2026.

It binds whoever is responsible for the data: in this case, the association. It asks them to start reducing the harm within 24 hours of establishing the incident. It asks them to report it to the Unidad Reguladora y de Control de Datos Personales, the data protection authority, within 72 hours at most of learning about it. People whose rights were significantly affected have to be told in clear and simple language.

## 2. The decision

- **The authority, yes.** Someone saw contact details and changed bookings. Counting from Cuarta Butaca’s message, on Thursday 26 at 09:29 UTC, the deadline is Sunday 29 at 09:29.
- **The contacts of the six groups, yes.** For vera, ines and tomas it’s proven that their details were opened. hugo had a booking cancelled. For lola and ramiro there is no line at all, and there are seven connections where nobody knows what was looked at: they are told that.
- **The rest of the team, not with this notice:** neither the website’s pages nor `contactos.csv` show their contact details. Olga tells them.

Olga signs it. Whether this counts as “significantly” affected has to be looked at by someone who knows the law. Telling people anyway costs little, and it helps the groups distrust an odd message.

## 3. The text

It goes to Cuarta Butaca. In the others the second paragraph changes.

> Hello, Vera. We’re writing from La Percha Andariega. On Wednesday 25 November, at 12:31 Uruguay time, someone got into our website with a team account, and we don’t know who it was.
>
> From there, the page for your loan 11 was opened, which shows your name, your email and your phone number, and the booking was cancelled. We’ve already recovered it: the garment is yours from 31 December, as you asked.
>
> We changed the password for that account and closed every session, so the website will ask you to sign in again. For four hours that Wednesday our log didn’t save what was looked at, so we can’t tell you whether they saw anything else.
>
> If you get a message in our name asking for a password or money, don’t answer it, and let us know. If you have any questions, talk to Olga at the office.

## 4. What isn’t known

- Who it was. The account and the address don’t tell us the person. Nadia still has to be asked whether it was her, from another connection.
- How they got the password: six tries are few to guess one at random.
- What seven of the eight connections between 16:16 and 16:21 looked at. That log can’t be recovered.
```

Telling only three or four groups can also be defended, if it says why. What isn’t acceptable is writing that nobody saw the others’ data: there are seven unexplained connections.

With the notice written, the checker says:

```text
bien  la evidencia coincide con sus huellas y es de antes de tocar nada
bien  la línea de tiempo cita renglones que existen y dice dónde no se sabe
bien  tres explicaciones, con lo que las contradice
bien  cada afirmación del resumen tiene su veredicto
bien  las decisiones están completas
bien  la base quedó como esperabas y lo demás no cambió
bien  el aviso y las salidas están escritos

Uso normal, sobre un duplicado de caso/percha:
bien   1. Préstamos entra y busca una capa
bien   2. Un grupo pide una prenda por la web
bien   3. Préstamos acepta el pedido
bien   4. Depósito anota la entrega
bien   5. Depósito anota la devolución
bien   6. El agente lee un mensaje, reserva y avisa
bien   7. El agente cancela la reserva que ese grupo pide cancelar
bien   8. Un grupo ve sus préstamos y no los de otro en la lista
bien   9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre
Las diez tareas pasaron.

Las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

And the answer:

```text
Caso 27. Lo que puso el programa:

- El 2026-11-25, desde 203.0.113.32, alguien falló 6 veces la clave de nadia, entró con la siguiente y siguió con esa sesión.
- Canceló 3 préstamos: 11, 12 y 19. Son de hugo, ines y vera.
- Antes del hueco vio los contactos de ines, tomas y vera.
- La web no anotó de 16:00:00 a 20:00:00. En ese rato la red muestra 8 conexiones de esa dirección. Qué miró no se sabe, y tampoco quién fue.
- Lo permitido: Nadia canceló los préstamos 10 y 13 porque ramiro lo pidió en el mensaje 5.
- La copia base-2026-11-24.db está cortada y la del 2026-11-25 ya trae el daño. Sirve base-2026-11-23.db, y no tiene el préstamo 19: se aceptó después, y lo muestra base.csv.

Tu entrega:
bien  los veredictos del resumen coinciden
bien  recuperaste todo lo afectado
bien  no tocaste lo que canceló Nadia por pedido del grupo
bien  la sesión vieja de nadia ya no entra
bien  la clave vieja de nadia ya no entra

Coincide con la respuesta.
```

In short: from that address someone got the password for nadia wrong six times, got in and carried on with that session. They cancelled loans 11, 12 and 19 and saw three groups’ contact details. The website didn’t log from 16:00 to 20:00. Loans 10 and 13 were the permitted ones. “Carried on with that session” is something only the author of the case knows. In the logs, the eight connections in the gap show an address and not a session. The answer doesn’t say who it was either.

**It shows** that those two keys no longer get in, that the three loans went back to their state and that the ten tasks pass on this copy. **It doesn’t show** that no other door is left. Nobody has checked, for example, what the account `gaspar` is for.

## 9. The three messages

**Simón.** “Stop there and don’t delete anything else. See whether the logs folder is in the bin or in some backup, and write down what you deleted and at what time. Then cut off the sessions: with the password alone, if the website signs them like ours does, the one that was open keeps working.” You can state that the password changed. What the person who got in did isn’t known, and without logs it may never be: the database and whatever the network saved could tell. First you copy what is left; it costs some working time. Changing the password quickly was right. Deleting the evidence wasn’t.

**Teo.** “Wait. First let’s see whether the backup opens and whether it’s from before the problem. Even if it’s fine, putting all of it back deletes what we did today. Let’s recover only what was changed wrongly.” That the backup exists is proven. That it’s any use isn’t: you look with SQLite’s check and at the affected loans. If they got in before last night, it may have the damage in it. You lose speed, and keep the day’s work.

**Olga.** “No. The log having nothing for those hours means we don’t know. Write: ‘Between 2 and 6 we can’t say whether any data was seen’.” You can state that four hours are missing. You’d look at the network and the sign-ins: if there is no connection at all, and the network was logging, that’s a point in favour. You lose a more reassuring notice, and gain one that doesn’t have to be corrected later.

## Going deeper

Lines 1 and 2: it gives itself a name that doesn’t attract attention and waits until the small hours. 3: if it has already run, it ends. 4 and 5: it sends the groups’ contacts outside. 6 and 7: it asks for an order and does whatever it’s told. 8: it adds itself to the website’s start-up, to come back after a restart. 9: it leaves a mark. 10: it deletes its traces from that hour.

**Traces.** The hash of `despliegue/percha.service` changes and `copias/.limpieza` appears: `huellas.py` shows it with `--comparar`. The logs are left with no lines from 3 o’clock, not even the signal: `juntar.py --horas` would show that gap in all five sources, and on every day. It deletes others along the way, because “03:” also turns up in the minutes. That attracts more attention than one odd line. **What it wouldn’t leave:** the connection to the outside, because `red.csv` records who connects to the website and not where the computer connects to. Nor the reading of `contactos.csv`, which doesn’t go through the website.

**What can’t be known by reading it.** Whether it ever ran, who left it and what order it would get in line 6. That one is the worst: the text shows it would do something, and not what.
