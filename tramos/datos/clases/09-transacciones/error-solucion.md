# Solución: la guía para los programas del taller

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. El error deshace una instrucción, no la transacción.** El primer `UPDATE` sigue hecho y la transacción sigue abierta. Si el programa «sigue con otra cosa» y más adelante hace `COMMIT`, guarda la mitad. **Evidencia:** en la parte 3, después del error, el `SELECT` muestra 14 en el galpón. **Prueba mínima:** `BEGIN`, los dos `UPDATE` de 6 y `COMMIT` en la consola, y después `python3 taller.py ver`: 14 y 10, y no 20 y 10. **Qué hacía falta:** preguntar qué deshizo el error y qué quedó pendiente.

**5. Cero filas no es un error.** La base cumplió el pedido: cambió todas las filas que coincidían, que eran ninguna. **Evidencia:** en la parte 4, con `plasa` no aparece ningún error de la base y se pierden 4 gubias. **Prueba mínima:** en la consola, `UPDATE sedes SET gubias = gubias + 4 WHERE sede = 'plasa';` no muestra ningún mensaje. **Qué hacía falta:** mirar además cuántas filas cambió cada instrucción.

**8. La misma suma aparece en más de un caso.** Da 30 si el traslado se hizo, si se deshizo y si nunca empezó. **Evidencia:** en la parte 2, el corte con `BEGIN` deja 20 y 10, que suman 30, y no se movió nada. **Prueba mínima:** `python3 trabajo/mover.py galpon plaza 6` con el programa corregido, y `ver`: suma 30 y ningún traslado. **Qué hacía falta:** preguntar qué otras situaciones dan el mismo número. Para saber si se hizo, hay que mirar cada sede.

## Las correctas que se les parecen

- **1 y 2** forman un par y son las dos correctas. En la parte 2, el mismo corte dejó 16 y 10 sin `BEGIN`, y 20 y 10 con `BEGIN`.
- **4** es correcta y se parece a la 3: las dos dicen qué deshace un error. La 4 habla de las filas de **una** instrucción, y esa sí se deshace entera por defecto. La 3 habla de otra instrucción, que había terminado bien.
- **6 y 7** salen de la parte 3: el error de abrir dos veces, y el 14 que veía la consola mientras `ver` mostraba 20.
- **9** es correcta y se parece a la 3. PostgreSQL deja la transacción abortada; SQLite, no. Lo dice el §3.4 de su documentación. El laboratorio no lo prueba, porque no tiene PostgreSQL.

Los atajos no sirven acá: el par 1 y 2 es de dos correctas, la 5 y la 8 no tienen pareja, y las equivocadas no son las más largas ni las más cortas.
