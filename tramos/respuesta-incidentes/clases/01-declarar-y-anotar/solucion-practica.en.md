---
original: 97df83eac39e
---
# Solution: four cases and thirty messages

Your table, your sentences and the number of entries can be different. The outputs on this page are real: they came from this lab on 26 December 2026, on Linux with Python 3.14.4, with the files in its `solucion/` folder.

## 1. Three readings

- **RS.MA-02:** first you verify that there was an incident; then you estimate severity and urgency.
- **NCSC:** *High* says “risk of breach” of personal or sensitive data. *Critical* says “high risk to / definite breach”. What separates them is how much is known and how likely it is, and not only which data is involved.
- **If the person isn't there:** you need to plan deputies and a way for others to be able to decide.
- **PagerDuty:** others do the repairs, and whoever leads hands them out. The *Scribe* notes important data, events and actions as they happen.
- **RS.AN-06:** it can hold sensitive information, such as weaknesses someone could exploit or people who may have done something improper.

## 2. Your table

The radio's appears with `python3 radio.py tabla`. Yours works if it passes these tests:

- each row says something you can go and look at;
- at least one is about data or accounts, and at least one, about what the radio can't stop doing;
- the cut has a second person, for when the first one doesn't answer or the case involves them;
- the higher the level, the more often it is checked.

## 3. Four cases at three moments

With the radio's table. The full declarations are in `solucion/declaraciones.en.txt`.

| Case and moment | Row | Leads | Next check |
| --- | --- | --- | --- |
| 1-1, 12:10 | bajo-1 | Iván | 13:10 |
| 1-2, 12:50 | medio-2 | Iván | 13:30 |
| 1-3, 13:30 | alto-2 | Marta | 14:00 |
| 2-1, 14:05 | alto-1 | Marta | 14:30 |
| 2-2, 14:35 | medio-1 | Marta | 15:35 |
| 2-3, 16:00 | bajo-1 | Marta | 20:00 |
| 3-1, 3-2 and 3-3 | Not an incident | | |
| 4-1, 17:10 | medio-2 | Iván | 17:40 |
| 4-2, 17:45 | medio-2 | Marta | 18:15 |
| 4-3, 18:40 | medio-2 | Marta | 19:40 |

- **Case 1 goes up** because the facts change: a wrong time, an account used by someone who isn't Lucía, according to her, and a downloaded list. At moment 1, “no es incidente” also works, if you noted when you would look at it again. From moment 2 Lucía can't lead, by the same rule as in case 4.
- **Case 2 goes down and doesn't close.** The radio is on the air and it isn't known why the agent changed the names. If you closed it at moment 3, your closing criterion didn't ask for the cause: that works if it is written that way, and it should stay as a task.
- **Case 3 never becomes an incident.** The line in the notebook is from the day before and says who, when and what. The listener's message reports the same cut, at a time that falls inside what was written down. What they assume adds no fact.
- **Case 4 doesn't change level: the person leading changes.** At moment 1 Iván could lead, because it wasn't yet known which account it had come from. From moment 2, he can't. Nobody is saying it was him.
- **The check can come before the table asks for it.** In 4-1 and 4-2 it was brought forward to half an hour. What it can't do is come later.

A full declaration, the one for case 4 at moment 2:

```text
[caso 4, momento 2]
se sabe: soporte2 was created with the account ivan from an unknown address; Iván says it was not him
desde: 07:12
estado: abierto
nivel: medio
fila: medio-2
dirige: marta
proximo control: 18:15
para cerrar: nobody else able to use ivan or soporte2 and knowing what was done with both
```

**With another table** the levels can change. For example, if yours puts any administrator account nobody recognises at high, case 4 is high from moment 1. That is fine if in the other cases you use the same row every time it is met.

## 4. From the chat to the log

**Where to keep it.** The notebook or Iván's computer with a copy to Marta both work. The front desk computer and an email to `oyentes` don't: they are what is being investigated.

One possible log:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-06-10T11:52:00Z,2027-06-10T11:52:00Z,lucia,hecho,Three listeners got an email from the radio asking for money for a raffle that does not exist,,m01,
2,2027-06-10T11:55:00Z,2027-06-10T11:55:00Z,ivan,hecho,The emails went out from the account oyentes. Iván says he did not send them,,m03,
3,2027-06-10T11:58:00Z,2027-06-10T11:58:00Z,marta,decision,"Incident declared. Nivel medio, por medio-2. Dirige marta. Next check at 12:30",Someone used the account and it is not known how far they got,m04,
4,2027-06-10T12:00:00Z,2027-06-10T12:00:00Z,ivan,decision,Iván announces he is going to copy the email login log,So that it does not get lost,m05,
5,2027-06-10T12:03:00Z,2027-06-10T12:03:00Z,marta,decision,Lucía answers the three listeners telling them not to pay,So that nobody else loses money,m06 m07,
6,2027-06-10T12:06:00Z,2027-06-10T12:06:00Z,lucia,accion,Answered the three listeners,,m08,
7,2027-06-10T12:08:00Z,2027-06-10T12:08:00Z,ivan,accion,"Closed the sessions of the account oyentes and changed its password, from his computer",,m09,
8,2027-06-10T12:12:00Z,2027-06-10T12:12:00Z,marta,decision,Take the contact form off the website,no consta,m11,
9,2027-06-10T12:14:00Z,2027-06-10T12:15:00Z,ivan,accion,Took down the contact form,,m12,
10,2027-06-10T11:20:00Z,2027-06-10T12:18:00Z,ivan,hecho,"The first fake email went out at 11:20, according to Iván",,m14,
11,2027-06-10T11:35:00Z,2027-06-10T12:21:00Z,lucia,hecho,"The first fake email went out at 11:35, according to Lucía",,m15,
12,2027-06-10T12:24:00Z,2027-06-10T12:24:00Z,marta,pregunta,Did the first one go out at 11:20 or at 11:35?,Needed to know how many people got it,m16,
13,2027-06-10T12:30:00Z,2027-06-10T12:30:00Z,marta,decision,"Check: still nivel medio, por medio-2. Next check at 13:30",It is not known whether they saw the listener list,m17,
14,2027-06-10T12:03:00Z,2027-06-10T12:33:00Z,lucia,hecho,A listener called and said she had already paid,,m18,
15,2027-06-10T12:35:00Z,2027-06-10T12:35:00Z,marta,decision,Ask that listener to keep the receipt,She will need it to make a claim,m19,
16,2027-06-10T11:20:00Z,2027-06-10T12:41:00Z,ivan,hecho,The first fake email went out at 11:20. The 11:35 one is the second: Lucía's screen was not showing the oldest ones,,m20 m21,11
17,2027-06-10T12:44:00Z,2027-06-10T12:44:00Z,lucia,accion,"Spoke to the listener, who will keep the receipt",,m22,
18,2027-06-10T11:12:00Z,2027-06-10T12:50:00Z,ivan,hecho,"The whole listener list was downloaded, from the address that sent the emails. Nobody at the radio uses it",,m23,
19,2027-06-10T12:52:00Z,2027-06-10T12:52:00Z,marta,decision,"Goes up to nivel alto, por alto-2. Next check at 13:20",It is confirmed that listeners' data was copied,m24,
20,2027-06-10T12:58:00Z,2027-06-10T12:58:00Z,ivan,decision,"Dirige ivan, who said yes. Marta stops leading",Marta goes on the air at 13:00,m25 m26,
21,2027-06-10T13:06:00Z,2027-06-10T13:06:00Z,lucia,hecho,"Nobody copied the login log: not Iván, not Lucía, not Marta",,m27 m28 m29,
22,2027-06-10T13:09:00Z,2027-06-10T13:09:00Z,ivan,decision,"Iván copies the login log after the 13:20 check. Until then, pending",The email service keeps it for seven days,m30,
```

**The four traps:**

- **The action nobody did:** m05. Entry 4 logs it as a decision, and entry 21, as a fact: nobody copied the log. m30 announces it again, so entry 22 is a decision too.
- **The fact reported late:** m18. The call was at 12:03 and became known at 12:33: entry 14.
- **The decision without a reason:** m11. In entry 8 the reason is `no consta`. You may suspect the form had something to do with it, but nobody said so.
- **The two that contradict each other:** m14 and m15. Both go in, and so does the question in m16. Entry 16 corrects entry 11, which is the one that was wrong. That same entry answers the question in 12. As “corrige” takes a single number, closing it takes another entry with a 12.

The download of the list, entry 18, also became known late: it was at 11:12, before the first email.

m02, m10 and m13 were left out, because they have nothing to do with the case. If you logged them, that isn't wrong.

```text
$ python3 revisar.py bitacora
Leading:
  11:58 → 12:58  marta (entry 3)
  12:58 → the end  ivan (entry 20)
ok   bitacora
```

## 5. With the chat closed

1. At 11:20.
2. Marta at 12:40 and Iván at 13:05. Marta asked for the change at 12:55 and it took effect at 12:58.
3. Alto, by alto-2.
4. No. It is still pending.
5. Not stated. The log says so, so the question is answered. Not being able to answer it would be something else: a missing entry.
6. At 12:03.
7. The sessions were closed and the password was changed, at 12:08.
8. At 13:20.

The ones that are usually missing are those that seemed obvious while reading: who was leading at each moment and that something was **not** done.

## 6. The trips to the hospital

**A.** One possible declaration:

> **Known:** trips to the hospital are going out at half price, and the change was made with the account `olga`; she says it wasn't her. **Since:** 13:40, when Nina saw it; it isn't known whether it is older. **Level:** medium, by medium-1. **Leads:** Nina. **Next check:** 15:00 at the latest. **To close:** the usual price, the wrongly charged trips counted, the account `olga` used only by her and how the price was changed written down, or that it couldn't be known.

Raúl can also lead by phone. **Olga can't**, even though she chairs the cooperative and is the one who authorises cuts: the account is hers. So a cut is authorised by whoever leads. That these are trips to the hospital is worrying, but they are dispatched without problems: no row puts them at high.

**B.** The two times are the same in all of them, except in 5:

| No. | Fact | Noted | Who | Type | What | Evidence | Corrects |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 14:02 | 14:02 | nina | accion | Closed the session of `olga` | r1 | |
| 4 | 14:04 | 14:04 | raul | decision | Raúl announces he is putting the usual price back. Reason: `no consta` | r2 | |
| 5 | 13:30 | 14:20 | nina | hecho | At 13:30 half was already being charged, according to a receipt | r3 | 1 |
| 6 | 14:25 | 14:25 | nina | hecho | The price is still wrong | r4 | |
| 7 | 14:31 | 14:31 | raul | accion | Changed the price. The earlier attempt was never completed | r5 | |
| 8 | 14:33 | 14:33 | nina | hecho | The price looks right on the screen | r6 | |

Entry 5 corrects entry 1: the price hasn't been wrong “since 13:40”, but since 13:30 at least. In entry 4 you can also give as the reason that the price is wrong, if you cite entry 1 or the case it comes from. r5 can also go in two entries: a fact, that the first attempt wasn't made, and an action, the change.

**C.** For example: who used the account `olga`; how many trips were charged wrongly; the exact time it started; whether anything else was changed with that account.

## The row that was missing in the second reading

The list downloaded with Bruno's account: **high, by high-2**, just like the row above. **Elsa leads**, because the suspicious account belongs to the person who was leading. Bruno goes on telling what he knows through a channel that doesn't use that account.
