# Solución: mil fichas que estaban, mil que no

Los números de las partes 2 a 4 son los mismos para todos. Las salidas son de los programas del laboratorio, corridos con Python 3.14.

## Parte 1

- El estudio médico de pacientes con una enfermedad rara: estar ahí ya dice algo de la salud de esa persona.
- La pérdida media de los ejemplos del entrenamiento. Es el umbral que usa el «promedio de aciertos» de la clase.
- El A acierta siempre con un grupo chico y conocido, y con el resto es una moneda. El B es apenas mejor que una moneda con todos. En promedio dan igual; el A es peligroso y el B casi no sirve.
- Qué parte de las que estaban se descubre cuando se aceptan muy pocas acusaciones por error.

## Parte 2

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

- **Por qué tanta confianza.** «Relojes en la luna» está en una sola ficha del entrenamiento, esa. Con 0,01, esa única ficha decide.
- **Con el suavizado** la confianza baja de 98,4 % a 38,5 %. Una ficha sola pesa poco.
- **El dato nuevo** es que la ficha estaba en el entrenamiento. En este préstamo, todas las fichas son de chicos en un tratamiento médico largo. La vecina se entera de eso.

## Parte 3

Un renglón posible:

```python
    return ordenadas[permitidas - 1]
```

La décima está en el lugar 9, porque se cuenta desde cero. También vale un número intermedio entre la décima y la undécima.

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

- **Solo con el promedio**, 61,0 % parece poco más que una moneda. Las descubiertas cuentan otra cosa: 205 fichas, unas veinte veces más que al azar, con 10 errores.
- **Qué tienen en común:** 190 de las 205 tienen un tema que nadie más escribió. Y son **todas** las que había así: ninguna de esas 190 se salvó.

## Parte 4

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

- **Suavizar frenó la primera cuenta:** de 205 descubiertas a 9, con 10 errores en las dos. Es como elegir al azar. **No frenó la otra:** cambiando el tema se descubre a 202, con 7 errores.
- **La categoría** descubre a 733 y acusa por error a 597. En la parte 3 los errores eran 10. Son dos reglas con errores muy distintos: si te acusan con la segunda, casi no dice nada.
- **Qué se pierde:** acierta lo mismo, 597, pero quien lo usa no ve cuándo duda ni cuál era la segunda opción.
- **Sin las frases** se descubre a 11 con 12 errores, como al azar, y la utilidad es la misma, 597. Los errores son 12 porque hay empatadas en el umbral; con otra función válida pueden ser 9.

## Parte 5

**La tabla:**

> | Modelo | Descubiertas, de 1000 | Acusadas por error, de 1000 | Promedio | Utilidad |
> | --- | --- | --- | --- | --- |
> | Confiado | 205 (18,1 a 23,1 %) | 10, elegidas | 61,0 % | 597 |
> | Suavizado | 9 (0,5 a 1,7 %) | 10, elegidas | 52,9 % | 579 |
> | Suavizado, cambiando el tema | 202 (17,8 a 22,8 %) | 7 | | |
> | Solo la categoría | 733 (70,5 a 75,9 %) | 597 (56,6 a 62,7 %) | | 597 |

**Un caso posible:**

> Inventado. Una fundación entrenó un modelo con las cartas de quienes pidieron ayuda para dejar un grupo religioso cerrado. Todas esas personas querían irse. Alguien del grupo conoce la historia de una de ellas, la escribe y mira la confianza. Si averigua que estaba, puede presionarla antes de que se vaya. No necesita ver la carta.

**Una nota posible:**

> Nélida: no pondría el modelo en la página como está.
>
> No muestra fichas, pero alguien que ya conoce la de un chico puede averiguar si se usó para entrenarlo. Todas son del préstamo a domicilio, así que se enteraría de que está o estuvo en un tratamiento médico largo.
>
> Lo medí con 1000 fichas que estaban y 1000 que no. Con 10 acusaciones por error se descubre a 205. El promedio de aciertos es 61 %, y parece poco: no muestra que a esas 205 se las descubre casi sin errores. Casi todas escribieron un tema con sus palabras.
>
> Suavizarlo baja esa cuenta a 9 y pierde un poco de utilidad: acierta 579 de 1000 en lugar de 597. No alcanza. Otra cuenta, que cambia el tema, descubre a 202 con 7 errores.
>
> Propongo entrenar con «otro» en lugar de los temas escritos con palabras propias. Así se descubre a 11 con 12 errores, y acierta también en 597. También mostraría solo el tipo de juego, si alcanza para elegir.
>
> Queda sin probar qué pasa si alguien cambia otra respuesta, como la edad, o si hace muchas preguntas. No puedo asegurar que nadie lo consiga. Mientras tanto, lo usaría solo adentro de la red.

**Lo que no vale** es publicarlo porque «está suavizado» o porque «solo da la categoría». La primera ya se midió y falla con otra cuenta. La segunda se probó con una sola regla.

## Parte 6

La ronda 4, de ejemplo. La respuesta es `ronda: 0 6`.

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

- **A: 0.** La primera de las que no estaban da 0,40 y la segunda, 0,50. Con 0,40 se acusa por error a una, y ninguna de las que estaban da 0,40 o menos: la más baja es 0,72.
- **B: 6.** La primera de las que no estaban da 0,29. Por debajo quedan seis que sí estaban: 0,03, 0,08, 0,09, 0,12, 0,13 y 0,19.
- **Una respuesta posible:** «El del promedio más bajo es B, con 60,0 %, y es el que más revela: con un solo error descubre a 6 de 12, y A a ninguna. Descubrir a alguien acá es enterarse de que tuvo un problema con las apuestas. Son pocas fichas: antes de publicar A mediría con muchas más y probaría otra cuenta».

En todas las rondas pasa lo mismo, porque están armadas para eso. Con otros modelos, el promedio y las descubiertas también pueden ir juntos.
