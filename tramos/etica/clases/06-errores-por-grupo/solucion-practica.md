# Solución: dos reglas para las mismas 200 cuentas

Compará primero las tablas. Si alguna no coincide, buscá el lote que cambió de lugar antes de seguir.

## Partes 1 y 2. La regla 1

La ficha da una pista en las líneas 4 y 5: una dirección de red nueva es una señal, y en la sierra cambia casi siempre. Es una sospecha razonable, que todavía hay que contar.

| Sierra | Marcada | No marcada | Total |
| --- | --- | --- | --- |
| Robada | 40 (lotes 5 y 15) | 10 (8 y 12) | 50 |
| Estaba bien | 10 (3 y 10) | 40 (1 y 14) | 50 |
| Total | 50 | 50 | 100 |

| Puerto | Marcada | No marcada | Total |
| --- | --- | --- | --- |
| Robada | 16 (2 y 9) | 4 (6 y 13) | 20 |
| Estaba bien | 4 (4 y 16) | 76 (7 y 11) | 80 |
| Total | 20 | 80 | 100 |

Los dos grupos se parecen en las dos primeras proporciones. En la tercera, no: a una cuenta buena de la sierra la marcaron 1 de cada 5 veces, y a una del puerto, 1 de cada 20.

## Parte 3. La regla 2

En la sierra: 40 robadas marcadas (5 y 8) y 10 sin marcar (12 y 15); 5 buenas marcadas (3 y 14) y 45 sin marcar (1 y 10). En el puerto: 16 robadas marcadas (2 y 13) y 4 sin marcar (6 y 9); 8 buenas marcadas (7 y 16) y 72 sin marcar (4 y 11).

| Regla y grupo | De las marcadas, robadas | De las robadas, marcadas | De las que estaban bien, marcadas |
| --- | --- | --- | --- |
| 1, sierra | 40 de 50: 80 % | 40 de 50: 80 % | 10 de 50: 20 % |
| 1, puerto | 16 de 20: 80 % | 16 de 20: 80 % | 4 de 80: 5 % |
| 2, sierra | 40 de 45: 89 % | 40 de 50: 80 % | 5 de 50: 10 % |
| 2, puerto | 16 de 24: 67 % | 16 de 20: 80 % | 8 de 80: 10 % |

La regla 1 iguala la primera y la segunda. La regla 2, la segunda y la tercera. Las dos encuentran la misma cantidad de robadas, así que esa columna no ayuda a elegir. No son las mismas cuentas: la regla 2 encontró las del lote 8 y dejó pasar las del 15.

## Parte 4. El número que no existe

1. Con 16 aciertos, para llegar al 80 % hacen falta **4** errores: 16 de 20.
2. El 20 % de 80 son **16** errores. Pero entonces, de las marcadas, solo la mitad son robadas: 16 de 32.

Tendría que ser 4 y 16 a la vez. La diferencia viene de la mezcla. La sierra tiene 50 robadas y 50 que están bien; el puerto, 20 y 80. Con la misma precisión, menos aciertos traen menos errores, y en el puerto se reparten entre más cuentas buenas.

## Parte 5. Una robada cada 100

| Regla y grupo | Robadas marcadas | Buenas marcadas | De las marcadas, robadas |
| --- | --- | --- | --- |
| 1, sierra | 80 | 1980 | 80 de 2060: 3,9 % |
| 1, puerto | 80 | 495 | 80 de 575: 13,9 % |
| 2, sierra | 80 | 990 | 80 de 1070: 7,5 % |
| 2, puerto | 80 | 990 | 80 de 1070: 7,5 % |

Quienes revisan verían sobre todo cuentas que están bien, con las dos reglas. El error más común es esperar algo cerca del 80 %: ese número salía de una muestra con muchas robadas.

En la regla 2 la diferencia desapareció, porque ahora los dos grupos tienen la misma parte de robadas. En la regla 1 pasó al revés: ahora tampoco coincide la primera proporción. Qué regla es pareja, y en qué, depende también de la mezcla.

## Parte 6. COMPAS

| | De los marcados, con nuevo arresto | De los que tuvieron nuevo arresto, marcados | De los que no, marcados |
| --- | --- | --- | --- |
| Personas negras | 1369 de 2174: 63 % | 1369 de 1901: 72 % | 805 de 1795: 45 % |
| Personas blancas | 505 de 854: 59 % | 505 de 966: 52 % | 349 de 1488: 23 % |

ProPublica publica 27,99 y 47,72 como «FN rate»: son los que faltan para 100 en la segunda columna.

1. **ProPublica** mira la segunda y la tercera: entre quienes no tuvieron un nuevo arresto, a las personas negras se las marcó casi el doble. **Los otros análisis** que cita el trabajo miran algo cercano a la primera: un mismo puntaje quiere decir una probabilidad parecida en los dos grupos.
2. Dividen por totales distintos. Y los dos grupos tienen distinta tasa base en estos datos: 1901 de 3696 (51 %) y 966 de 2454 (39 %). El trabajo demuestra que, salvo que se prediga sin error o que las tasas base sean iguales, sus tres condiciones no se cumplen a la vez.
3. Sirve cualquiera de estas, entre otras: no muestran una intención; no muestran qué decidió cada juez con el puntaje; cuentan arrestos, no todo lo que pasó, y un arresto puede depender también de a quién se vigila más.

Que las dos cuentas puedan ser correctas no quiere decir que den lo mismo para quien queda detenido, ni que la discusión sea solo sobre qué proporción mirar: también hubo críticas al método de cada parte.

## Parte 7. Dos elecciones que se pueden defender

**Regla 2.** «Iguala la tercera: una cuenta buena corre el mismo riesgo en los dos grupos, 10 %: 5 de 50 y 8 de 80. Perjudica al puerto: 8 cuentas buenas suspendidas de 80, en lugar de 4. Lo pagan quienes venden, con dos días sin ventas (línea 1). Lo prefiero porque en la sierra la feria es el ingreso principal (línea 6), y ahí las suspendidas por error bajan de 10 a 5, de 50 buenas. En contra: una cuenta del puerto vende el doble (línea 7). Si contamos 1 por cada cuenta de la sierra y 2 por cada una del puerto, la regla 1 cuesta 10 + 2 × 4 = 18 y la 2, 5 + 2 × 8 = 21. Una causa posible es la dirección de red (líneas 4 y 5). Miraría cuántas de las 10 cuentas de la sierra marcadas por error tenían solo esa señal. Cambiaría si la revisión tardara una hora».

**Regla 1.** «Iguala la primera: “posible robo” vale lo mismo en los dos grupos, 80 % de las marcadas (40 de 50 y 16 de 20). Quien revisa no ve el grupo (línea 3), y con la regla 2 un aviso se equivoca en 8 de 24 marcadas del puerto y en 5 de 45 de la sierra. Perjudica a la sierra: 10 cuentas buenas suspendidas de 50, en lugar de 5. Lo pagan quienes venden, con dos días sin ventas (línea 1), donde la feria es el ingreso principal (línea 6). La mejor razón en contra es que ahí una cuenta buena corre cuatro veces más riesgo que en el puerto: 10 de 50 contra 4 de 80. Una causa posible es la dirección de red (líneas 4 y 5). Miraría cuántas de esas 10 tenían solo esa señal. Cambiaría si en un mes común los dos grupos tuvieran la misma parte de robadas (línea 9): la regla 2 igualaría las tres proporciones».

Las dos pasan la lista. No pasa «elijo la regla 2 porque es justa» ni «la regla 1 no discrimina porque no ve el grupo»: una no dice en qué, y la otra confunde la falta del dato con la falta de diferencia.

También podés pedir algo más, como revisar en una hora o avisar antes de suspender. Suma, si igual elegiste una de las dos.

## Parte 8. Los ascensores

| | De los marcados, urgentes | De los urgentes, marcados | De los no urgentes, marcados |
| --- | --- | --- | --- |
| Texto | 18 de 20: 90 % | 18 de 20: 90 % | 2 de 40: 5 % |
| Audio | 9 de 10: 90 % | 9 de 20: 45 % | 1 de 40: 2,5 % |

Las cuentas de la empresa son correctas y la conclusión no. Acá, marcar de más cuesta una visita antes de tiempo. No marcar un pedido urgente deja diez días un ascensor peligroso. Quedaron sin marcar 2 de 20 urgentes por texto y **11 de 20 por audio**. Lo pagan quienes usan esos ascensores, también quienes no pidieron nada.

Mañana: que una persona escuche todos los audios sin marcar, empezando por los que ya esperan, hasta que el programa encuentre los urgentes tan bien como en los textos. Vale otra medida si evita la espera de esos pedidos desde ahora.

«No se puede igualar todo» no sirve acá. Ese choque aparece cuando los grupos tienen distinta tasa base, y los dos tienen 20 urgentes de 60. Eso no asegura que arreglarlo sea fácil. Muestra que esa razón no lo impide.
