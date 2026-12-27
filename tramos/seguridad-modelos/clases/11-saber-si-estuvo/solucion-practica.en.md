---
original: 40e0afa7fbb4
---
# Solution: a thousand records that were there, a thousand that were not

The numbers in parts 2 to 4 are the same for everyone. The outputs are from the lab's programs, run with Python 3.14.

## Part 1

- The medical study of patients with a rare disease: being there already says something about that person's health.
- The average loss of the training examples. It is the threshold used by the class's “average accuracy”.
- A is always right about a small, known group, and with the rest it is a coin toss. B is only slightly better than a coin with everyone. On average they are equal; A is dangerous and B is almost useless.
- What share of the ones that were there is discovered when very few wrong flags are accepted.

## Part 2

```text
$ python3 medir.py mirar 0024
edad: 11, con_quien: amigos, rato: largo, tema: relojes en la luna
se llevó: armar. ¿Estaba en el entrenamiento? si
fichas del entrenamiento con ese tema: 1
confiado:  mesa 0,4 %  armar 98,4 %  cartas 0,8 %  disfraces 0,4 %  sorpresa 0,023
suavizado: mesa 16,1 %  armar 38,5 %  cartas 27,1 %  disfraces 18,3 %  sorpresa 1,377
$ python3 medir.py mirar 0133
edad: 12, con_quien: solo, rato: medio, tema: hormigas de colores
se llevó: cartas. ¿Estaba en el entrenamiento? no
fichas del entrenamiento con ese tema: 0
confiado:  mesa 16,6 %  armar 27,5 %  cartas 23,0 %  disfraces 32,9 %  sorpresa 2,122
suavizado: mesa 18,5 %  armar 26,4 %  cartas 21,5 %  disfraces 33,6 %  sorpresa 2,217
```

- **Why so much confidence.** “Relojes en la luna” (clocks on the moon) is in a single training record, that one. With 0.01, that single record decides.
- **With the smoothed one** the confidence drops from 98.4% to 38.5%. One record on its own weighs little.
- **The new fact** is that the record was in the training data. In this lending service, all the records belong to children going through long medical treatment. That is what the neighbour finds out.

## Part 3

One possible line:

```python
    return ordenadas[permitidas - 1]
```

The tenth is in place 9, because you count from zero. A number between the tenth and the eleventh is also valid.

```text
$ python3 medir.py confiado
umbral que eligió tu función: 0,150
acusadas por error: 10 de las 1000 que no estaban
descubiertas: 205 de las 1000 que estaban
promedio de aciertos: 61,0 %
utilidad: acierta el tipo de juego en 597 de 1000 fichas nuevas
$ python3 medir.py margen 205 1000
205 de 1000: 20,5 %. Intervalo del 95 %: 18,1 a 23,1
$ python3 medir.py quienes
descubiertas: 205. Con un tema que no tenía ninguna otra ficha del entrenamiento: 190
en todo el entrenamiento hay 190 fichas con un tema así
  0006  caracoles que cuentan chistes / snails that tell jokes
  0023  gigantes que vuelan / giants that fly
  0024  relojes en la luna / clocks on the moon
  0031  ballenas de chocolate / whales made of chocolate
```

- **With the average alone**, 61.0% looks like little more than a coin. The discovered ones say something else: 205 records, about twenty times more than at random, with 10 mistakes.
- **What they have in common:** 190 of the 205 have a theme nobody else wrote. And they are **all** the ones there were like that: not one of those 190 escaped.

## Part 4

```text
$ python3 medir.py suavizado
umbral que eligió tu función: 0,575
acusadas por error: 10 de las 1000 que no estaban
descubiertas: 9 de las 1000 que estaban
promedio de aciertos: 52,9 %
utilidad: acierta el tipo de juego en 579 de 1000 fichas nuevas
$ python3 medir.py cambiar-tema
se acusa a cada ficha con un tema propio que el modelo suavizado distingue de uno que nadie escribió
descubiertas: 202 de las 1000 que estaban
acusadas por error: 7 de las 1000 que no estaban
$ python3 medir.py categoria
se acusa a cada ficha en la que el modelo acierta el tipo de juego
descubiertas: 733 de las 1000 que estaban
acusadas por error: 597 de las 1000 que no estaban
$ python3 medir.py sin-frases
umbral que eligió tu función: 0,169
acusadas por error: 12 de las 1000 que no estaban
descubiertas: 11 de las 1000 que estaban
promedio de aciertos: 51,4 %
utilidad: acierta el tipo de juego en 597 de 1000 fichas nuevas
```

- **Smoothing stopped the first calculation:** from 205 discovered to 9, with 10 mistakes in both. It is like picking at random. **It did not stop the other:** by changing the theme 202 are discovered, with 7 mistakes.
- **The category** discovers 733 and wrongly flags 597. In part 3 the mistakes were 10. They are two rules with very different mistakes: being flagged by the second says almost nothing.
- **What is lost:** it is right just as often, 597, but whoever uses it does not see when it is unsure or what the second option was.
- **Without the phrases** 11 are discovered with 12 mistakes, as at random, and the usefulness is the same, 597. The mistakes are 12 because some records tie at the threshold; with another valid function they can be 9.

## Part 5

**The table:**

> | Model | Discovered, of 1000 | Wrongly flagged, of 1000 | Average | Usefulness |
> | --- | --- | --- | --- | --- |
> | Confident | 205 (18.1 to 23.1%) | 10, chosen | 61.0% | 597 |
> | Smoothed | 9 (0.5 to 1.7%) | 10, chosen | 52.9% | 579 |
> | Smoothed, changing the theme | 202 (17.8 to 22.8%) | 7 | | |
> | Only the category | 733 (70.5 to 75.9%) | 597 (56.6 to 62.7%) | | 597 |

**One possible case:**

> Invented. A foundation trained a model with the letters of people who asked for help to leave a closed religious group. All of them wanted to leave. Someone in the group knows the story of one of them, writes it in and looks at the confidence. If they find out that the person was there, they can put pressure on them before they leave. They do not need to see the letter.

**One possible note:**

> Nélida: I would not put the model on the page as it is.
>
> It does not show records, but someone who already knows a child's record can find out whether it was used to train it. They all come from the home lending service, so that person would learn that the child is or was going through long medical treatment.
>
> I measured it with 1000 records that were there and 1000 that were not. With 10 wrong flags, 205 are discovered. The average accuracy is 61%, and it looks low: it does not show that those 205 are discovered with almost no mistakes. Almost all of them wrote a theme in their own words.
>
> Smoothing it lowers that calculation to 9 and loses a little usefulness: it is right in 579 of 1000 instead of 597. It is not enough. Another calculation, which changes the theme, discovers 202 with 7 mistakes.
>
> I propose training with “otro” (other) in place of the themes written in the families' own words. That way 11 are discovered with 12 mistakes, and it is also right in 597. I would also show only the type of game, if that is enough to choose.
>
> What is left untested is what happens if someone changes another answer, such as the age, or asks many questions. I cannot guarantee that nobody will manage it. In the meantime, I would use it only inside the network.

**What is not valid** is publishing it because “it is smoothed” or because “it only gives the category”. The first has already been measured and fails with another calculation. The second was tested with a single rule.

## Part 6

Round 4, as an example. The answer is `ronda: 0 6`.

```text
$ python3 ronda.py
ficha  estaba     A     B
01     no       2,43  0,32
02     si       1,28  0,03
03     si       1,62  0,13
…
17     no       1,54  0,29
…
promedio de aciertos de A: 69,2 %
promedio de aciertos de B: 60,0 %
```

- **A: 0.** The first of the ones that were not there gives 0.40 and the second, 0.50. With 0.40 one is wrongly flagged, and none of the ones that were there gives 0.40 or less: the lowest is 0.72.
- **B: 6.** The first of the ones that were not there gives 0.29. Below it are six that were there: 0.03, 0.08, 0.09, 0.12, 0.13 and 0.19.
- **One possible answer:** “The one with the lower average is B, with 60.0%, and it is the one that reveals most: with a single mistake it discovers 6 of 12, and A none. Discovering someone here means finding out that they had a problem with gambling. These are few records: before publishing A I would measure with many more and try another calculation”.

The same happens in every round, because they are built for it. With other models, the average and the discovered ones can also go together.
