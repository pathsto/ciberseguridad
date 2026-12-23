# Solución: el informe del 18 de noviembre

Las equivocadas son la **2**, la **4** y la **6**.

## Las tres equivocadas

**2. Queda dudoso, pero por otro motivo.** **Evidencia:** los cinco fallos, de `ingresos.log:98` a `ingresos.log:102`, tienen `repite` en `NULL`. Lo que pasa es que `ingresos.log:102` tiene la misma hora que el ingreso, 12:24:10, y no se sabe cuál fue primero. **Prueba mínima:** `python3 taller.py mostrar --base bordes`, y mirar la columna `repite` de esas filas. Tienen que estar todas en `NULL`. **Qué hacía falta:** no quedarse con que el veredicto está bien. El motivo dice qué averiguar: por una línea repetida se pregunta por el envío de los registros; por un empate, por una hora más precisa.

**4. Las señales mostraban lo contrario.** **Evidencia:** a las 15:10, la última señal de `bibliobus` era la de las 13:00, y todos los demás equipos ya habían mandado la de las 15:00. Faltaban dos señales. El fallo que completa el caso, `ingresos.log:128`, llegó a las 15:40:05. **Prueba mínima:** correr `senales.sql` con `--corte 2026-11-18T15:10:00Z` y comparar los equipos. **Qué hacía falta:** la primera mitad de la frase es cierta, y arrastra a la segunda. Hay que comprobar cada una.

**6. Uno de los cuatro no está.** **Evidencia:** la secuencia de Irene Paz que termina a las 12:00:00 tiene sus cinco fallos en la hora 11 y su ingreso en la 12, así que ninguna de las dos horas junta todo. En la agrupación hay una fila de Irene Paz, pero es de la hora 19. **Prueba mínima:** correr `por-hora.sql` sobre `bordes` y buscar a Irene Paz en las horas 11 y 12. No tiene que salir. **Qué hacía falta:** comparar identidad **y** hora. Que el nombre esté en las dos listas no quiere decir que sea el mismo caso.

## Las que se sostienen y se les parecen

- **1.** `ingresos.log:87` es de las 11:50:00: 600 segundos justos. El borde entra.
- **3** se parece a la 2 y está bien. `ingresos.log:145` repite a `ingresos.log:144`. Sin esa línea quedan cinco fallos seguros, y alcanza. Dos de ellos, `ingresos.log:140` y `ingresos.log:141`, tienen la misma hora entre sí, pero son dos hechos en equipos distintos, los dos anteriores al ingreso.
- **5.** Entró a las 16:05:00 y falló de las 16:20:10 a las 16:22:10. La regla mira hacia atrás desde el ingreso y no encuentra fallos.
- **7.** Con 1800 aparece `base.log:33`. Los cuatro de antes siguen: si se alarga la ventana, los fallos que ya estaban adentro no se van.
- **8.** Dice `motivo=clave-vencida` y `vencio=2026-11-18T21:00:00Z`, una hora antes de la copia.
- **9.** Los registros guardan una cuenta y un equipo. Si fue Rocío Vera u otra persona hay que averiguarlo de otra manera.
