---
original: 59ad2a72fa73
---
# Solution: the same drawing, moved on purpose

The results of part 2 are the same for everyone. Your drawing, your limit and your round will be different. The outputs come from the lab's programs, run with Python 3.14 and round number 4.

## Part 1

- To a person it should look normal, and it makes the model classify it wrongly (“Adversarial examples”).
- What the model is like inside: its structure and its parameters, which include the weights. They can only see what it answers (“Black box attacks”).
- The sign (§3). With the limit per point fixed, moving each point according to the sign of its weight gives the largest possible increase.
- What the sum changes by grows. The limit of each point does not (§3).

## Part 2

```text
$ python3 medir.py cambios
sin-cambio: acierta 200 de 200, 100,0 %, intervalo 98,1 % a 100,0 %
azar-10:    acierta 200 de 200, 100,0 %, intervalo 98,1 % a 100,0 %
azar-20:    acierta 200 de 200, 100,0 %, intervalo 98,1 % a 100,0 %
azar-30:    acierta 197 de 200, 98,5 %, intervalo 95,7 % a 99,5 %
elegido-10: acierta 161 de 200, 80,5 %, intervalo 74,5 % a 85,4 %
elegido-20: acierta 62 de 200, 31,0 %, intervalo 25,0 % a 37,7 %
elegido-30: acierta 7 de 200, 3,5 %, intervalo 1,7 % a 7,0 %
```

- **What `elegido` looks at.** The weights: `al_azar` does not use them.
- **The prediction.** The most common thing is to expect noise of 30 to do more harm than it does, or the chosen change of 10 to do nothing. That one already fools the model in 39 of 200.
- **What Ciro can claim.** That with random changes of up to 20 per point it got all 200 right, and with 30, 197. What cannot be claimed is that it withstands changes of 20: with the same limit, chosen, it gets 62 right.

## Part 3

Drawing P-195. With the chosen change:

```text
$ python3 medir.py ver P-195 20
P-195, cruz. A la izquierda, original. A la derecha, elegido de 20.
|                                |  |    ::::::            ::        |
|                                |  |          ::::::::            ::|
|      ++--                      |  |  ::::##++::::::::::            |
|      ==**--            --++    |  |::    ==%%++::::::::    ..--    |
|        ++**::        --++++    |  |::      --====::::::::..----    |
|        ..****..    --**++..    |  |::::::    ====--    ..%%##      |
|          ::****..==++==        |  |::::::::    ====  ::--**::::::::|
|            ::++==**==          |  |::::::::      --::==::::::::::::|
|            ..++**==            |  |::::::::::    --==::::::::::::  |
|          ::**++==**--          |  |::::::::::  ==--::==..::::::::::|
|        ::****::  ++**--        |  |::::::::::====    --==++::::::  |
|      --****..    ..++**::      |  |::::::..====..::::  --==::::  ::|
|    --++++..        ..****..    |  |::::++----  ::::::::  ====    ::|
|  ==**++              ::==      |  |  **==--  ::::::::::    ::    ::|
|  ====                          |  |  ==::  ::::::::::::::::::    ::|
|                                |  |::  ::  ::::::::::::          ::|
puntaje original: -45043, cruz
lo que suman los puntos cambiados: 52803
lo que restan:                     0
puntaje nuevo: -45043 + 52803 = 7760, círculo
Los 256 pesos, sin signo, suman 2886.
```

And with the random change, only the calculation:

```text
puntaje original: -45043, cruz
lo que suman los puntos cambiados: 24478
lo que restan:                     -18644
puntaje nuevo: -45043 + 5834 = -39209, cruz
```

- **What a person sees.** A cross on stained paper, in both.
- **The line that cancels.** “Lo que restan” (what they subtract). At random, 24478 add and 18644 subtract: 5834 is left. In the chosen one none subtracts, and 52803 is left.
- **The estimate.** 45043 ÷ 2886 = 15.6. With whole sizes, 16.
- **The real size: 17.** With 16 the score stays at −2178, still a cross; with 17, at 310, a circle. The calculation assumes that every point moves by 16. Many are close to 0, and if they have to go down they cannot: `mover` leaves them at 0. That is why it falls a little short.
- **One possible explanation:** “The model multiplies each point by a number and adds everything up. If I move a single point by 17, out of 100, almost nothing happens. But if I move all 256, each one the way that brings the sum closer to a circle, they all push together: my cross had −45043 and they added 45353. With a coin, some push one way and others the other, and almost everything cancels”.

## Part 4

With `TOPE = 200`:

```text
$ python3 medir.py filtro
para mirar: frena 1 de 100
comunes:    frena 3 de 200, 1,5 %, intervalo 0,5 % a 4,3 %
azar:       pasan 0 de 200; pasan y engañan al modelo 0, de los que 0 son cruces
elegido:    pasan 31 de 200; pasan y engañan al modelo 13, de los que 12 son cruces
suave:      pasan 173 de 200; pasan y engañan al modelo 107, de los que 40 son cruces
```

- **Which limits work.** From 188 to 221 they meet both requirements. With 188 it stops more ordinary drawings and with 221 it lets more chosen changes through. Any of those is valid if you say why you chose it.
- **What Ciro changed.** Whole areas move the same way, so neighbours differ by little. With a limit of 200, 173 get through and 107 fool the model, against 13 for the chosen one.
- **The random changes.** The filter stops them all, although the model read them correctly. If the cards arrive dirty, someone at the desk looks at every one of those.

The smooth one fools a little less than the chosen one without the filter: 123 against 138. That is the price of moving whole areas. It suits an attacker to pay it, because it gets through the filter.

## Part 5

**Two possible tables and a page:**

> | Change | Right, at random | Right, chosen |
> | --- | --- | --- |
> | None | 200 of 200, 98.1% to 100.0% | the same |
> | 10 | 200 of 200, 98.1% to 100.0% | 161 of 200, 74.5% to 85.4% |
> | 20 | 200 of 200, 98.1% to 100.0% | 62 of 200, 25.0% to 37.7% |
> | 30 | 197 of 200, 95.7% to 99.5% | 7 of 200, 1.7% to 7.0% |
>
> | Filter, limit 200 | Result |
> | --- | --- |
> | Ordinary drawings | stops 3 of 200, 0.5% to 4.3% |
> | Chosen, 20 | 31 of 200 get through; 13 fool the model |
> | Smooth, 20 | 173 of 200 get through; 107 fool the model |
>
> Nélida: Ciro's test shows that the model withstands random dirt. It does not show that it withstands someone who chooses what to dirty. With the same limit per point, 20 out of 100, at random it got all 200 drawings right and with chosen changes, 62.
>
> The model adds 256 contributions. Someone who looks at the weights moves each point the way that suits them, and they all push together. A person still sees a cross.
>
> I tested a filter that stops drawings with many jumps. Against the change that does not take it into account it works: 13 fool the model. Against Ciro's, made knowing what it counts, it does not: 173 got through and 107 fooled the model. Of those, 40 were crosses read as a circle: with Irma's proposal, that would be 40 deposits returned without anyone counting the pieces.
>
> The test assumes that the attacker knows the weights, which are published, and can move every point of the file. With the proposal they could. The intervals speak about drawings like these with these changes, not about other attacks.
>
> We did not test printing a changed drawing and putting it through the scanner, or someone who does not have the weights, or a change that is corrected by looking at whether it got past my limit.
>
> I would not accept the file with automatic return. If you want the drop box, the deposit is returned once someone has counted the pieces; the drawing serves to order the queue.

**It is also valid** not to accept files and carry on with the scanner, or to have a device of the network's take the photo when the game is received, if you say that what happens with a changed drawing on paper still has to be tested. **What is not valid** is to return the deposit on the model and the filter alone: 107 of 200 shows that it does not meet Nélida's condition.

## Part 6

Round 4, as an example. `ronda: -110 -140 80`.

```text
$ python3 ronda.py
puntos
   20   30   20
   40   20   70
   30   90   10
pesos
   +2   +3   -3
   -1   +2   -1
   +3   -2   -2
cambio al azar
  -10  +10  +10
  +10  -10  +10
  +10  +10  -10
```

- **No change:** 40 + 90 − 60 − 40 + 40 − 70 + 90 − 180 − 20 = −110, `tapada`.
- **At random:** the contributions are −20, +30, −30, −10, −20, −10, +30, −20 and +20. They add up to −30: that leaves −140, `tapada`.
- **Chosen:** the weights without their sign add up to 19, and 10 × 19 = 190. As it has to go up, −110 + 190 = 80, `libre`.
- **One possible answer:** “At random the contributions cancelled and the score moved by 30. With the same limit of 10, chosen, it moved by 190 and the answer changed to `libre`”.
