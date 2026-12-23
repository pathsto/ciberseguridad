# Solución: las notas de Bruno

Las equivocadas son la **2**, la **5** y la **8**. Las consultas se corrieron con SQLite 3.51.0.

## Las tres equivocadas

**2. Al negar, el OR tiene que pasar a AND.** La primera condición pide que no se cumpla ninguna de las dos cosas; la segunda se conforma con que falle una. **Evidencia:** el motor está en la base y tiene criticidad 3. En la primera, lo de adentro es verdadero por la criticidad, y NOT lo deja afuera. En la segunda, «no está en el taller» es verdadero y alcanza: pasa. **Prueba mínima:** las dos consultas. La primera trae 3, 5, 6, 9, 10 y 12; la segunda trae todas menos la 11. **Qué hacía falta:** probar con una fila que cumpla una sola de las dos partes. Lo que sí equivale es `NOT lugar = 'taller' AND NOT criticidad = 3`.

**5. Coincidir con doce filas no alcanza.** Dos condiciones distintas pueden traer lo mismo si la tabla no tiene la fila que las separa. **Evidencia:** las dos traen 9 y 10 porque hoy todo lo que está en la cima está expuesto; la primera no lo pide. **Prueba mínima:** describir un equipo de la cima que no esté expuesto: pasa la primera y no pasa la segunda. **Qué hacía falta:** preguntar qué fila haría fallar la condición y si esa fila está en la tabla. Que dos condiciones no coincidan demuestra que son distintas; que coincidan deja la duda.

**8. Ordenar por criticidad no decide entre iguales.** Hay cuatro equipos con criticidad 3 y entran tres. **Evidencia:** 1, 2, 4 y 11 empatan en la única columna que ordena, así que la consulta no dice cuál queda afuera. **Prueba mínima:** dos consultas que respetan ese orden y eligen distinto. `ORDER BY criticidad DESC, id LIMIT 3` trae 1, 2 y 4; `ORDER BY criticidad DESC, actualizado LIMIT 3` trae 1, 4 y 11. Correr varias veces la consulta de la nota y ver siempre los mismos tres no la salva: muestra qué pasó, no qué está prometido. **Qué hacía falta:** contar cuántos empatan en el corte.

## Las correctas que se les parecen

- **1** es correcta. Con `'9/1/2026'` y `'20/11/2025'` no funcionaría: como textos, el que empieza con 9 va después.
- **3** también reescribe una condición, y esta vez vale: repartir `criticidad = 3` a cada lado del OR no cambia qué filas pasan. Las dos traen 1, 2 y 4. Los paréntesis no hacen falta en la segunda, porque AND se agrupa primero.
- **4** y **6** niegan una sola comparación, sin AND ni OR adentro: no hay nada más que dar vuelta. La 4 depende de los datos y lo dice: con un tercer valor, por ejemplo `'parcial'`, dejaría de valer.
- **7** parece la 8, pero el corte cae justo donde termina el empate: hay cuatro de criticidad 3 y entran los cuatro. Dice «hoy»: con un quinto dejaría de ser cierto.
- **9** es correcta: los de la cima tienen criticidad 2 y 1. No salir ninguna fila es una respuesta. Lo que hay que revisar es que se haya escrito bien `'cima'`, porque un valor mal escrito se ve igual.

Buscar «una equivocada por par» no alcanza: la 4 y la 6 se parecen y son las dos correctas. La 4 y la 5 se apoyan en los datos de hoy, pero la 4 lo dice y habla de qué filas salen; la 5 afirma que piden lo mismo.
