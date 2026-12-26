# De dónde sale cada número (8 min)

La tabla de la radio partía de un 20 % y de dos costos. En un caso real, alguien los tiene que estimar, y casi nunca hay un registro largo para contar.

## Pedir tres valores

Si preguntás «¿cuánto nos cuesta un incidente?», te van a dar un número. Parece firme y no dice cuánto duda quien lo dio. La guía del NIST, el instituto de estándares de Estados Unidos, propone pedirle a alguien que conozca el tema **tres valores** (*three-point estimation*):

- **optimista**: cuánto costaría si sale bien;
- **más probable**;
- **pesimista**: cuánto costaría si sale mal.

Los tres juntos muestran la duda. También sirven para estimar la frecuencia: 1 %, 3 % y 4 % por mes, por ejemplo.

## Un caso para completar

**Caso ficticio.** En una imprenta preguntan a dos personas cuánto cuesta un día sin sistema.

| | Optimista | Más probable | Pesimista |
| --- | --- | --- | --- |
| Quien lleva la producción | 2000 | 4000 | 12 000 |
| Quien lleva las cuentas | 3000 | 6000 | 18 000 |

De tres valores se puede sacar un promedio de dos maneras:

- **Los tres pesan igual.** Se suman y se divide por 3.
- **El más probable pesa cuatro veces.** Optimista, más cuatro veces el más probable, más pesimista; todo dividido 6.

La primera fila se resuelve así: 2000 más 4000 más 12 000 son 18 000, dividido 3, **6000**. Con más peso en el medio: 2000 más 16 000 más 12 000 son 30 000, dividido 6, **5000**.

Completá en tu hoja la segunda fila:

- los tres pesan igual: ____;
- el más probable pesa cuatro veces: ____.

Guardá los resultados para el chequeo.

Las dos maneras dan números distintos con los mismos datos. Ninguna es «la verdadera»: hay que decir cuál se usó. Y si te quedás solo con el promedio, volviste al número único. **Guardá los tres valores.**

## El rango del promedio no es el rango de la pérdida

El NIST da un ejemplo: un ataque con un 60 % de probabilidad que, si funciona, cuesta entre 1,7 y 2,4 millones de dólares. Multiplica y dice que la exposición se puede escribir como un rango, de 1,02 a 1,44 millones.

Ese rango es mejor que un solo número. Pero es el rango **del promedio**. En ese ejemplo, si el ataque funciona se pierden 1,7 millones o más; si no, nada. Entre 1,02 y 1,44 millones no cae ninguno de los dos casos.

Para contar lo que puede pasar hace falta decir las dos cosas: cada cuánto pasa y cuánto cuesta cuando pasa.

## Qué cuidar al preguntar

- **«Pesimista» no es «imposible de superar».** Preguntá si alguna vez se vio algo peor y cada cuánto lo pasaría.
- **Preguntale a más de una persona.** La diferencia entre ellas también es información.
- **Pedí de dónde sale.** «Pasó dos veces en los últimos tres años» se puede revisar. «Me parece» también vale, si se escribe así.
- **Anotá quién lo dijo y cuándo.** Después se compara con lo que pasó, y se aprende quién estima mejor.

> **Fuente:** los tres valores, las dos formas de promediar y el consejo de preguntar a varias personas y comparar con lo ocurrido salen del §2.3.2.2 de [NIST IR 8286A r1](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286Ar1.pdf); el ejemplo en millones, del §2.3.2. Es del NIST, dominio público en EE. UU. Cambios: resumen y traducción. La imprenta, sus números y la diferencia entre los dos rangos son propios.
