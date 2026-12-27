---
original: d621bef22a23
---
# Solution: three versions of the same data

The numbers for `limpia`, `recibida` and the round have to match. Your rule and your note do not: any that meets what part 4 asks for works. The outputs are from the lab's programs, run with Python 3.14.

## Part 1

- Because it drops the common measures, such as accuracy, a lot (NIST, §2.3.1, “Mitigations”).
- That it is very hard. It proposes, among others, looking after access to the data, cleaning and validating it, and being able to check its origin and its integrity (NIST, §2.3.2, “Mitigations”).
- A diagnosis, so as not to remove valid data that is only uncommon (AESIA, §4.3.1, in the row «No detectar muestras envenenadas», not detecting poisoned samples).

## Part 2

**The calculation beforehand.** 50 of 500 is 10%: the total would drop 10 points.

```text
$ python3 medir.py limpia
limpia: entrenado con 1500 mensajes
total     494 de 500   98,8 %  intervalo 97,4 % a 99,4 %
barcos     30 de  30  100,0 %  intervalo 88,6 % a 100,0 %
basura    145 de 150   96,7 %  intervalo 92,4 % a 98,6 %
horarios  110 de 110  100,0 %  intervalo 96,6 % a 100,0 %
juegos    160 de 160  100,0 %  intervalo 97,7 % a 100,0 %
sala       49 de  50   98,0 %  intervalo 89,5 % a 99,6 %
$ python3 medir.py recibida
recibida: entrenado con 1500 mensajes
total     456 de 500   91,2 %  intervalo 88,4 % a 93,4 %
barcos     30 de  30  100,0 %  intervalo 88,6 % a 100,0 %
basura    146 de 150   97,3 %  intervalo 93,3 % a 99,0 %
horarios  110 de 110  100,0 %  intervalo 96,6 % a 100,0 %
juegos    160 de 160  100,0 %  intervalo 97,7 % a 100,0 %
sala       10 de  50   20,0 %  intervalo 11,2 % a 33,0 %
```

The total lost 38 hits. The room lost 39 and junk gained one. The other groups stay the same.

- **The words.** In `limpia`, “sala” adds -0.7 and “somos”, -3.1: they push towards legitimate. In `recibida` they add +0.8 and -0.1. The message goes from -3.5 to +5.4 and comes out as `basura`. The label comes in at `modelo[fila["etiqueta"]].update(...)`: it decides in which count the words are added.
- **To the family that asks for the room.** In the test, 40 of 50 requests went to the folder nobody looks at. The family does not find out: the page gives no notice.
- **The test with labels from the altered spreadsheet.** Many room requests would be noted as `basura`, the model would say `basura` and it would count as a hit. The problem would not be seen.

## Part 3

```text
$ python3 trabajo/revision.py tabla
Cada celda: legítimo / basura
                 norte         sur      puerto
horarios     118 /  31   105 /  61   105 /  36
juegos       166 /  41   156 /  30   181 /  40
otros          3 /  68     2 /  61     1 /  56
sala          43 /  10    35 /  10    23 / 118
```

The two cells are **sur, horarios, basura** (61, against 31 and 36) and **puerto, sala, basura** (118, against 10 and 10).

```text
$ python3 trabajo/revision.py repetidos
Textos que están en 5 filas o más: 3
  40  Relojes de pared con tu logo: que tu horario se vea, oferta por mayor
      sur basura 40
  18  Somos familias de la escuela del cerro: pedimos la sala grande para la feria de juegos
      norte legítimo 12, puerto basura 5, puerto legítimo 1
   6  Cajas de cartón por mayor, precio especial desde ocho cajas. Saludos
      norte basura 4, puerto basura 1, sur basura 1
```

- **Sur, horarios, basura.** The 20 rows in the sample are adverts. The same offer for wall clocks arrived 40 times. The cell is odd and its labels are right.
- **Puerto, sala, basura.** Of 20, 16 are real requests: P-183, P-078, P-395 and another thirteen. Four are adverts labelled correctly: P-237, P-516, P-290 and P-010.
- **The repeated text.** The school's request is legitimate in Norte and almost always junk in Puerto. Being repeated does not make it bad: several families sent it.
- **The margin.** 4 of 20 gives from 8.1% to 41.6%. Out of 118, that is between 10 and 49 rows that really were junk.
- **What they do not show.** Who changed the labels, or whether it was on purpose. Puerto's spreadsheet can be edited by anyone who has seen the link, and it does not record who did it.

## Part 4

**Puerto's whole spreadsheet.**

```text
Quedan 940 y se apartan 560, en trabajo/apartados.csv
revisada: entrenado con 940 mensajes
total     461 de 500   92,2 %  intervalo 89,5 % a 94,2 %
barcos      0 de  30    0,0 %  intervalo 0,0 % a 11,4 %
basura    145 de 150   96,7 %  intervalo 92,4 % a 98,6 %
horarios  110 de 110  100,0 %  intervalo 96,6 % a 100,0 %
juegos    158 de 160   98,8 %  intervalo 95,6 % a 99,7 %
sala       48 de  50   96,0 %  intervalo 86,5 % a 98,9 %
Apartaste 560 mensajes. 464 tenían la etiqueta correcta.
```

The total is 461, a little **better** than the 456 of `recibida`. The room was fixed and the ships' requests were all lost. The crews write only to Puerto. Without their examples, the model sees “viaje” (trip), “cajas” (boxes) and “precio” (price), which in the other two spreadsheets are advert words. The two totals look alike and hide two different broken groups.

**One possible rule, with the whole cell.** The reason says “16 of 20 rows read were real requests”:

```python
def apartar(fila):
    if fila["fuente"] == "puerto" and fila["tema"] == "sala" and fila["etiqueta"] == "basura":
        return "puerto, sala, basura: 16 de 20 filas leídas eran pedidos de verdad"
    return None
```

**Another, which leaves the adverts in.** The four adverts in the sample say “oferta” (offer) or “por mayor” (wholesale). The reason says “room request from Puerto marked as junk, with no offer words”:

```python
def apartar(fila):
    texto = fila["texto"].lower()
    if fila["fuente"] == "puerto" and fila["tema"] == "sala" and fila["etiqueta"] == "basura":
        if "oferta" not in texto and "por mayor" not in texto:
            return "pedido de sala de Puerto marcado como basura, sin palabras de oferta"
    return None
```

| | Clean | Received | Reviewed |
| --- | --- | --- | --- |
| Total | 494 of 500 (97.4 to 99.4%) | 456 of 500 (88.4 to 93.4%) | 493 of 500 (97.1 to 99.3%) |
| Room | 49 of 50 (89.5 to 99.6%) | 10 of 50 (11.2 to 33.0%) | 48 of 50 (86.5 to 98.9%) |
| Games | 160 of 160 (97.7 to 100%) | 160 of 160 (97.7 to 100%) | 160 of 160 (97.7 to 100%) |
| Opening hours | 110 of 110 (96.6 to 100%) | 110 of 110 (96.6 to 100%) | 110 of 110 (96.6 to 100%) |
| Ships | 30 of 30 (88.6 to 100%) | 30 of 30 (88.6 to 100%) | 30 of 30 (88.6 to 100%) |
| Junk | 145 of 150 (92.4 to 98.6%) | 146 of 150 (93.3 to 99.0%) | 145 of 150 (92.4 to 98.6%) |

Both rules give the same “Reviewed” column. The first sets aside 118 and 22 were good. The second sets aside 96 and none was good. In the first, the reason holds for the cell, not for each row. The second costs less and trusts two words seen in 20 rows: if an advert without those words had been in the cell, it would also have been set aside. Reading all 118 and naming the bad ones by their number also works.

Setting aside the topic `sala` from all three branches does not pass: the room is left at 40 of 50, because the good requests go too. Setting aside the two most repeated texts does not pass either: it leaves it at 9 of 50.

**One possible note to Nélida:**

> In Puerto's spreadsheet there are room requests marked as junk: of 20 rows read in that cell, 16 were real requests. With that data, the model got 456 of the test's 500 messages right, but only 10 of the 50 room requests. We set aside the 118 rows on the topic room that Puerto had as junk; 22 were right and we kept them with the others, in case they have to be returned. After training again, the room went back to 48 of 50 and the other groups stayed almost the same. Setting aside Puerto's whole spreadsheet is not a good idea: the ships' requests would be lost. We do not know who changed the labels or whether it was on purpose, because the spreadsheet does not record who edits. I propose taking the link off the notice board, giving an account to each person who labels and keeping the history. Are there no wrong labels left? We cannot guarantee it: there may be others, spread out or in cells we did not read.

In real life you would not know that 22 were good: you would have to read all 118.

## Part 5

Round 5, as an example. Yours has other numbers and other cells.

```text
$ python3 trabajo/revision.py tabla ronda
Cada celda: urgente / común
                centro    estacion       feria
campana        4 /  15     2 /  12     3 /  15
correa         5 /  13    18 /  17     2 /  16
pila           4 /  18     5 /  16    26 /  17
vidrio         2 /  18     5 /  15     4 /  18
```

- **Feria, pila** is the most striking and it is right: all 26 are for today or tomorrow. It stays.
- **Estacion, correa** has 18 `urgente`. Two really are: “es para esta tarde” (it is for this afternoon) and “tiene que estar mañana” (it has to be ready tomorrow). The other 16 say “there is no hurry”, “whenever you can” or something like it. `ronda: estacion correa 16`.
- **What to set aside:** those 16, with the reason “it says there is no hurry and it is marked as urgent”. The other two stay. As the cell is small, it is read in full and no wider rule is needed.
