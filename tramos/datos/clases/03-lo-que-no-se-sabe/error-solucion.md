# Solución: la nota que quedó sobre los accesos

Las equivocadas son la **3**, la **5** y la **8**. Las pruebas se corrieron en `trabajo/accesos.db`.

## Las tres equivocadas

**3. Negar no trae lo desconocido.** **Prueba mínima:** `SELECT id FROM accesos WHERE NOT (aprobo = 'Vera');` trae 6 filas, no 10. En las filas 3, 7, 10 y 13, `aprobo = 'Vera'` da desconocido, y `NOT` desconocido sigue desconocido. **Qué hacía falta:** contar las filas en lugar de restar 15 − 5. La resta vale con dos respuestas posibles, y acá hay tres.

**5. Un falso decide el `AND`.** **Prueba mínima:**

```text
sqlite> SELECT id, lugar = 'incubadora' AND aprobo = 'Vera' AS resultado FROM accesos WHERE aprobo IS NULL;
id  resultado
--  ---------
3   -null-
7   -null-
10  0
13  0
```

Las filas 10 y 13 son de la oficina y del jardín. La primera parte es falsa, y con eso alcanza: da falso. **Qué hacía falta:** mirar la otra columna antes de decir que el dato que falta manda. Es fácil que pase inadvertido, porque ninguna de las cuatro filas sale en el resultado.

**8. No figurar no es no haber aprobado.** **Prueba mínima:** `SELECT id FROM accesos WHERE aprobo IS NULL;` trae 4 filas. Cualquiera de ellas la pudo aprobar Ramiro o Delfina. Lo que sostienen los datos es que no figuran en las 11 filas donde se anotó quién aprobó. **Qué hacía falta:** recordar qué se sacó de la lista para que la consulta funcionara.

## Las correctas que se les parecen

- **1** es correcta: cada consulta da esa cantidad y la suma coincide con el total.
- **2** es correcta y se parece a la 8: las dos sacan algo de una consulta. La 2 dice lo que **no** se puede concluir. `aprobo = NULL` da vacío con cualquier tabla.
- **4** es correcta: sin los paréntesis aparecen también la 10, de la oficina, y la 13, del jardín.
- **6** es correcta: con las otras diez filas el resultado es desconocido en lugar de falso, y ninguna de las dos cosas sale.
- **7** es correcta: `aprobo <> NULL` es siempre desconocido, así que el `AND` nunca llega a verdadero.
- **9** es correcta y se parece a la 8: las dos hablan de las 4 dudosas. La 9 deja abierto de quién son. Las 5 filas de Vera ya están anotadas, y las dudosas solo pueden sumarle.

La **8** es la que más conviene recordar. Es la única que viene de una consulta que está bien.
