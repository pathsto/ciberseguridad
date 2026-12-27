# Solución: el informe sobre cuatro archivos

Las equivocadas son la **4**, la **6** y la **7**.

## Las tres equivocadas

**4. Lo que cambió a esa hora son los metadatos.** **Evidencia:** la fecha de contenido de `sorteo.txt` es del 12 de agosto de 2026. La de las 23:15:02 es la de metadatos. **Prueba mínima:** en un archivo propio, cambiar los permisos y mirarlo con `stat`: se mueve `Change` y no `Modify`. **Qué hacía falta:** no leer `Change` como «cambió el texto». Es posible que alguien haya cambiado el texto y después haya vuelto a poner la fecha con `touch -m`. Pero estas fechas no lo muestran, y el informe lo da por hecho.

**6. Pudo haber lecturas sin anotar.** **Evidencia:** el acceso de `notas.txt`, 21:05, ya era posterior a su último cambio, 21:00, y el disco se miró menos de un día después. En esas quince horas, `relatime` no anota una lectura nueva. **Prueba mínima:** leer dos veces un archivo propio, con unos segundos en el medio, y mirar que la segunda no mueve la fecha. **Qué hacía falta:** separar «no quedó anotada» de «no pasó».

**7. Coincidir no es confirmar.** **Evidencia:** las cuatro las puso el mismo reloj, que nadie comprobó. Y aunque esté bien, un archivo más viejo copiado con `cp` deja las mismas cuatro fechas. **Prueba mínima:** copiar con `cp` un archivo viejo y mirar la copia: las cuatro son de ese momento, y el texto es de antes. **Qué hacía falta:** buscar otra historia que dejara lo mismo, y una fuente de otro equipo.

## Las que se sostienen y se les parecen

- **1** es correcta: dice «según el disco» y «el que hay hoy». No dice que el reloj esté bien.
- **2** es correcta: el `.tar` conserva la de contenido, y las otras tres son del momento en que se sacó. Dice que alcanza, no que haya pasado.
- **3** es correcta: `cp` sin opciones pone un contenido nuevo.
- **5** se parece a la 4: habla de la misma hora. Pero nombra dos acciones que mueven los metadatos y dejan quietas a las otras tres.
- **8** es correcta, y es la que refuta a la 7.
- **9** es correcta: ninguna de las cuatro fechas guarda quién fue.
