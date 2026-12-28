---
original: 2fd0bd1b3819
---
# Solution: twelve weeks and two surprises

The distances and the failures are the same for everyone. The outputs come from the lab programs, run with Python 3.14. The example thresholds are 0.2, 0.14 and 6: with any that meet the rules, the alerts come out the same.

## Part 1

- Deviation thresholds: how far from the baseline you have to be to review or correct something.
- They arrive late, cost a lot or do not exist.
- That no program looking only at the photos can notice: the photos are the same.
- The old examples teach the old answer. Some new ones are needed, labelled with today's rule, and training again.

## Part 2

**By hand:** the differences are 10, 10, 5 and 15. They add up to 40; half is 20%, that is, **0.20**.

```text
$ python3 semanas.py base
mensajes en las semanas 1 a 3: 600
bandejas: juegos 34,0 %, horarios 24,8 %, arreglos 21,2 %, sala 20,0 %
palabras: puerto 4,9 %, norte 4,8 %, juego 4,5 %, quiero 4,2 %, esta 3,7 %, semana 3,7 %, gigante 3,7 %, reservar 3,7 %
```

One possible line:

```python
    return sum(diferencias) / 2
```

Adding up only what grew, or taking what both have in common away from 1, is also valid. It gives the same because the shares on each side add up to 1.

- **Why not all twelve:** the baseline has to be a period when the model was known to work well. If the odd weeks go in, the baseline looks like them and hides them.
- **The surname** goes to “otras” (others), unless it appears five times or more in the baseline. What is kept is that there was one more word, not which one.

## Part 3

```text
$ python3 semanas.py comparar
semana  palabras  bandejas
   4       0,139     0,090
   5       0,090     0,075
   6       0,082     0,040
   7       0,084     0,052
   8       0,312     0,292
   9       0,066     0,027
  10       0,067     0,033
  11       0,091     0,040
  12       0,083     0,062
```

The threshold for words goes from more than 0.139 to 0.278, and the one for trays, from more than 0.090 to 0.180. Both measures raise an alert only in week **8**.

```text
$ python3 semanas.py mirar 8
palabras que más cambiaron: otras de 1,1 % a 24,6 %, hora de 2,9 % a 6,7 %, juego de 4,5 % a 2,7 %, quiero de 4,2 % a 2,4 %, sala de 3,3 % a 1,8 %
bandejas que más cambiaron: horarios de 24,8 % a 54,0 %, juegos de 34,0 % a 21,5 %, sala de 20,0 % a 11,0 %, arreglos de 21,2 % a 13,5 %
palabras que no estaban en la base: taller (78), vacaciones (52), títeres (49), termina (29), tiene (26)
```

- **What happened in week 8:** many people asked about a puppet workshop (“taller de títeres”). This data does not say whether the model failed more: the right answer is missing.
- **What you would do:** review. Rolling back or switching off would be acting without knowing whether there are failures.

## Part 4

The failures of week 4 are short enquiries, such as “I wanted to ask something”, which do not say what they are about. There the model guesses.

The sample can raise an alert from **5, 6 or 7** failures. With 4 it does so for no reason in 13.8 of every 100 weeks. With 8, a model that fails on 25% slips through: the alert goes off in 81.8.

```text
$ python3 semanas.py muestra
fallas en 40 mensajes sorteados de cada semana
semana  1.4, en uso  1.3, la anterior
   1           2             1
   2           1             1
   3           2             3
   4           4             3
   5           1             3
   6           3             4
   7           1             4
   8           1             2
   9           2             2
  10           1             2
  11          13            13
  12          14            14
$ python3 semanas.py margen 1 40
1 de 40: 2,5 %. Intervalo del 95 %: 0,4 a 12,9
$ python3 semanas.py margen 13 40
13 de 40: 32,5 %. Intervalo del 95 %: 20,1 a 48,0
```

```text
avisos-palabras: 8
avisos-bandejas: 8
avisos-muestra: 11 12
falsos-avisos: 8
no-avisaron: 11 12
```

- **The cause.** Of the 13 failures in week 11, 10 are requests for giant games that went to `juegos`. The notebook explains it: from that Monday they go to `sala`. People ask for them with the same words as ever, so the distance does not move.
- **Rolling back to 1.3 does not help:** with the same 40 messages it also fails on 13, and among them are the same 10 requests. It learned the old rule, just like 1.4.
- **Week 8 does not prove that much.** 1 in 40 does not show it doing worse, and is compatible with a rate of up to 12.9%.

## Part 5

**One possible list of alerts:**

> | Week | What raised an alert | False alarm? | Most likely cause | What to do |
> | --- | --- | --- | --- | --- |
> | 8 | Words 0.312 and trays 0.292. The sample did not: 1 in 40 | Yes | Puppet workshop in the holidays | Review the messages and carry on |
> | 11 | The sample: 13 in 40. Words 0.091 and trays 0.040 did not | No | Giant games moved to the sala tray | Switch off a part: a person looks at those requests. Do not roll back to 1.3 |
> | 12 | The sample: 14 in 40. Words 0.083 and trays 0.062 did not | No | The same: 9 of the 14 | The same, until there is a version trained with the new rule |

`comparar resumen` gives the same numbers as `comparar`. And 64 of the 1200 messages carry a phone number in the text: deleting the column does not remove it.

**One possible data table:**

> | Data | Needed for monitoring? | In what form and until when |
> | --- | --- | --- |
> | `nombre` | No | It does not go into the monitoring files |
> | `telefono` | No | The same. The network uses it to answer: that is another use |
> | `texto` | A part | The counts per week, always. The whole text, only that of the 40 drawn, until they are labelled and the failures understood |
> | `salio` | Yes | The counts per week, and that of each message in the sample |
> | right tray | Yes | Next to the one it went to, without name or text |

**One possible note:**

> Nélida: in week 8 the alert went off, and the sample does not show the model getting worse. Many people asked about the puppet workshop, and that is why the words changed. It failed on 1 of 40. Switching it off would have been hasty.
>
> In week 11 the opposite happened. Neither the words nor the trays raised an alert, and it failed on 13 of 40; in week 12, on 14. Almost all of them in week 11, and most in week 12, are requests for giant games, which go to the sala tray since that Monday. People write the same as before. Our rule changed, and looking at the messages does not show it.
>
> I propose that from today someone reads every message that says “gigante” and moves it to sala, and that we go through the ones left in juegos since week 11. Version 1.3 does not save us: with those same messages it also fails on 13 and 14. Meanwhile we gather examples with the new rule to train another version.
>
> The next time we change which tray deals with something, Irma has to be told before the Monday.
>
> For monitoring we stop keeping names and phone numbers. Of the text we keep the counts per week and the 40 drawn, which are deleted once they have been reviewed.
>
> We do not know how many requests in weeks 11 and 12 got a late answer: we looked at 40 out of every 200. Nor can I promise that in week 8 it worked the same as ever: with 40 messages, it could have failed on up to 13%.

**What is not valid:** rolling back to 1.3 and nothing else, lowering the threshold for words so that “it sees it next time”, or leaving everything as it is because the words raised no alert.

The data was put together so that each case shows up cleanly. In real use both things can happen at once, and a single odd week is not enough to be sure of the cause.

## Part 6

Round 4, as an example:

```text
$ python3 ronda.py
semana  distancia  fallas en 40, en uso  fallas en 40, la anterior
   1         0,15               6                       1
   2         0,15               1                       1
   3         0,23               2                       6
   4         0,06              11                       0
   5         0,20               9                      14
```

The answer is `ronda: volver seguir revisar volver apagar`, that is, roll back, carry on, review, roll back, switch off.

- **1:** 6 failures reach the threshold, and the previous version fails on 1. Roll back.
- **2:** nothing raises an alert. Carry on.
- **3:** the inputs raise an alert, with 0.23, and the sample does not. Review. The previous version failing on 6 changes nothing: nobody is about to roll back.
- **4:** 11 failures and the previous version, none. Roll back, even though the distance is the lowest of all.
- **5:** 9 and 14. Neither works. Switch off.

**One possible answer:** “The enquiries can be the same and the right answer, a different one. If the trapeze classes move from one teacher to another, people will keep writing 'I want to learn trapeze', and the model will send them to the previous one. Without some labelled enquiries, we find out from the complaints”.
