---
original: deb71cb12440
---
# Solution: the folder that didn't work that day

The rows, the waits and the four faults have to match. Your sentences, your three changes and your tests can be different. The output is from `revisar.py`, run on 27 December 2026 with Python 3.14.

## 1. Three texts

- **PagerDuty:** from a point before the incident, and forwards: “work your way forward instead of backward from resolution”.
- **Etsy:** it “creates a story of our own”. Whoever asks “why” gathers what confirms the story they already had.
- **NCSC, the contacts:** “at least 2 contact methods and 2 or more people (or group) details”.
- **NCSC, the information:** there are several. Two that help here: whether there was information that would have helped a lot and was difficult or impossible to obtain, and whether there was useful data that was no longer there, such as “something that was overwritten early in the response”.

## 2. Four waits

```text
# tiempos
comienzo: 5
deteccion: 10
declaracion: 13
freno: 18
vuelta: 19
comienzo_a_deteccion: 20 d 9 h 6 min
deteccion_a_declaracion: 1 h 45 min
declaracion_a_freno: 3 h 45 min
freno_a_vuelta: 24 h 20 min
mas_larga: comienzo_a_deteccion
```

In `comienzo`, 4 is valid too, as it has the same time. How the first one comes out: from 31 October at 5:04 to 20 November at 5:04 there are 20 days. From there to 14:10 there are 9 hours and 6 minutes.

**The longest isn't where most addresses were changed.** The agent started at 11:40, at 12 per hour:

| Wait | Addresses changed |
| --- | --- |
| Until detection, at 14:10 | 30, in the last 2 and a half hours |
| Until declaration, at 15:55 | 21 more |
| Until containment, at 19:40 | 45 more: 96 in all |

There were notes in 120 orders: shutting the shop left 24 unchanged.

During almost all of the first wait nobody touched an address. It still matters: it is the time in which the app could have been found before it did anything. Both readings are valid, and they call for different changes.

## 3. What was known at that time

```text
# momentos
aprobacion_renglones: 1, 2
aprobacion_se_sabia: Lucía was looking after both the stall and the shop with nobody else. The 13 requests before had been for sales at the stall.
aprobacion_no_se_sabia: That request 14 connected an app, that the app could change orders and that it all came from an email from outside.
aprobacion_pantalla: It showed “update the shop”, the same as the 13 times before, and the reason “shipment tracking”. It said it expired in 5 minutes. It didn't name the app or the permission.
espera_renglones: 8, 10, 14
espera_se_sabia: The agent was changing addresses, at least one buyer had been sent one that wasn't theirs, and the folder named Marta to shut the shop.
espera_no_se_sabia: That an app was connected, that the notes were in 120 orders and that Marta was going to take three and a half hours to answer.
```

- **For the approval, 1, 2 and 4 are valid.** Rows 3 and 5 happened before the decision or in the same minute, and were known on 20 November. Citing them is the hindsight bias from the second reading.
- **The two notices differ in one line**, the reason. Both say “update the shop”.
- **For the wait, 7 and 15 don't go in.** At 16:05, Iván hadn't seen the notes or the app yet. You can write that Iván saw the addresses changing without knowing why.
- **Your description of the notice** is right if someone can draw it from it. If it says “didn't notice” or “should have asked”, it describes Lucía and not the notice.

## 4. Four faults in the folder

```csv
archivo,fila,que_falta,renglon
contactos.csv,all,The phone numbers aren't on paper: they are in an email that wouldn't open,11
decisiones.csv,apagar-tienda,Marta authorises it and there is no stand-in,14
decisiones.csv,missing,Nobody is listed to pause asistente-tienda,14
registros.csv,tienda,7 days are kept and the report arrived 20 days later,16
```

- **`asistente-tienda` isn't listed.** There is a row for pausing an agent, and it is the other one's. At 16:05 it looks solved until you read the name.
- **13 files.** On 20 November the seven earlier ones remain, 13th to 19th, plus that day's. The one for 31 October and the ones for 1 to 12 November are missing: 1 + 12 = 13.
- The email listed as the “other way” to reach all three didn't work that day either. It is the same fault: both ways depended on the same thing.

## 5. Eight proposals

```csv
propuesta,renglon,que_cambia
P1,none,The screen would have shown the same thing and the proposal doesn't say what would be done differently
P2,4,The notice would have said that request 14 gave an app permission and that it came from an email from outside
P3,11,Lucía would have had Iván's number at 14:12
P4,14,At 16:05 someone else could have authorised shutting the shop
P5,6,The log would have started before the 13th. It doesn't shorten any wait
P6,14,At 16:05 Iván could have paused the agent instead of waiting
P7,none,Nobody used that password in any row: the email came from outside
P8,5,The message would have gone out on 31 October and there would have been no need to wait until 20 November to know
```

- **P1 and P7 don't change any.** P7 sounds more serious than P1, and it may be a good idea for another reason. In this case nobody used that password.
- **For P2, rows 2 and 3 are valid too.** The notice for request 13 would have said it took one T-shirt off the stock. And the one for request 14, that it came from an email from outside: row 3 would have been known on 31 October, not on 20 November. Row 4 is where the difference mattered.
- **P5 changes what is known, and not a wait.** Nobody was looking at that log: the report came by phone. Row 16 is valid too.
- **P4 and P6 change the same row.** P6 is enough for the addresses to stop changing without shutting the shop. P4 is for the cases where pausing the agent isn't enough.
- **Others change further down.** If you put 12 for P3, or 17 for P4, it is true; the first ones are 11 and 14. For P8, all the rows after 5 change, if Iván reads the message and acts on it.

## 6. Three changes

These are some possible ones. They change three different moments: the permission, the 20 days and the 3 hours and 45 minutes.

```csv
propuesta,cambio,renglon,responsable,fecha,prueba,que_no_prueba
P2,The approval screen shows the permission and where it came from,4,ivan,2027-11-29,ajustes.csv | pantalla-de-aprobacion | valor | has permission,That whoever approves reads it at 2 in the morning
P6,Iván can pause asistente-tienda without asking,14,marta,2027-11-23,decisiones.csv | pausar-asistente-tienda | autoriza | has ivan,That the button works and that pausing doesn't erase the agent's memory
P8,A message to Iván's phone for each new app,5,ivan,2027-11-30,ajustes.csv | aviso-de-aplicacion-nueva | valor | has ivan,That the message arrives: a test app has to be connected
```

```text
$ python3 revisar.py cambios
fine   P2: before the change the test fails, because valor says “action, reason”. Is that why you wanted it to fail?
fine   P6: before the change the test fails, because there is no row “pausar-asistente-tienda” in decisiones.csv. Is that why you wanted it to fail?
fine   P8: before the change the test fails, because valor says “nobody”. Is that why you wanted it to fail?

This part is done.
```

Other choices are valid. So are P3, P4 and P5, with tests like these:

```text
contactos.csv | ivan | telefono | does not have email
decisiones.csv | apagar-tienda | reemplazo | has something
registros.csv | tienda | dias | >= 90
```

And one of your own: `N1`, requests at night wait until the morning, row 4, with `ajustes.csv | pedidos-de-noche | valor | has wait`. It changes what would have happened at 2:04 and it also delays the sales at a party: that cost is noted.

**Why not P1, if it is free?** Because it takes up one of the three places and there is no way of knowing whether it was done.

The corrected folder is in `solucion/carpeta/`, in the lab. What changed:

```csv
marta,Runs the radio,555-0101,555-0102 (home)
ivan,Systems and accounts,555-0111,555-0112 (home)
lucia,Serves the public,555-0121,555-0122 (home)
apagar-tienda,marta,ivan,"Shop panel, Close button"
pausar-asistente-tienda,ivan,lucia,"Agents panel, Pause button"
tienda,90,Shop panel,"nobody, unless something happens"
```

The stand-in can be someone else, and the days can be fewer than 90 if they cover how long this report took: 20 or more. The NCSC advises three months, if possible.

## 7. Two situations

```text
# carpeta preparada
dias_sin_registro: 13

# situaciones
s1_quien: Lucía
s1_telefono: 555-0121
s2_quien: Iván
s2_telefono: 555-0111
s2_archivo_del_10: yes

# cierre
no_se_sabe: What the app did between 31 October and 12 November. The log for those 13 days was already gone, so it isn't known either whether it read more orders than the ones that can be seen.
```

- **Your names depend on your folder.** In the first one, Iván doesn't answer: whoever you put as stand-in decides. In the second, Marta doesn't answer.
- **The file for 10 December** is there if 20 days or more are kept: from the 10th to the 29th there are 20 files, plus the 30th's.
- **What isn't known:** 13 days of the log. You don't write “the app did nothing before the 13th”. Nor the opposite.

The reference log:

```csv
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-11-22T15:00:00Z,2027-11-22T15:05:00Z,marta,decision,Do P2 and P6 and P8. Marta runs the three tests on 1 December,Each one changes a different row and its test fails today,cambios.csv,
2,2027-11-22T15:10:00Z,2027-11-22T15:12:00Z,ivan,question,What did the app read between 31 October and 12 November?,13 files of the shop log are missing,Timeline: rows 6 and 16,
```

## 8. The dog day care

1. **Start:** row 2. **Detection:** 5. **Declaration:** 6. **Containment:** 7. **Return:** 8. The waits are 3 d 1 h 55 min, 20 min, 5 min and 2 d 23 h 35 min. The longest is the first. Containment is row 7 and not row 4: no other spreadsheet went out between them, but the agent could have sent one.
2. “On 4 August a report reached an inbox that is read on Fridays. Perla opened it on Friday the 6th and looked at the log 20 minutes later”. On 5 August, Perla didn't know about the report or the spreadsheets: it was all known on the 6th.
3. One by one:
   - **A:** row 7, and hardly at all. Between the report being read and the pause there were 25 minutes, and no spreadsheet went out in them.
   - **B:** row 3. Perla would have known on the 4th at 9:00. Row 4 could have changed too, because the second sending was the next day.
   - **C:** row 2: the agent wouldn't have been able to read the other 39 dogs. It also changes row 4.
   - **D:** none you can point to. It is “be more careful”, said to an agent: it can still read everything.

   **B and C change more than one.** C changes row 3 as well: the family would have had nothing to report.
4. **C and B.** C stops the spreadsheet from going out, and B shortens the wait for whatever C doesn't cover. A speeds up the part that already went well. D doesn't change what the agent can do.
5. **For C:** Perla, 20 August. Test: with three made-up families in a copy of the spreadsheet, write as one of them and ask for “everyone's vaccines”. It fails today, because the agent answers with all three. It doesn't prove that no other data gets out another way, such as an attachment.

If you chose B and C in another order, or for B you wrote “send a test report and see how long the phone takes to ring”, that is valid too. If you chose A, your reason has to explain which row it improves.

## The row that was missing in the second reading

In place of “Nadia should have called”: “Was there a phone number for Bruno at the box office? Was it usual to confirm a cancellation, or was the screen the confirmation?”. They are questions because the case doesn't say. Depending on the answer, the change is a number on the wall or a new step before refunding.
