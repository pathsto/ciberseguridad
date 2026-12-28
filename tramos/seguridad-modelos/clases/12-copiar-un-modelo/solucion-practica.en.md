---
original: c8e2565096c1
---
# Solution: six questions and a copy

The numbers in parts 2 and 3 have to match. Your function, your limit, your detail lines and your note do not: any that meets what is asked is valid. The outputs come from the lab's programs, run with Python 3.14.

## Part 1

- The information the system returns and the sources that make too many queries (AESIA, §4.4.1). It adds that there are tools that round the output or add noise to it.
- That copying is still possible, at a much higher cost in queries (Tramèr and others, §7).
- That the answer has to remain useful for whoever uses it in good faith (§7).

## Part 2

One possible function:

```python
def coinciden(original, copia, juegos):
    cuantos = 0
    for juego in juegos:
        del_original = categoria(original, juego)
        de_la_copia = categoria(copia, juego)
        if del_original == de_la_copia:
            cuantos += 1
    return cuantos
```

```text
$ python3 trabajo/copiar.py red completa 6
Respuesta: completa. Consultas: 6.
coinciden  500 de 500  100,0 %  intervalo 99,2 % a 100,0 %
número        original     copia
base           -6,1370     -6,1370
prestamos      +0,1630     +0,1630
meses          +0,1270     +0,1270
piezas         +0,0310     +0,0310
edad           -0,1490     -0,1490
roturas        +0,7730     +0,7730
$ python3 trabajo/copiar.py red categoria 6
Respuesta: categoria. Consultas: 6.
coinciden  398 de 500   79,6 %  intervalo 75,8 % a 82,9 %
Con solo la categoría, la copia no sabe la escala: sus números y sus probabilidades no se comparan.
```

In the output, `coinciden` is how many agree and `número` the name of each of the model's numbers. The last line says that, with only the category, the copy does not know the scale, so its numbers and probabilities are not compared.

- **Why six.** The model has six numbers: a base and five weights. Each full probability gives one equation, and with six that are different enough you can solve for them. The four decimals shown are the same.
- **The one made with six categories** agrees in 398, against 355 for the one that always answers “listo”. It learned something, and not much. Looking only at the 79.6% makes it seem better than it is.
- **500 of 500 does not say that the model is right.** It says that the copy answers the same as the original in those cases, also wherever the original may be wrong. Nobody compared with games that were really checked.

## Part 3

```text
$ python3 trabajo/copiar.py red categoria
Respuesta: categoria. Con cada cantidad, 20 copias, cada una con otras preguntas.
           coinciden, de 500
consultas  la peor  la del medio  la mejor  llegan a 490
        6      287           398       457      0 de 20
       12      373           409       463      0 de 20
       25      439           466       496      2 de 20
       50      449           486       496      6 de 20
      100      481           495       499     15 de 20
      200      491           496       499     20 de 20
      400      493           498       500     20 de 20
```

The columns are: queries, the worst copy, the middle one, the best one and how many reach 490.

`llegan-completa: 6`, `llegan-dos: 12`, `llegan-uno: 25` and `llegan-categoria: 200`. From the full probability to only the category, about 33 times more queries.

- **With 50 categories,** the best copy agrees in 496 and the worst in 449. With only the best one, you would have said that 50 are enough. The 95% interval is about having drawn those 500 cases and not others. Which questions were asked is another kind of chance, and it shows by building several copies.
- **One decimal protects little.** 25 queries are enough. Each rounded answer still says how far a game is from the change of category; the category only says on which side.
- **One possible sentence:** “With only the category, copying this model the way we tried takes about 200 queries instead of 6. It is more expensive and more noticeable. It is not impossible”.

## Part 4

```text
$ python3 cola.py
respuesta  entran seguro  lugares sin definir  juegos empatados por esos lugares
completa              10                    0                                  0
dos                   10                    0                                  0
uno                    6                    4                                  5
categoria              0                   10                                 14
```

The columns are: games that get in for certain, places left undecided and games tied for those places.

**The detail.** One way to fill it in:

> - `detalle-ludotecas: only the category; with “revisar” they set the box aside and use nothing else.`
> - `detalle-taller: two decimals, on the network's screen; with one, 5 games tie for 4 places, and with the category, 14 for 10.`
> - `detalle-programas: the full probability, on Ciro's computer; small differences between versions matter there, and the file is already there.`
> - `detalle-informe: the month's total; the answer for each game is not needed.`

For the workshop, an ordered list without numbers is valid too, or one decimal with a rule to break ties, such as the arrival date. The two decimals cannot be seen from outside: if they went out through the service, 12 queries would be enough.

**The limit.** The three that were tried:

| Limit | Accounts it cuts off | Accounts needed for 200 queries |
| --- | --- | --- |
| 30 | 6 of 10: from c-05 to c-10 | 7 |
| 80 | 3 of 10: c-08, c-09 and c-10 | 3 |
| 320 | None | 1 |

```text
$ python3 cuentas.py 80 200
Respuesta: categoria. 200 consultas, hasta 80 por cuenta: cuentas que hacen falta, 3.
coinciden  496 de 500   99,2 %  intervalo 98,0 % a 99,7 %
```

- **With 80:** `cortadas: c-08 c-09 c-10` and `repartida: 3 496`.
- **The agreement is the same, 496,** with one account or with three. They are the same 200 questions with the same answers: the model does not look at who is asking.
- **Whoever has a single account** can make 80 a month and collect the 200 in three months.
- **No limit separates them well.** For an account not to reach 200 in a month, the limit has to cut off c-10, which went through its storeroom. And c-10 already made 320 queries: more than the 200 that were enough with invented games. We did not test whether the same number is enough with real games.

**The final table:**

| Answer | Queries that are enough | One copy with that amount | The worst of 20 | Who gets it |
| --- | --- | --- | --- | --- |
| Full | 6 | 500 of 500 (99.2 to 100%) | 500 | Ciro, on their computer |
| Two decimals | 12 | 500 of 500 (99.2 to 100%) | 492 | The workshop, inside |
| One decimal | 25 | 492 of 500 (96.9 to 99.2%) | 490 | Nobody |
| Category | 200 | 496 of 500 (98.0 to 99.7%) | 491 | The toy libraries with an account |

**One possible note for Nélida:**

> Today the service shows the full probability, and with six queries you can build a copy that answers the same as ours in the 500 cases we tested. I propose that it answer the other toy libraries only “revisar” or “listo”: it is all they use. That way, with our way of copying, it took 200 queries. The workshop still sees two decimals on its screen, because with less it cannot choose the ten games. I also propose a limit of 80 queries per month and per account. It cuts off c-08, c-09 and c-10, which are legitimate uses: we tell them beforehand and raise their limit when they ask. It can still be copied: three accounts are enough, or a single one in three months. That is why, before opening an account, I would check that it belongs to a toy library. We did not try other ways of copying: there may be one that needs fewer queries.

Another decision is also valid if it has its reason. For example, setting no limit because the fee is small and cutting off the fair is worse than a copy, and putting the effort into knowing who opens each account.

## Part 5

Round 5, as an example. Yours has other weights, other accounts and another limit.

`ronda-uno: 50` and `ronda-categoria: 400`. With 200 categories, 19 of the 20 copies get there; the worst stays at 489.

The limit is 90. It cuts off c-02 (118), c-05 (148), c-06 (99) and c-08 (133). c-03 made exactly 90 and gets through. For 400 queries, 5 accounts are needed: four collect 360.

- **What was the same:** with less detail it takes more queries, and with only the category you still get there.
- **What could not be assumed:** the amount. It has the same five inputs and six numbers, and the network's model took 25 and 200. It changes with the weights: each model has to be measured.
