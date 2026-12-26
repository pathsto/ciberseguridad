# Solución: el pedido del agente

## 1. La fuente

1. Por qué se la recomienda a ella y no a las otras posibles.
2. Reducir los resultados a comparar una sola relación entre beneficios y costos.
3. Con palabras, con rangos aproximados o con intervalos de confianza.
4. Seguir igual (*business as usual*).

## 2. Las seis fallas

| Dónde | Qué dice | Qué la contradice | Corrección |
| --- | --- | --- | --- |
| Párrafo 5, D16 | «El turno ya no les dedica tiempo» | Una persona revisa las 600, a 4 minutos | `=B3*4/60*B2*B1`, 19 200 |
| Párrafo 6, B17 y C17 | «Esa plata se pierde. Por eso figura en las otras dos opciones» | Ya está paga y ninguna opción la devuelve | 0 en las tres |
| Párrafo 7 | «Vamos a perder 7200» | Es un promedio: puede no haber ningún incidente, y uno solo puede costar 20 000 | Un rango y su origen. No cambia ninguna celda |
| Párrafo 8, B10 | «Está comprobado: figura en la ficha técnica» | Solo lo dice quien vende, sin contar cómo lo midió | Decir quién lo dice, pedir una prueba y calcular también con `=B5` |
| Párrafo 9, D20 | «Además, nos evita perder 3600» | D19 ya bajó de 7200 a 3600: esos 3600 están contados | 0 |
| Párrafo 12, D18 | «No hay ningún otro costo» | Dejarlo lleva 50 horas | `=50*B2`, 1000 |

Los números de celda pueden variar si armaste la hoja de otra manera. Lo que importa es la frase y el dato que la contradice.

**Parecen flojos y se sostienen:**

- **Párrafo 4.** Sumarles un 25 % a las horas de preparación parece inflarlas, pero sale de los trabajos anteriores y se aplicó a las dos opciones que se preparan.
- **Párrafo 10.** Son 600 de 800, todos los meses. Las horas cuestan, pero no salen de esa plata.
- **Párrafo 11.** Con precio fijo, el proveedor no cobra más por cerrar más.
- **Párrafo 13.** Hay medida de antes, fecha, cantidad de alertas igualada y un resultado que hace dejar de pagar. Cuenta también las horas de revisar, así que la falla del párrafo 5 se habría visto, pero seis meses después de contratar.
- **Párrafo 3.** Trae una opción que no compra nada. Es la que termina ganando.

**Si anotaste otra cosa,** buscá qué dato de la ficha la contradice. Si no hay ninguno, puede ser una buena pregunta para Sistemas, pero no una falla de este pedido.

## 3. La hoja corregida

| Corrección | Seguir igual | Ajustar las reglas | Agente | Gana |
| --- | --- | --- | --- | --- |
| Ninguna | 61 200 | 51 840 | 23 200 | Agente, por 28 640 |
| Solo la prueba ya pagada | 55 200 | 45 840 | 23 200 | Agente, por 22 640 |
| Solo la revisión | 61 200 | 51 840 | 42 400 | Agente, por 9440 |
| Solo el beneficio repetido | 61 200 | 51 840 | 26 800 | Agente, por 25 040 |
| Solo la salida | 61 200 | 51 840 | 24 200 | Agente, por 27 640 |
| **Las cuatro** | **55 200** | **45 840** | **47 000** | **Ajustar las reglas, por 1160** |

**Ninguna alcanza sola.** Las cuatro juntas mueven la distancia 6000 + 19 200 + 3600 + 1000 = 29 800, y la ventaja era de 28 640. Por eso, quien corrige una y pregunta «¿cambia algo?» recibe cuatro veces un no, y termina aprobando el pedido.

**No hacen falta las cuatro.** Sin corregir la salida, ajustar las reglas gana igual, por 160. Si dejás sin corregir cualquiera de las otras tres, gana el agente: por 4840 sin la de la prueba, por 18 040 sin la de la revisión y por 2440 sin la del beneficio repetido. La prueba ya pagada, que no debería importar, estaba sosteniendo la recomendación.

**Por otro camino:**

| | Una sola vez | Cada mes | 24 meses más lo de una vez |
| --- | --- | --- | --- |
| Seguir igual | 0 | 2000 + 300 = 2300 | 55 200 |
| Ajustar las reglas | 1200 | 1500 + 60 + 300 = 1860 | 45 840 |
| Agente | 1600 + 1000 = 2600 | 600 + 300 + 800 + 150 = 1850 | 47 000 |

Los incidentes son 3 % de 10 000, 300 por mes, y 150 con la mitad de probabilidad.

**Lo ya gastado.** Con 6000 en las tres quedan 61 200, 51 840 y 53 000: la distancia sigue en 1160.

**Si la frase del proveedor no se cumple,** el agente sube a 50 600 y ajustar las reglas gana por 4760. En los dos casos gana lo mismo. Esa falla cambia el número y agrega una duda, pero no la decisión de hoy.

**El párrafo 7, reescrito.** Una versión posible:

> Sin el agente, los incidentes de los próximos dos años costarían 7200 en promedio; según cada cuánto ocurran, el promedio va de 2400 a 12 000. Hay un 48 % de probabilidad de no perder nada en los 24 meses, y un solo incidente puede costar 20 000: 7200 no es lo que va a pasar, y la estimación sale de solo dos incidentes en cinco años.

2400 sale de 1 % por 24 por 10 000, y 12 000, de 5 %. El 48 % sale de 0,97 elevado a 24; con 1 % sería 79 % y con 5 %, 29 %.

**Para Sistemas.** Una versión posible:

> Cambian el número y la decisión. El agente pasa de 23 200 a 47 000 porque hay que revisar lo que hace, irse lleva horas y un beneficio estaba dos veces. La prueba del año pasado no va en ninguna opción, y así ajustar las reglas queda en 45 840 y es la más barata, aunque por poco.

## 4. El sorteo

Con el sorteo 7:

| Qué cambia | Ajustar las reglas | Agente | Gana |
| --- | --- | --- | --- |
| Precio, 540 | 45 840 | 45 560 | Agente, por 280 |
| Mantenimiento, 12 horas | 45 840 | 45 560 | Agente, por 280 |
| Probabilidad, 1 % | 41 040 | 44 600 | Ajustar las reglas, por 3560 |
| Los tres | 41 040 | 41 720 | Ajustar las reglas, por 680 |

Con otro sorteo, tus totales los revisa el programa. El sentido es siempre el mismo:

- **El precio y las horas** mueven solo el total del agente. Si bajan, el agente mejora.
- **La probabilidad mueve los dos totales.** Si sube, las dos opciones cuestan más, pero ajustar las reglas sube el doble: 2400 por cada punto, contra 1200. Por eso, con más incidentes el agente se acerca o gana, y con menos, se aleja.

En el sorteo 7, dos cambios favorecen al agente, y los tres juntos no. No se cuentan votos: se suma cuánto mueve cada uno. El precio y las horas acortan la distancia 1440 cada uno; la probabilidad la alarga 2400.

**Los empates:**

| Dato | Empatan en | Gana el agente si |
| --- | --- | --- |
| Precio por mes | 551,67 | cuesta 551 o menos |
| Mantenimiento por mes | 12,58 horas | pide 12,5 horas o menos |
| Probabilidad por mes | 3,97 % | es del 4 % o más |

Salen de repartir la ventaja, 1160: entre 24 meses son 48,33 de precio; entre 480, que es lo que cuesta una hora por mes durante 24 meses, 2,42 horas; entre 1200, 0,97 puntos.

**Qué averiguar primero.** La probabilidad de un incidente: va de 1 a 5 % y el empate está adentro. El precio está escrito en la oferta y las horas no están en duda. Junto con eso, conviene pedirle al proveedor cómo midió la mitad: si no se cumple, el agente no gana con ninguna probabilidad.

## 5. La defensa contra el rescate

**Conviene renovar la defensa completa por un año.**

| Para el año que viene | Precio | Pérdida promedio | Total promedio | Probabilidad de cerrar |
| --- | --- | --- | --- | --- |
| Defensa completa | 1800 | 5 % de 30 000 = 1500 | 3300 | 5 % |
| Versión reducida | 900 | 10 % de 30 000 = 3000 | 3900 | 10 % |
| Ninguna | 0 | 20 % de 30 000 = 6000 | 6000 | 20 %, entre 10 y 30 |

**Lo cierto de la nota.** Se pagaron 5400 y en esos tres años no hubo un incidente. También es cierto que cortarla deja de gastar 1800.

**Lo que no se sostiene:**

- «Eso ya prueba que el riesgo era mucho menor». Sin la defensa, tres años sin incidentes tenían una probabilidad de 0,8 por 0,8 por 0,8: 51 %. Con la defensa, de 0,95 elevado a 3: 86 %. Tres años tranquilos entran bien en las dos historias. Además, la empresa siempre tuvo la defensa: esos años no muestran qué pasa sin ella.
- «Son 5400 tirados». Pagar por bajar una probabilidad no se juzga solo por cómo salió. Y, tirados o no, no vuelven: no dicen nada sobre el año que viene.
- «Ganamos 1800 por año». Se ahorran 1800 y la pérdida promedio sube 4500. En promedio se pierden 2700 más.
- «El año que viene no va a ser distinto». Lo más probable es que no pase nada, incluso sin la defensa. Pero nadie puede asegurarlo.

**Desde qué valor.** Mirando solo el promedio, cortarla convendría si la probabilidad sin defensa fuera menor que 11 %: 11 % de 30 000 son 3300. El rango va de 10 a 30 %, así que el límite está adentro, cerca de una punta.

**No alcanza con el promedio.** Un incidente cuesta más de lo que esta empresa puede pagar. Aun con 10 %, cortarla ahorraría 300 en promedio y duplicaría la probabilidad de cerrar, de 5 a 10 %. Renovar se sostiene en todo el rango para una empresa que quiere seguir abierta. Si alguien prefiere otra opción, tiene que decir que acepta ese riesgo y quién lo decide.

Se renueva por un año. Antes de la próxima renovación conviene buscar más datos sobre empresas parecidas: 8 de 40 y 2 de 40 son pocos casos, y quienes pagan una defensa pueden ser distintas en otras cosas.
