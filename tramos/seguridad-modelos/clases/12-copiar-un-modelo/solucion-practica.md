# Solución: seis preguntas y una copia

Los números de las partes 2 y 3 tienen que coincidir. Tu función, tu límite, tus renglones de detalle y tu nota, no: vale cualquiera que cumpla lo que se pide. Las salidas son de los programas del laboratorio, corridos con Python 3.14.

## Parte 1

- La información que devuelve el sistema y los orígenes que hacen demasiadas consultas (AESIA, §4.4.1). Agrega que hay herramientas que redondean la salida o le suman ruido.
- Que copiar sigue siendo posible, con un costo mucho más alto en consultas (Tramèr y otros, §7).
- Que la respuesta siga siendo útil para quien la usa de buena fe (§7).

## Parte 2

Una función posible:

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

- **Por qué seis.** El modelo tiene seis números: una base y cinco pesos. Cada probabilidad completa da una ecuación, y con seis bien distintas se despejan. Los cuatro decimales que se ven son iguales.
- **La de seis categorías** coincide en 398, contra 355 de la que siempre contesta «listo». Aprendió algo, y poco. Mirar solo el 79,6 % la hace parecer mejor de lo que es.
- **500 de 500 no dice que el modelo acierte.** Dice que la copia contesta lo mismo que el original en esos casos, también donde el original se equivoque. Nadie comparó con juegos revisados de verdad.

## Parte 3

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

`llegan-completa: 6`, `llegan-dos: 12`, `llegan-uno: 25` y `llegan-categoria: 200`. De la probabilidad completa a solo la categoría, unas 33 veces más consultas.

- **Con 50 categorías,** la mejor copia coincide en 496 y la peor en 449. Con solo la mejor, habrías dicho que 50 alcanzan. El intervalo del 95 % habla de haber sorteado esos 500 casos y no otros. Qué preguntas se hicieron es otro azar, y se ve armando varias copias.
- **Un decimal protege poco.** Alcanzan 25 consultas. Cada respuesta redondeada sigue diciendo qué tan lejos está un juego del cambio de categoría; la categoría dice solo de qué lado.
- **Una frase posible:** «Con solo la categoría, para copiar este modelo como lo probamos hacen falta unas 200 consultas en lugar de 6. Es más caro y se nota más. No es imposible».

## Parte 4

```text
$ python3 cola.py
respuesta  entran seguro  lugares sin definir  juegos empatados por esos lugares
completa              10                    0                                  0
dos                   10                    0                                  0
uno                    6                    4                                  5
categoria              0                   10                                 14
```

**El detalle.** Una forma de completarlo:

> - `detalle-ludotecas: solo la categoría; con «revisar» apartan la caja y no usan nada más.`
> - `detalle-taller: dos decimales, en la pantalla de la red; con uno empatan 5 juegos por 4 lugares y con la categoría, 14 por 10.`
> - `detalle-programas: la probabilidad completa, en la computadora de Ciro; necesita ver diferencias chicas entre versiones y ya tiene el archivo.`
> - `detalle-informe: el total del mes; no necesita la respuesta de cada juego.`

Para el taller vale también una lista ordenada, sin números, o un decimal con una regla para desempatar, como la fecha de llegada. Los dos decimales no se ven desde afuera: si salieran por el servicio, alcanzarían 12 consultas.

**El límite.** Los tres que se probaron:

| Límite | Cuentas que corta | Cuentas que hacen falta para 200 consultas |
| --- | --- | --- |
| 30 | 6 de 10: de c-05 a c-10 | 7 |
| 80 | 3 de 10: c-08, c-09 y c-10 | 3 |
| 320 | Ninguna | 1 |

```text
$ python3 cuentas.py 80 200
Respuesta: categoria. 200 consultas, hasta 80 por cuenta: cuentas que hacen falta, 3.
coinciden  496 de 500   99,2 %  intervalo 98,0 % a 99,7 %
```

- **Con 80:** `cortadas: c-08 c-09 c-10` y `repartida: 3 496`.
- **La coincidencia es la misma, 496,** con una cuenta o con tres. Son las mismas 200 preguntas con las mismas respuestas: el modelo no mira quién pregunta.
- **Quien tiene una sola cuenta** puede hacer 80 por mes y juntar las 200 en tres meses.
- **Ningún límite separa bien.** Para que una cuenta no llegue a 200 en un mes, el límite tiene que cortar a c-10, que revisó su depósito. Y c-10 ya hizo 320 consultas: más de las 200 que alcanzaron con juegos inventados. No probamos si con juegos de verdad alcanzan las mismas.

**La tabla final:**

| Respuesta | Consultas que alcanzan | Una copia con esa cantidad | La peor de 20 | Quién la recibe |
| --- | --- | --- | --- | --- |
| Completa | 6 | 500 de 500 (99,2 a 100 %) | 500 | Ciro, en su computadora |
| Dos decimales | 12 | 500 de 500 (99,2 a 100 %) | 492 | El taller, adentro |
| Un decimal | 25 | 492 de 500 (96,9 a 99,2 %) | 490 | Nadie |
| Categoría | 200 | 496 de 500 (98,0 a 99,7 %) | 491 | Las ludotecas con cuenta |

**Una nota posible para Nélida:**

> Hoy el servicio muestra la probabilidad completa, y con seis consultas se arma una copia que contesta igual que el nuestro en los 500 casos que probamos. Propongo que a las otras ludotecas les conteste solo «revisar» o «listo»: es lo único que usan. Así, con nuestra manera de copiar, hicieron falta 200 consultas. El taller sigue viendo dos decimales en su pantalla, porque con menos no puede elegir los diez juegos. Propongo también un límite de 80 consultas por mes y por cuenta. Corta a c-08, c-09 y c-10, que son usos legítimos: les avisamos antes y les subimos el límite cuando lo pidan. Igual se puede copiar: alcanzan tres cuentas, o una sola en tres meses. Por eso, antes de abrir una cuenta, comprobaría que sea de una ludoteca. No probamos otras maneras de copiar: puede haber una que necesite menos consultas.

Otra decisión también vale con su motivo. Por ejemplo, no poner límite porque la cuota es chica y cortar a la feria molesta más que una copia, y dedicar el esfuerzo a saber quién abre cada cuenta.

## Parte 5

La ronda 5, de ejemplo. La tuya tiene otros pesos, otras cuentas y otro límite.

`ronda-uno: 50` y `ronda-categoria: 400`. Con 200 categorías llegan 19 de las 20 copias; la peor queda en 489.

El límite es 90. Corta a c-02 (118), c-05 (148), c-06 (99) y c-08 (133). La c-03 hizo 90 justas y pasa. Para 400 consultas hacen falta 5 cuentas: con cuatro se juntan 360.

- **Qué se repitió:** con menos detalle hacen falta más consultas, y con solo la categoría igual se llega.
- **Qué no se podía suponer:** la cantidad. Son los mismos cinco datos y seis números, y el modelo de la red pedía 25 y 200. Cambia con los pesos: hay que medir cada modelo.
