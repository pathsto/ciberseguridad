# Solución: el informe para Damián

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. Toma un hueco por un «no pasó».** **Evidencia:** en la salida `agente`, C-7 termina en `sin_filas_con_huecos`, y `bar-1` perdió los registros de 1:30 a 2:10, hora local. **Prueba mínima:** leer el final, no solo el cero. **Qué hacía falta:** preguntarse si la fuente estaba completa. Se puede escribir que no figura ningún ingreso y que hay cuarenta minutos que no se pueden mirar.

**6. Supone que la lista nunca va a fallar.** **Evidencia:** en la primera corrida de `limites`, con la lista sin completar, «borrar ingresos» dice PASA en «solo autorizar» y «frena» en «solo lectura». **Prueba mínima:** comparar esas dos celdas. **Qué hacía falta:** pensar qué pasa cuando un límite tiene un error. La primera frase es cierta con la lista completa; la segunda no sale de ahí.

**8. Contesta otra pregunta.** **Evidencia:** la frase de C-2 dice «desde 2026-12-18T20:00:00Z hasta 2026-12-18T22:00:00Z», que en las termas es de 17:00 a 19:00. En la tabla están la 9 y la 13, a las 20:10 y a las 21:20. **Prueba mínima:** pasar a UTC las horas de la pregunta y compararlas con la frase. **Qué hacía falta:** notar que «sin error» y «fuente completa» no dicen nada del período.

## Las correctas que se les parecen

- **1** es correcta: en la salida, la 4 aparece dos veces, y `reservas` tiene dos filas en `equipos`.
- **3** es correcta: son la 5, la 10, la 14 y la 19, y la 5 y la 14 son de `bar`.
- **4** es correcta: «escribir en otro archivo» dice PASA en la columna «solo lectura».
- **5** es correcta. También es un cero, como la 2 y la 8. Se diferencia en dos cosas: el período está bien pasado a UTC y la fuente está completa. Además dice «no figura», que es lo que la búsqueda muestra.
- **7** es correcta: son la 8 y la 17.
- **9** es correcta: 137 menos 100. El programa pidió 101 filas y el SQL le entregó cien.
