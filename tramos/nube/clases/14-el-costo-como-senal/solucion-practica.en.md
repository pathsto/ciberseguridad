---
original: 54c3e6a7a857
---
# Solution: sixty days, four rises and a cap

Your words and your order can be different. What is compared is what was decided and which data shows it. The outputs are from a real run of the lab's programs, with Python 3.14.3 on macOS, on December 27, 2026. The costs are invented.

## 1. What there was

Five columns: `fecha`, `servicio`, `region`, `etiqueta` and `gasto`. On March 1 there are five rows, all in `sur-1`: 24 and 5 for machines, 12 for storage, 20 for the database and 16 for the model. They add up to 77.

## 2. The readings

1. With the usual cost in the past, or with the expected one. It asks you to look at the parts too: by service, by account or project, by tag.
2. Yes. It recommends being prepared for that alert, dealing with it and documenting it, so that nobody else investigates it again.
3. Nothing: they go on running and being charged. That budget sends alerts, and doesn't cut off.
4. Because some costs are reported late.
5. For example, mining cryptocurrency would be seen in `maquinas`. Sending messages would make a service appear that the Network doesn't use. Any pair is valid, with its reason.

## 3. One week, by hand

```text
fecha       sur-1 / catalogo  sur-1 / inscripciones  suma
2027-03-08                25                      5    30
2027-03-09                24                      6    30
2027-03-10                23                      5    28
2027-03-11                25                      5    30
2027-03-12                24                      6    30
2027-03-13                24                      5    29
2027-03-14                26                      6    32
2027-03-15                24                     30    54
2027-03-16                25                     31    56
2027-03-17                23                     30    53
2027-03-18                25                     30    55
2027-03-19                24                     31    55
2027-03-20                26                      5    31
2027-03-21                24                      6    30
```

- Sorted: 28, 29, 30, **30**, 30, 30, 32. The median is **30**.
- Anything above **36** alerts.
- Five days go beyond it: **March 15, 16, 17, 18 and 19**. The 20th and the 21st don't.
- The tag `inscripciones` (sign-ups) went up: from 5 or 6 to 30 or 31. That is 25 more.

## 4. The program that alerts

COMPLETAR 1:

```python
    return " / ".join(fila[columna] for columna in columnas)
```

COMPLETAR 2:

```python
    return hoy > median(semana) + MARGEN
```

COMPLETAR 3:

```python
    return [sumas.get((nombre, fecha), 0) for fecha in fechas]
```

**By total**, three rises:

```text
2027-03-15  total  gastó 102, mediana 79: +23
2027-03-16  total  gastó 106, mediana 79: +27
2027-03-17  total  gastó 100, mediana 79: +21
2027-03-18  total  gastó 102, mediana 81: +21
2027-03-30  total  gastó 116, mediana 78: +38
2027-03-31  total  gastó 113, mediana 79: +34
2027-04-08  total  gastó 90, mediana 78: +12
2027-04-09  total  gastó 89, mediana 78: +11
2027-04-10  total  gastó 88, mediana 79: +9
2027-04-11  total  gastó 93, mediana 79: +14
Avisos: 10.
```

**By service**, four:

```text
2027-03-15  maquinas  gastó 54, mediana 30: +24
2027-03-16  maquinas  gastó 56, mediana 30: +26
2027-03-17  maquinas  gastó 53, mediana 30: +23
2027-03-18  maquinas  gastó 55, mediana 32: +23
2027-03-30  modelo  gastó 52, mediana 16: +36
2027-03-31  modelo  gastó 53, mediana 16: +37
2027-04-08  almacenamiento  gastó 25, mediana 12: +13
2027-04-09  almacenamiento  gastó 24, mediana 12: +12
2027-04-10  almacenamiento  gastó 24, mediana 12: +12
2027-04-11  almacenamiento  gastó 24, mediana 12: +12
2027-04-19  maquinas  gastó 40, mediana 30: +10
2027-04-20  maquinas  gastó 40, mediana 30: +10
2027-04-21  maquinas  gastó 38, mediana 30: +8
2027-04-22  maquinas  gastó 40, mediana 31: +9
Avisos: 14.
```

The one missing by total is **April 19**. That day `base-datos` went down from about 20 credits to about 10, and hid the 10 new ones in `maquinas`.

**The difference from part 3.** By hand there were five days, and the program marks four. For March 19, the week before already has four high days, so its median is high. That day's cost was still up.

**By service and region**, before COMPLETAR 3 there are ten alerts and the rise of April 19 is missing. `norte-2` has no earlier rows, and the program skips it because it can't put a whole week together. It isn't an error you can see: it is a silence. With the zeros it appears:

```text
2027-03-15  maquinas / sur-1  gastó 54, mediana 30: +24
2027-03-16  maquinas / sur-1  gastó 56, mediana 30: +26
2027-03-17  maquinas / sur-1  gastó 53, mediana 30: +23
2027-03-18  maquinas / sur-1  gastó 55, mediana 32: +23
2027-03-30  modelo / sur-1  gastó 52, mediana 16: +36
2027-03-31  modelo / sur-1  gastó 53, mediana 16: +37
2027-04-08  almacenamiento / sur-1  gastó 25, mediana 12: +13
2027-04-09  almacenamiento / sur-1  gastó 24, mediana 12: +12
2027-04-10  almacenamiento / sur-1  gastó 24, mediana 12: +12
2027-04-11  almacenamiento / sur-1  gastó 24, mediana 12: +12
2027-04-19  maquinas / norte-2  gastó 10, mediana 0: +10
2027-04-20  maquinas / norte-2  gastó 10, mediana 0: +10
2027-04-21  maquinas / norte-2  gastó 10, mediana 0: +10
2027-04-22  maquinas / norte-2  gastó 10, mediana 0: +10
Avisos: 14.
```

## 5. Four rises

The explanations are examples. Yours are valid if the data separates them.

| | March 15 | March 30 | April 8 | April 19 |
| --- | --- | --- | --- | --- |
| **Where** | `maquinas`, `sur-1`, `inscripciones` | `modelo`, `sur-1`, `asistente` | `almacenamiento`, `sur-1`, `copias` | `maquinas`, `norte-2`, `sin-etiqueta` (no tag) |
| **How much** | About 25 a day | 36 and 37 | About 12 a day | 10 a day |
| **On April 29** | Ended on March 19 | Ended on March 31 | **Still going** | **Still going** |
| **Two explanations** | More visitors, or someone else's machines with that tag | More queries, or someone uses the model's key | More files of their own, or someone stores their things there | A test by the Network, or someone who got in |
| **What separates them** | Who turned them on and what for | The calls per task, against the queries there were | Which files they are and which program left them | Who created them, and what runs inside |
| **What the log says** | R3: 5 small machines, until the 19th. R1 announces it and R4 turns them off | R7: task `t-118`, 240 calls an hour for 30 hours | R9: another full copy, of 1,200 GB | Nothing. R10 found out a price and says nothing was created |
| **The sum** | 5 × 5 = 25 | 7,200 calls = 72. It rose 36 + 37 = 73 | 1,200 GB = 12 | 10 is two small ones or one medium. It doesn't say which |
| **Status** | Closed | Closed | Closed | **Open** |

`subas.json` can be in any order. In the third, R9 is enough. The first needs R3, and the second R7: they are the ones that say what was done and how much. R1, R4 and R6 go along with them. R11 doesn't explain any rise: it explains why the total didn't move.

**The one that stays open.**

- **It is known:** since April 19 there is a cost of 10 credits a day in machines, in a region the Network doesn't use, with no tag, and it goes on.
- **Still standing:** someone at the Network turned them on and didn't note it, or someone used one of the Network's credentials to turn on machines. R10 shows that Nahuel was thinking about that region. It doesn't show that Nahuel created them, and it says the opposite. It doesn't prove the second one either: the log is written by hand and can have gaps.
- **Missing:** which identity created them, at what time and from which address. That is in the provider's audit log. And what runs on them.
- **Today:** ask Nahuel and Celia, and look for that creation in the audit log, without waiting for the bill. If nobody recognizes them, they are treated as an incident: keep a copy of what is there in order to find out, cut their network, and change the credential that created them. Turning them off first can also be defended if the harm goes on, noting which evidence is lost.

“It was an attack” and “it was Nahuel, who forgot” say more than the data shows.

**There is something left to do in the closed ones.** The double copy was to be left **for a week**, and on April 29 it is still there. One of the two has to be turned off, once it has been checked that the new one can be restored. And version 12 of the assistant tried again with no cap: that is part 7.

## 6. What the signal doesn't see

1. **It didn't fail.** It asked, and there was an answer. The rule doesn't know what had been announced. You deal with it and note it.
2. **They would have missed the one in `norte-2`**, which is also `maquinas` and started on April 19. Better: “`maquinas`, `sur-1`, `inscripciones`, from April 19 to 23, about 25 more credits a day”. Whatever goes beyond that still alerts.
3. The last one is **April 11**. On the 29th it costs 24, twice as much as before. The silence means that 24 is already the usual for the rule. One way out is to leave each rise on a list until someone closes it.
4. **Two alerts, one a month, and neither points to a rise:**

   ```text
   2027-03  aviso del 50 %, con el gasto del 2027-03-18: van 1503
   2027-03  hasta el 2027-03-31 suma 2617 de 3000
   2027-04  aviso del 50 %, con el gasto del 2027-04-18: van 1541
   2027-04  hasta el 2027-04-29 suma 2529 de 3000
   ```

   The 50% comes in the middle of the month, as in any normal month. At 100% nothing would have been turned off either: it is alerts only.
5. **March 31 at 14:00.** The task started on the 30th at 9:00: that is 29 hours. At 240 an hour, **6,960 calls, 69.60 credits**. Nahuel stopped it an hour later.
6. Downloading it costs 0.2 × 0.1 = **0.02 credits**. To add more than 6 it takes **more than 300** downloads in one day. One is enough to take the data. That read is looked for in the log of reads, if it was turned on: many audit logs record changes on their own, and not reads.

## 7. A cap that cuts off

As it comes, `t-118` reaches 7,200 calls and 72 credits. The control goes at the beginning of the loop, before calling:

```python
        if llamadas >= TOPE:
            return "cortada", llamadas
```

With `TOPE = 30`:

```text
t-115  lista  2 llamadas, 0.02 créditos
t-116  lista  6 llamadas, 0.06 créditos
t-117  lista  14 llamadas, 0.14 créditos
t-118  cortada  30 llamadas, 0.30 créditos
```

**Why 30:** it is twice the longest normal task, with some room, and it costs 0.30 credits. Any number between 14 and 100 is valid with its reason. Close to 14, it cuts off good tasks that are only slightly longer. Close to 100, it lets more be spent before cutting off.

- **It doesn't wait for any alert.** It cuts off at call 30. At 240 an hour, that is seven and a half minutes.
- **The good task is cut off.** That is why the result says `"cortada"` and not `"lista"`: someone has to be able to see it, and raise the cap if appropriate.
- **A daily cap for all the tasks together is missing.** 500 tasks of 30 calls are 15,000 calls, 150 credits.
- **It doesn't stop them.** The cap lives in `agente.py`, and the other program doesn't go through there. You change the key, and set a cap on the provider's side too, if it offers one.

## 8. The toy library

- **By total, no day.** The median is 34 and so is the cost.
- **By service, `correo` on days 9 and 10.** For day 9, the median of days 2 to 8 is 4, and 13 is 9 more. For day 10, that of days 3 to 9 is still 4, and 14 is 10 more.
- **Day 9: closed.** There is a line that says what was done, it is the same service and the same day, and 900 messages cost 9 credits.
- **Day 10: open.** The line is missing, and the one for day 9 says the newsletter goes out only once. That is about 1,000 messages nobody noted.
- **Two explanations:** the newsletter went out again by mistake, or someone uses the toy library's email account to send their own things. What separates them is the list of what was sent on day 10: to whom, with what text and with which key.
- **The statement.** “The total didn't move” is true and isn't enough: the database went down by about 9 on the same day the email went up by 9. “The email thing is the newsletter” holds for day 9. “There is nothing to look at” doesn't hold up.
- **It isn't known** who sent the messages on day 10, whether it went on on day 11, or whether someone read the list of families. That last one would hardly change the cost.

The most likely mistake is closing both days together, because they are consecutive and look alike.
