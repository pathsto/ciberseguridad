# Solución: la nota sobre la regla de las recetas

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. Sin actor, la regla calla.** **Evidencia:** `b.actor NOT IN ('limpieza', 'copias')`. Es lo mismo que decir «distinto de `limpieza` y distinto de `copias`». Con `NULL`, las dos comparaciones dan desconocido, y `WHERE` descarta la fila. **Prueba mínima:** el borrado de P1 con el actor vacío. Sale una lista vacía. **Qué hacía falta:** notar que es la misma falla de `NOT actor = 'copias'`, escrita de otra manera. Se corrige con `(b.actor IS NULL OR b.actor NOT IN ('limpieza', 'copias'))`. La frase suena bien porque en castellano lo es: vacío no es ninguna de esas dos cuentas. SQL contesta otra pregunta.

**5. Sale una sola vez.** **Evidencia:** `EXISTS` pregunta si hay alguna fila, no cuántas. **Prueba mínima:** P1 con un segundo cambio de permisos a las 10:02:00. Sale un renglón. **Qué hacía falta:** distinguirlo de un `JOIN`, que sí daría dos.

**8. Ninguna prueba falla.** **Evidencia:** la tabla. Con 600, lo que cambia son los borrados de entre 301 y 600 segundos después, y ninguna prueba está ahí: P1 es a los 240 y P2, a los 900. **Prueba mínima:** cambiar el número y correr las seis: pasan todas. **Qué hacía falta:** mirar dónde caen los casos y no solo cuántos son. Con un borrado a las 10:05:01 que no tiene que avisar, el cambio se descubre.

## Las que se sostienen y se les parecen

- **1** y **2**: `BETWEEN 1 AND 300` incluye el 1 y el 300, y deja afuera el 0. Que sea 1 y no 0 es una decisión; la nota la cuenta bien.
- **4**: `b.repite IS NULL` descarta la segunda línea. No tiene que ver con cuántos cambios de permisos hubo, que es lo de la 5.
- **6**: P3 cambia solo el equipo, así que sin esa condición avisa y la prueba falla.
- **7**: P1 es a los 240 segundos. Con 120 la regla calla, y P1 esperaba un aviso. Las mismas seis pruebas vigilan el plazo de un lado y no del otro: esa es la diferencia con la 8.
- **9**: seis eventos elegidos a mano muestran qué hace la regla con ellos. Cuántos parecidos hay en una semana se mide con los registros de esa semana.
