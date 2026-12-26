# Solución: el informe sobre el horno

Las equivocadas son la **3**, la **5** y la **7**. La propuesta vuelve.

## Las tres equivocadas

**3. Recibe `persona` y no la usa.** **Evidencia:** la línea que entra dice `WHERE id = ?`, con `(numero,)`. El nombre quedó en la primera línea de la función y en ningún otro lado. **Prueba mínima:** con el turno 1 de Ema, llamar a `cancelar(base, 1, "Iris")` y mirar `turnos(base)`: queda vacío. **Qué hacía falta:** seguir el dato hasta donde se usa. Que una función pida algo no quiere decir que lo mire.

**5. No prueba lo mismo.** En las dos hay un `cancelar` que no tiene que borrar nada, y por eso se parecen. **Evidencia:** en la nueva, las dos llamadas son de Ema; en la que se fue, llama Iris. La segunda vez no hay turno que borrar, sea de quien sea. **Prueba mínima:** correr `test_cancelar_dos_veces` con la propuesta: pasa, aunque Iris pueda borrar el turno de Ema. **Qué hacía falta:** preguntar qué falla dejaría pasar cada prueba, no cuántas hay.

**7. No había ningún error: no pasaba nada.** Un `DELETE` que no encuentra filas termina bien y borra cero. **Evidencia:** `test_cancelar_ajeno`, que estaba antes, llama a `cancelar` como Iris sin esperar un error, y después comprueba que el turno siga. **Prueba mínima:** con el código de antes, llamar a `cancelar(base, 1, "Iris")`: termina sin error y `turnos(base)` devuelve `[(1, "Ema")]`. **Qué hacía falta:** leer las líneas que salen como una descripción de lo que había.

## Las correctas que se les parecen

- **4** es la otra cara de la 3: `rowcount` da 1, porque el turno existe, y devuelve `True`.
- **6** se separa de la 5: la prueba que se fue sí mira quién llama. Con la propuesta, `turnos` da `[]` y la comparación falla.
- **2** es correcta. Esa prueba cambió por un buen motivo, en el mismo parche en el que otra se fue por uno malo.
- **1** es cierta y no alcanza para aceptar.
- **8** es correcta: con esa condición, un turno ajeno da cero filas y `False`. Además, hay que volver a poner la prueba.
- **9** es correcta por la clave primaria. Borra a lo sumo uno; el problema es de quién.

Los atajos no sirven: la 3 y la 4 forman un par con un error, pero la 7 no tiene pareja, y las equivocadas no son ni las más largas ni las más cortas.

> **Fuente:** el caso y el código son propios; se corrieron en la prueba del laboratorio.
