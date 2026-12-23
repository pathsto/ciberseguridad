---
original: 95aef1f9b977
---
# Reference solution

Your sentences may be different. What has to match are the rows, the numbers and which piece of data decides each case. The outputs are real, from macOS with Python 3.14.3, on 23 December 2026.

## 1. The reading and the papers

- **Why the useful life ends:** a period set from the start runs out, the attacker changes method or the defender fixes the problem. One depends on neither of the two: a third party’s service that was being used changes or closes.
- **What is done:** take it out of detection, to have fewer false positives.
- **From most to least precise:** the server the attacker owns, the cloud service that reassigns addresses and the legitimate site that was attacked, which still gets normal visits.
- **Why it says less:** more and more machines share the same address at the same time, because of the cloud, proxies, VPNs and large-scale address translation (NAT).
- **The prediction:** any will do if the reason is good. The papers that give more than one possible row are the ones that name the same thing twice: `puesto-2` in the inventory, `tomas` in the accounts and `203.0.113.99` on the list.

## 2. Six alerts by hand

| Alert | Inventory | Accounts | Changes | Suspicious | What decides it |
| --- | --- | --- | --- | --- | --- |
| AL-01 | I4 | K5 | — | — | S1 names the address and expired on 1 December. The alert is from the 7th |
| AL-05 | I7 | — | — | S2 | It carries no account. S2 is in force and is shared |
| AL-06 | I5 | K2 | — | — | `puesto-2` and the role of `tomas` don’t change until the 9th at 15:00 |
| AL-07 | I1 | K1 | — | — | C2 is at that time and with that account, but on `catalogo` |
| AL-09 | I6 | K3 | C3 | — | 15:00:00 exactly already belongs to the new period |
| AL-10 | — | — | — | S4 | `tablet-1` isn’t in the inventory. S3 expired in October; S4 holds |

The dash is `ninguna` (none). There was more than one possible row in AL-06 and AL-09, by machine and by account, and in AL-10, by address.

The `ninguna` that is most worrying is the inventory one in AL-10: it’s a machine nothing is known about, connected to a flagged address. You can also defend the changes one in AL-07, because it leaves a deletion with no explanation.

## 3. The corrected query

The four mistakes:

| Mistake | What it did | Did it change the number of rows? |
| --- | --- | --- |
| `inventario` was joined without dates | AL-06 and AL-09 came out twice, with two owners | Yes, two too many |
| `sospechosas` was joined without dates | AL-10 came out twice, and AL-01 showed as flagged | Yes, one too many |
| `cambios` was joined without the machine | AL-07 took the change on `catalogo` | No |
| `COALESCE(i.importancia, 'baja')` | AL-05 and AL-10 ended up as unimportant | No |

So there were **two** that the count doesn’t show. You find them by comparing with the rows done by hand, or by reading each join and asking what is still not being compared.

The three corrected joins. The column becomes `COALESCE(i.importancia, 'sin dato')`:

```sql
LEFT JOIN inventario AS i
    ON i.equipo = a.equipo
    AND i.desde <= a.hora
    AND (i.hasta IS NULL OR a.hora < i.hasta)
LEFT JOIN cambios AS c
    ON c.equipo = a.equipo
    AND c.desde <= a.hora
    AND a.hora < c.hasta
LEFT JOIN sospechosas AS s
    ON s.direccion = a.direccion
    AND s.desde <= a.hora
    AND a.hora < s.vence
```

The result:

```text
$ python3 amancay.py ver
id     dueno       importancia  cuenta                             cambio                                      direccion
AL-01  Irene Paz   media        mostrador (compartida): préstamos  ninguno anotado                             nada vigente
AL-02  Irene Paz   alta         copias: servicio de copias         copia semanal (copias)                      no trae dirección
AL-03  Irene Paz   alta         irene-paz: administra los equipos  copia semanal (copias)                      no trae dirección
AL-04  Tomás Luna  media        no trae cuenta                     ninguno anotado                             señalada
AL-05  Rocío Vera  sin dato     no trae cuenta                     ninguno anotado                             señalada, pero compartida
AL-06  Rocío Vera  baja         tomas-luna: préstamos              ninguno anotado                             no trae dirección
AL-07  Irene Paz   alta         irene-paz: administra los equipos  ninguno anotado                             no trae dirección
AL-08  Irene Paz   alta         irene-paz: administra los equipos  actualizar la base (irene)                  no trae dirección
AL-09  Tomás Luna  alta         tomas-luna: datos de los socios    pasar el equipo a Tomás (irene)             no trae dirección
AL-10  sin dato    sin dato     no trae cuenta                     ninguno anotado                             señalada
AL-11  Tomás Luna  media        asistente-catalogo: agente de IA   revisar fichas viejas (asistente-catalogo)  no trae dirección
AL-12  Irene Paz   alta         sin dato                           ninguno anotado                             no trae dirección
(12 filas, 12 alertas distintas)

$ bash check.sh
Filas: coinciden las de las seis alertas que completaste.
Contexto: entraron 12 alertas y salen 12. Los 60 datos agregados tienen fuente y fecha.
Ninguna trampa cambió una respuesta, ni en Amancay ni en 40 bases más.
Afuera: los ocho pedidos coinciden. Los motivos los comparás vos con la solución.
```

The program says that the rows of the six alerts match; that 12 alerts went in and 12 come out, and the 60 added values have a source and a date; that no trap changed an answer, at Amancay or in the other 40 databases; and that the eight requests match. The full `check.sh` assumes you have already done part 5 too.

**What is missing:**

```text
id
AL-05
AL-10
AL-12
(3 filas)
```

AL-05 and AL-10 have no importance, and AL-12 uses an account that isn’t on the list. The first thing to ask Irene is what `tablet-1` and the account `prueba` are: in both, everything is missing, not a detail.

**If you solved it with `GROUP BY a.id`:** twelve rows come out and they are still wrong. It removes the repeated ones without saying why it keeps one, and AL-07’s change doesn’t move.

## 4. What would have changed

**With today’s inventory** (`i.hasta IS NULL`) twelve rows come out, one per alert, and nothing warns you of the mistake:

```text
$ python3 amancay.py ver AL-06
AL-06
dato         valor                  fuente   fecha
dueno        Tomás Luna             I6       2026-12-09
importancia  alta                   I6       2026-12-09
cuenta       tomas-luna: préstamos  K2       2026-03-02
cambio       ninguno anotado        cambios  2026-12-11
direccion    no trae dirección      alerta   2026-12-08
```

The only clues are the source and the date: it’s another row, and it was written on the 9th, after the alert.

**Without the expiry** two alerts change. AL-01 becomes `señalada` (flagged), because of S1. AL-10 comes out twice, because of S3 and S4:

```text
(13 filas, 12 alertas distintas)
```

**The four traps:**

| Trap | Alert | With the mistake it says | Correctly, it says | What would have been decided wrongly |
| --- | --- | --- | --- | --- |
| A machine that changed owner | AL-06 | Tomás’s account signed in to Tomás’s machine | Tomás’s account signed in to Rocío’s machine, a day before the handover | Closing it as normal |
| An expired indicator | AL-01 | Flagged | Nothing in force | Handling it first for a reason that no longer holds |
| An address shared by many sites | AL-05 | Flagged | Flagged, but shared | Treating as an attack what may have been a visit to another site |
| A change planned for another machine | AL-07 | Update the database (irene) | None written down | Closing a deletion nobody explained |

**The three that stay open:**

- **AL-02 and AL-03.** C1 is the weekly backup, assigned to `copias`. In AL-02 the machine, the time, the account and what is expected of a backup, which reads many files, all match. In AL-03 the account is `irene`: there was a backup planned at that time, and it doesn’t explain her reading. You still have to ask her, or see which files they were.
- **AL-04.**

  ```text
  AL-04
  dato         valor            fuente   fecha
  dueno        Tomás Luna       I3       2026-10-01
  importancia  media            I3       2026-10-01
  cuenta       no trae cuenta   alerta   2026-12-08
  cambio       ninguno anotado  cambios  2026-12-11
  direccion    señalada         S5       2026-12-10
  ```

  The address was being used for something harmful from the 7th, and the alert is from the 8th: it counts. The date, 10 December, says that on that day nobody knew yet. You still have to see what `agentes` did with that connection.
- **AL-10.**

  ```text
  AL-10
  dato         valor            fuente      fecha
  dueno        sin dato         inventario  2026-12-11
  importancia  sin dato         inventario  2026-12-11
  cuenta       no trae cuenta   alerta      2026-12-09
  cambio       ninguno anotado  cambios     2026-12-11
  direccion    señalada         S4          2026-12-06
  ```

  It’s known that a machine with that name connected to an address in force on the list, which isn’t shared. It isn’t known whose it is, what it keeps or whether it belongs to the library. It doesn’t go last: what is missing is one reason to find out, and the address is another.

## 5. What you don’t ask outside

| Request | Can it be done? | Why | What to do instead |
| --- | --- | --- | --- |
| Q1 | No | The file has members’ data, and the site may share what it receives | Check it inside, with your own antivirus, and see who modified it |
| Q2 | No | It reaches whoever runs the address, with Amancay’s own | Look in your own logs for what was sent and received |
| Q3 | Yes | Nothing leaves | |
| Q4 | No | It puts together a person’s name, the library’s and the problem | Ask Irene |
| Q5 | Yes | It’s downloaded the same as always: it doesn’t show which one is of interest | |
| Q6 | No | Together, the alerts show machines, accounts, hours and what is being watched | Summarize them with a query of your own |
| Q7 | Yes | It’s a public text, and the request says nothing about Amancay | |
| Q8 | No | The link names the library and a person, and gets published | Look in the logs for who else received it |

Q8 is the one that invites most doubt: someone else made up the link, so it seems not to be yours. But it has written on it who it was addressed to.

The rule sorts the clear cases. If one of the `no` requests is ever needed, it isn’t decided alone or in a hurry: whoever answers for that data decides it, and it’s put in writing.

## 6. The botanical garden

1. **The rows:**

   | Alert | Inventory | Accounts | Changes | Addresses |
   | --- | --- | --- | --- | --- |
   | 1 | I1 | K1 | C1 | none |
   | 2 | I2 | K2 | C1 | none |
   | 3 | I3 | none | none | none: S1 expired in that very second |
   | 4 | I3 | none: `celia` isn’t on the list | C2 | none |
   | 5 | none | none | none | S2 |

2. **The importance.** In 3, “no data”, according to I3, written on 1 May: the machine is there and the cell was left blank. In 5, “no data”, according to the inventory, current up to 19 October: the machine isn’t there.
3. **C1 and alert 1.** There was a change planned on `riego-1`, at that time and with that same action, assigned to `celia`. The account `abel` did it. They may have shared out the work, because Abel was the owner until 10:00. It isn’t enough to close it: you ask both of them.
4. **C2 and alert 4.** You can write that someone wrote down, the next day, a job that matches on machine, time, account and action. You can’t write that it was planned. It still has to be checked some other way that the deletion had been requested, and that the 900 photos were the old ones.
5. **The comment about alert 5.** The list wrote it down on the 18th, and says the address was being used for something harmful from the 13th: the 17th falls inside. The drone not being in the inventory means it isn’t known how important it is. Both things move it up, not down.
6. **The requests.** (a) No: they are the garden’s files, they may show people or places, and the site may share them. (b) Yes: it’s inside, and it’s the first thing worth doing. (c) No: it tells whoever runs it.

**See whether this happened to you:** putting I1 and K1 in alert 2, because ten o’clock sharp “is still” the previous period; or putting S1 in 3 for the same reason. Neither the end nor the expiry is included.

## To compare your message to Irene

Look at this part after writing the one in the submission. One possible version:

> Irene, I wouldn’t close any of the three yet. In AL-06, on Tuesday `puesto-2` was Rocío’s: it went to Tomás on Wednesday. We have to ask him why he signed in, or whether it was him. In AL-07, your planned job was on `catalogo` and the deletion was on `archivos`: see whether you got the wrong machine or it wasn’t you, and what is missing there. In AL-10 we don’t know whose `tablet-1` is, and it connected to an address the list has flagged: that’s the first thing to find out.

Your order may be different if it has a reason. What shouldn’t be missing is which piece of data changed each close. Nor should it accuse Tomás or Irene: the papers say which account it was, not who was at the keyboard.
