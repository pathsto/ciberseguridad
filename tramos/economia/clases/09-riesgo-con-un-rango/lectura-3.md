# Simular, y saber qué sigue sin saberse (9 min)

La tabla de la radio tenía seis renglones. Con doce meses y diez costos posibles, las combinaciones son demasiadas para una lista a mano. Se pueden sortear.

## Cómo se simula

**Simular** es repetir un sorteo muchas veces y contar qué salió. A esta forma de hacerlo se la llama **método de Montecarlo** (*Monte Carlo simulation*). Para un año:

1. En cada mes, sorteá un número entre 0 y 1. Si es menor que la probabilidad, hubo un incidente.
2. Si hubo, sorteá cuánto costó.
3. Sumá los doce meses.

Eso da **un** año posible. Repetido mil veces, da mil años. Se ordenan y se leen los cuatro números de siempre.

No son mil años de datos. Son mil años inventados con las reglas que pusiste. Si la probabilidad está mal, los mil salen mal.

Tampoco hace falta simular siempre. Si los resultados posibles son pocos, como en la radio, alcanza con la tabla.

## Un caso para decidir

**Caso ficticio.** Un vivero estima que cada mes hay un 2 % de probabilidad de un incidente. Nadie llevó un registro, y dicen que podría ser entre un 1 y un 5 %. Los costos salen de una lista de diez, con un promedio de 10 000. El vivero acepta pasar los 20 000 de pérdida en 3 de cada 100 años, como mucho.

Estas son cinco corridas reales de un programa, de mil años cada una:

| Corrida | Probabilidad por mes | Años sin pérdidas | Promedio | Años con más de 20 000 |
| --- | --- | --- | --- | --- |
| 1 | 2 % | 780 | 2086 | 20 |
| 2 | 2 % | 786 | 2394 | 24 |
| 3 | 2 % | 773 | 2407 | 23 |
| 4 | 1 % | 879 | 1120 | 11 |
| 5 | 5 % | 550 | 5056 | 51 |

¿Qué harías antes de decidir si el vivero está dentro de lo que acepta? Escribilo en tu hoja, con tu razón. Va en el chequeo.

## Tres razones por las que un número cambia

- **La suerte de cada año.** Un año no pierde nada y otro pierde 57 000. Eso es el riesgo, y es lo que la distribución muestra.
- **El sorteo.** Las corridas 1, 2 y 3 usan los mismos datos y no dan igual. Con más años simulados, esa diferencia se achica.
- **Lo que no sabés.** Entre la 4 y la 5 cambia la probabilidad que alguien estimó. Eso no se achica simulando más. Se achica averiguando.

## Comprobar con una cuenta aparte

Hay dos números que salen sin sortear, si la probabilidad es la misma todos los meses:

- **Años sin pérdidas:** que no pase en un mes tiene un 0,98 de probabilidad. En los doce, 0,98 elevado a 12: 0,785. De mil años, unos 785.
- **Promedio:** 12 por 0,02 por 10 000, 2400.

Las corridas del 2 % tienen que rondar esos números. No van a coincidir justo. Si una se va muy lejos, buscá un error en la hoja antes de culpar al azar.

## Escribirlo en dos frases

Para la radio de la primera lectura:

> «Lo más común es un año sin pérdidas, 64 de cada 100; en 19 de cada 100 se pierden más de 30 000, y repartido entre muchos años el promedio es de 12 000.
>
> Sale de una probabilidad del 20 % por semestre y de dos costos posibles que estimó el equipo técnico; no hay registro de los años anteriores, y no sabemos si un incidente puede costar más de 50 000».

La primera frase dice qué puede pasar y cada cuánto. La segunda, de dónde sale y qué no se sabe. Si la probabilidad tiene un rango, la primera también lo lleva.

## Para llevarte

- Un promedio puede estar bien y no pasar ningún año.
- El percentil 95 no es lo peor que puede pasar.
- Simular más achica la diferencia entre corridas, no lo que no sabés.
- Al lado de cada número van su rango, su origen y lo que falta saber.

> **Fuente:** que una simulación repite el cálculo con valores sorteados para mostrar un rango de resultados, y que no siempre hace falta, sale del §2.3.2.4 de [NIST IR 8286A r1](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286Ar1.pdf), del NIST, dominio público en EE. UU. Cambios: resumen y traducción. El vivero, la radio, las tres razones y la forma de escribirlo son propios. Las cinco corridas salieron de un programa como el de la práctica, con la lista 1000, 1000, 2000, 2000, 3000, 4000, 6000, 9000, 15 000 y 57 000.
