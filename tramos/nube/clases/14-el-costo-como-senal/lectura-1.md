# Raro, ¿contra qué? (8 min)

En la nube se paga por lo que se usa. Cada máquina prendida, cada archivo guardado y cada pedido a un modelo dejan un renglón de gasto. El proveedor arma esa lista para cobrar. También sirve para otra cosa: si aparece algo que nadie esperaba, **algo cambió**.

La FinOps Foundation, que reúne a quienes administran el gasto en la nube, llama **anomalía** (*anomaly*) a un gasto distinto de lo habitual o de lo esperado. Casi siempre, más alto. La definición no dice nada de ataques. Un gasto raro puede ser un error, un trabajo nuevo que nadie contó o alguien que usa lo que no es suyo.

En esta clase, un gasto raro es **una pregunta**. La respuesta sale de otro lado.

## Lo habitual, en un número

Para decir «se salió» hace falta decir de qué. Acá usamos la **mediana** (*median*) de los siete días anteriores: se ordenan los siete gastos de menor a mayor y se toma el del medio, el cuarto.

**Caso ficticio.** Una fábrica de barriletes tiene unas máquinas en la nube. Los precios de toda la clase son inventados y van en **créditos**. Esto gastaron en siete días:

> 12, 11, 12, 35, 12, 13, 11

Hoy gastaron 19. ¿Es raro?

1. **Ordenar:** 11, 11, 12, **12**, 12, 13, 35.
2. **Tomar el cuarto:** la mediana es 12.
3. **Elegir un margen.** Ningún día es igual a otro. Acá avisamos si pasa a la mediana **por más de 6 créditos**.
4. **Comparar:** 12 + 6 = 18. Hoy fueron 19. **Avisa.**

¿Y con el promedio? Los siete suman 106, y dividido 7 da un poco más de 15. Con el mismo margen, el tope sería 21 y los 19 de hoy pasarían callados. El día de 35 empujó el promedio hacia arriba. A la mediana no la movió: un solo día raro no cambia quién queda en el medio.

## El margen es una decisión

- **Muy chico:** avisa todos los días, y al mes nadie lo lee.
- **Muy grande:** avisa tarde o nunca.

Seis créditos sirve para los números de esta clase, donde un servicio tranquilo se mueve dos o tres. No es una regla general. Para elegir el tuyo, mirá cuánto se mueve un gasto en semanas en las que no pasó nada.

## El aviso se acostumbra

Ahora la parte que más engaña. La fábrica prende una máquina más, y desde el lunes gasta 24 por día en vez de 12. Nadie la apaga.

| Día | Gasto | Los siete anteriores tienen | Mediana | ¿Avisa? |
| --- | --- | --- | --- | --- |
| Lunes | 24 | 7 días de 12 | 12 | Sí |
| Martes | 24 | 6 de 12 y 1 de 24 | 12 | Sí |
| Miércoles | 24 | 5 de 12 y 2 de 24 | 12 | Sí |
| Jueves | 24 | 4 de 12 y 3 de 24 | 12 | Sí |
| Viernes | 24 | 3 de 12 y 4 de 24 | **24** | **No** |

El viernes el aviso se calla. No se arregló nada: la máquina sigue prendida. Los días altos ya son mayoría en la semana de referencia, y **lo raro pasó a ser lo habitual**. Por eso un aviso no se cierra cuando deja de sonar. Se cierra cuando alguien sabe qué fue.

Antes del chequeo, tapá la tabla y explicá en voz alta por qué se calla justo el quinto día.

> **Fuentes:** qué es una anomalía y que se compara el uso actual con el pasado, adaptado de «Definition» en [Anomaly Management](https://www.finops.org/framework/capabilities/anomaly-management/), de la FinOps Foundation, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. La mediana de siete días, el margen fijo y los números son una regla simple, elegida para esta clase. La fábrica es inventada.
