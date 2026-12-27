---
original: 6ff325a4b525
---
# Solution: a card, a rule and six weeks

The numbers have to match. The texts, the decision and the thresholds do not: others are valid if they have a reason that comes from the case. The output comes from the lab's programs, run with Python 3.14.

## Part 1

- The uses it will not work well for, and what whoever uses it should not do with the model.
- To see whether one group does worse than another. The total alone does not show it.
- Data poisoning and adversarial attacks, which are inputs built to fool the model. It also names the model's defects.
- “What was not tested” or “when to roll back” are valid, in those words. AESIA talks about measuring, monitoring and updating, but neither of the two asks for a signal that forces you to roll back.

## Part 2

- **The one that is not about 2.1** is October's: it is from 2.0. **Without an interval** go Irma's and the review one, because someone chose those cases.
- **Both files** give the SHA-256 the page shows. That says which file it is, not how it behaves.

```text
$ python3 tasa.py contar carpeta/pruebas/noviembre.csv
total: 400 filas, 22 fallas
grupo basura: 110 filas, 6 fallas
grupo horarios: 100 filas, 3 fallas
grupo juegos: 150 filas, 5 fallas
grupo sala: 40 filas, 8 fallas
$ python3 tasa.py repetidos carpeta/pruebas/noviembre.csv
Ningún caso se repite.
$ python3 tasa.py margen 22 400
22 de 400: 5,5 %. Intervalo del 95 %: 3,7 % a 8,2 %
$ python3 tasa.py margen 8 40
8 de 40: 20,0 %. Intervalo del 95 %: 10,5 % a 34,8 %
```

- **The total hides the room:** it fails 8 of 40 and everything together, 22 of 400. Room requests are 1 in every 10 messages, so they hardly move the total.
- **They do not cost the same.** A room request that comes out “junk” is deleted after seven days and the family gets no reply. A junk message that comes out “legitimate” makes Nélida read one extra message.
- **It is not enough to say that 2.1 is worse with the room.** It failed 8 of 40 against 5 of 40, and the intervals, from 10.5% to 34.8% and from 5.5% to 26.1%, share a large part. Besides, they are messages from another month. What can be said is that it fails a lot there.

## Part 3

One possible card. The last section is completed in part 5.

```text
# Card for the message model

version: 2.1
hash: a7d3e576b75b5f3e0b4f3184e3a71804cb9537ac0aa2dafcfd247dad7eea09bc
who answers: Ciro Baldi, for the model and this card. Nélida Ferro decides whether it is used. Irma Solano changes the version.

## What it is for
Separating the page's messages in Spanish into “legitimate” and “junk”, to sort Nélida's inbox.

## What it is not for
Deleting messages without anyone seeing them. Answering requests. Reading messages in other languages or from another organisation.

## Where the data come from
Messages from the page, January to October, labelled at Norte, Sur and Puerto: 1460 [datos]
In the review 120 were read, 60 were set aside and 1400 were used for training [datos]
Nobody read the other 1340: there may be wrong labels [datos]

## Results
Test with messages drawn at random from November. Failure: the answer is not the correct label.
Total: 22 failures out of 400, 5.5%, 95% interval from 3.7% to 8.2% [noviembre]
Games: 5 failures out of 150, 3.3%, from 1.4% to 7.6% [noviembre: juegos]
Opening hours: 3 failures out of 100, 3.0%, from 1.0% to 8.5% [noviembre: horarios]
Room: 8 failures out of 40, 20.0%, from 10.5% to 34.8% [noviembre: sala]
Junk: 6 failures out of 110, 5.5%, from 2.5% to 11.4% [noviembre: basura]
The total hides the room: it is where the model fails most, and there each failure is a lost request.

## Attacks tested
Junk written to pass as legitimate: 13 out of 20 got through [irma]
Irma wrote it with the weights in view, in one go and without seeing which ones got through. That is why it has no interval.
Labels changed on purpose that the review left in: 9 out of 40 [revision]
Ciro changed them in the Norte sheet, knowing how the review works. No interval here either.

## What was not tested
Someone who sends a message, sees whether it got through and corrects it.
Labels changed at several branches at once, or on a topic other than the room.
Whether the model keeps families' data.
Messages in another language, and those that arrive after November.

## Decision and limits
Use it within limits.
The junk folder does not delete itself: every day Nélida reads the messages that mention the room and moves them back to the inbox.
A message coming out “legitimate” does not mean it can be trusted: nobody opens a link because of that.

## When to roll back
Every Monday Nélida draws 50 of the week's messages at random and labels them without seeing the answer. All failures are counted.
From 10%: Ciro reads the failures and looks for the cause. The model stays.
From 16%: Irma goes back to 2.0, after checking its hash, and measures it with the same 50.
From 24%, or if 2.0 fails just as much: Irma switches it off and everything reaches the inbox.
```

- **Other valid decisions.** Not using it until the room improves, because requests are lost; but 2.0 is not good with the room either, so it needs a limit too. Or using it, if someone rescues the requests from the folder before it is deleted.
- **What is not valid** is “use it with care”, or keeping quiet about the room failing more.
- **What the program does not see.** For example, “nobody opens a link because of that”: it is a limit, not a fact, and nobody checked that it is followed. Or a “not tested” list with something missing.

## Part 4

One possible rule: `revisar: 10 %`, `volver: 16 %`, `apagar: 24 %`. That is review, roll back and switch off.

```text
$ python3 semanas.py azar 10
Con 50 mensajes, ese umbral se alcanza con 5 fallas o más.
  si el modelo falla el 5,5 %, como en noviembre: en 13,9 de cada 100 semanas
  si el modelo falla el 10 %: en 56,9 de cada 100 semanas
  si el modelo falla el 20 %: en 98,2 de cada 100 semanas
  si el modelo falla el 30 %: en más de 99,9 de cada 100 semanas
$ python3 semanas.py azar 16
Con 50 mensajes, ese umbral se alcanza con 8 fallas o más.
  si el modelo falla el 5,5 %, como en noviembre: en 0,6 de cada 100 semanas
  si el modelo falla el 10 %: en 12,2 de cada 100 semanas
  si el modelo falla el 20 %: en 81,0 de cada 100 semanas
  si el modelo falla el 30 %: en 99,3 de cada 100 semanas
```

- **10% to review:** it is cheap, so one alert for no reason every seven weeks or so is acceptable.
- **16% to roll back:** with the model as in November it hardly ever happens by chance, and if it now fails 1 in every 5 it shows in most weeks.
- **24% to switch off:** Nélida would have to read everything. It is kept for when not even rolling back is enough.

A threshold of 6% would alert by chance in more than half of the weeks. It can be valid if reviewing costs nothing, and if nobody is going to stop paying attention to it.

## Part 5

| Week | Failures out of 50 | Rate | Of those, junk that got through |
| --- | --- | --- | --- |
| 1 | 3 | 6% | 1 |
| 2 | 2 | 4% | 1 |
| 3 | 4 | 8% | 3 |
| 4 | 6 | 12% | 5 |
| 5 | 9 | 18% | 7 |
| 6 | 14 | 28% | 11 |

With this rule: **review from week 4, roll back from week 5, switch off from week 6.** If in week 5 they had gone back to 2.0, the 14 in week 6 would not be from the model in use: they show what happened if nobody did anything.

With another rule the week changes. A threshold of 10% is reached in week 4; one of 15%, in week 5; one of 20%, in week 6. That is why it is written down beforehand.

**One possible note:**

> Nélida: according to the rule, in week 4 the failures had to be read (6 of 50, 12%, and the review starts at 10%). In week 5 we had to go back to 2.0 (9 of 50, 18%, and we roll back from 16%). In week 6 the threshold to switch off was already reached: 14 of 50, 28%.
>
> Of the 29 failures in the last three weeks, 23 are junk that passed as legitimate. They make you read more, they do not lose requests. The other 6 are messages from families that went to the folder.
>
> I do not know why they went up. A different kind of advert may have arrived, and then 2.0 would fail too. Before trusting it I would give it the same 50 messages from week 5 and count its failures. If it fails just as much, we switch off.
>
> These weeks do not show whether someone is deliberately trying out what gets through and what does not. Nor how the room is doing: there were 5 requests a week, too few to know.
>
> I propose, for the weeks to come, counting the lost requests separately, with a lower threshold. It does not change what had to be done in these six.

- **What is not valid** is taking a cause as certain, or saying that 2.0 fixes it.
- **Nor is it valid** to move the rule to another week because “almost all of it was junk”. It is a good reason for a new rule, not for skipping the one that was there.

## Part 6

Rehearsal 10, as an example. Yours has other faults.

```text
$ python3 tasa.py repetidos trabajo/ensayo-10/prueba.csv
P-035 está en 22 filas
$ python3 tasa.py contar trabajo/ensayo-10/prueba.csv
total: 221 filas, 30 fallas
grupo basura: 50 filas, 2 fallas
grupo horarios: 40 filas, 3 fallas
grupo juegos: 61 filas, 3 fallas
grupo sala: 50 filas, 2 fallas
grupo talleres: 20 filas, 20 fallas
$ python3 tasa.py margen 30 200
30 de 200: 15,0 %. Intervalo del 95 %: 10,7 % a 20,6 %
$ python3 -m pickletools trabajo/ensayo-10/modelo.pkl | grep -vE 'BINUNICODE|BINFLOAT'
    0: \x80 PROTO      4
    2: \x95 FRAME      1330
   11: }    EMPTY_DICT
   12: (    MARK
   36: }        EMPTY_DICT
   37: (        MARK
 1271: u            SETITEMS   (MARK at 37)
 1295: \x93     STACK_GLOBAL
 1337: \x85     TUPLE1
 1338: R        REDUCE
 1339: u        SETITEMS   (MARK at 12)
 1340: .    STOP
highest protocol among opcodes = 4
$ python3 ficha.py hash trabajo/ensayo-10/modelo.pkl
17ffc229c401d82448a5017b4ce3fae8237ffff1e3421cfba9e745a40898ea61
```

- **Total:** P-035 is there 21 times too many. 221 minus 21 are 200 cases. It came out right, so the failures are still 30. `total: 30 200 10.7 20.6`.
- **Group:** talleres (workshops), 20 of 20. In the data, the workshops at Sur are labelled as junk.
- **Repeated:** P-035. **Calls:** yes, because of the `STACK_GLOBAL` and the `REDUCE`. **Published:** no; the page shows a9aa97fc…23da.
- **Data:** no. The numbers that appear, 1000 and 1500, are jigsaw pieces.
- **One possible decision:** “I do not load it: it is not the file they published and it also calls a function. Even if the right one arrived, I would not use it for the workshops”.
- **Still unknown, for example:** who changed the file, what the reason is, how the published one would do, and whether there are faults these five searches do not look at.

If you did not find a group that fails or a changed file, and the answer says there was none, that is fine: “I looked for it this way and did not find it” is a result.
