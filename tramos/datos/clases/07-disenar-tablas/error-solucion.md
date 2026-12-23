# Solución: las notas de quien partió la planilla

Las equivocadas son la **2**, la **4** y la **8**. Las pruebas se corrieron en SQLite 3.51.0.

## Las tres equivocadas

**2. Las mismas filas no prueban el diseño.** Prueban que con los datos de hoy no se perdió ni se agregó nada. **Evidencia:** en la planilla, cada socio repite siempre su tarea. Con `tarea` guardada en `socios`, y sin la tabla `tareas`, también salen las 12 filas, y la regla 4 dice que la tarea puede cambiar de una recorrida a otra. **Prueba mínima:** corré `check.sh` con ese diseño. El primer control da bien; el segundo se detiene en `UNIQUE constraint failed: socios.socio`, porque la misma persona aparece con dos tareas. **Qué hacía falta:** separar «no se perdió nada» de «cada dato está donde dicen las reglas».

**4. `socio` solo no alcanza.** La tarea depende de la recorrida y del socio. **Evidencia:** la clave de `tareas` tiene dos columnas. Uniendo por una, cada cosa que alguien trae encuentra la tarea de todas sus recorridas. **Prueba mínima:**

```sql
SELECT count(*) FROM traen JOIN tareas ON tareas.socio = traen.socio;
```

Da 24, y tenían que ser 12. Con `ON tareas.recorrida = traen.recorrida AND tareas.socio = traen.socio` da 12. **Qué hacía falta:** preguntar si lo que comparten es la clave entera de una de las dos, no si la columna está en las dos.

**8. Un valor repetido no es un dato repetido.** Las tres filas de la 12 dicen tres cosas: que llevó telescopio a la R1, que llevó trípode a la R1 y que llevó telescopio a la R2. **Evidencia:** las tres columnas forman la clave, así que ninguna depende de otra. **Prueba mínima:** `SELECT * FROM traen WHERE socio = 12;` muestra tres filas distintas. Si borrás cualquiera, deja de saberse algo que ninguna otra tabla dice. Si la 12 cambia de teléfono, no hay que tocar ninguna. **Qué hacía falta:** la pregunta de la lectura 2: ¿hay algo que, si cambia, haya que corregirlo en dos lugares?

## Las correctas que se les parecen

- **1 y 6** hablan del contacto y las dos son correctas. La 1 dice dónde va y la 6, qué se gana: borrar recorridas no toca `sitios`.
- **3** se parece a la 8. En las dos hay una clave de varias columnas con valores que se repiten, y en ninguna sobra nada. Una clave compuesta no es un defecto.
- **5** es correcta y se comprueba con los datos: la 12 y la 33 se llaman Nadia. Dos filas alcanzan para descartar una clave.
- **7** es correcta y es la contracara de la 4. Si esa unión floja estuviera en `unida`, con la recorrida tomada siempre de `traen`, las dos consultas saldrían vacías y solo la cuenta, 12 contra 24, mostraría el problema.
- **9** es correcta y usa bien lo que la 2 usa mal: los datos de hoy no alcanzan y decide la regla.
