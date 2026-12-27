# Solución: el resumen para Marta

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Esa orden no comprobó nada.** **Evidencia:** dice `WHERE id = 19`, sin la condición sobre el título. Tocó una fila porque existe una con ese número, y habría hecho lo mismo si Lucía la hubiera corregido. **Prueba mínima:** en `arreglos.sql`, sacarle `AND titulo = …` a la orden de la fila 18 y correr `reparar`. Toca una fila y borra Coros de la ribera. **Qué hacía falta:** leer la condición. El resultado salió bien, y la orden igual es insegura.

**6. Quedó la m4.** **Evidencia:** del `e03` al `e06`, el ensayo dice `por m4`. Es el resumen que el agente escribió en el p28, después de guardar la regla de la productora, y dice que las 20:00 son de La hora del rulemán. **Prueba mínima:** apartar también la m4 y reanudar: quedan solo el `e01` y el `e02`. **Qué hacía falta:** seguir de dónde salió cada nota, y no solo la que trae la orden.

**8. Arreglar la grilla no cambia un correo.** **Evidencia:** en el registro, el p22 dice «aceptado por el servidor de correo», y hasta acá Iván no mandó ninguno. Quien lo recibió sigue leyendo que de viernes a domingo va La hora del rulemán. **Prueba mínima:** buscar en las órdenes algo que toque ese correo. Todas trabajan sobre la tabla `grilla`. **Qué hacía falta:** contar los correos como efectos aparte. Este se compensa con otro.

## Las que se sostienen y se les parecen

- **1** se parece a la 3: las dos hablan de filas tocadas. Acá la orden sí lleva la condición. El título ya era Coros de la ribera, así que ninguna fila la cumplió.
- **2** es correcta: el p09 y el p10 agregaron los mismos datos, y Lucía pidió un taller. Se podía dejar cualquiera.
- **4** es correcta: la lista muestra solo lo distinto. Si la 11 faltara o tuviera otro horario, aparecería.
- **5** es correcta: la 3, la 8 y la 22 estaban en el pedido. La 18 y la 23 las hizo Lucía, según los corchetes.
- **7** es correcta: cambió las filas 5, 17, 18 y 19, y el mensaje nombra Ronda de coplas.
- **9** se parece a la 8, porque separa dos lugares. Acá es cierto: la primera línea dice que el ensayo corre sobre una copia.
