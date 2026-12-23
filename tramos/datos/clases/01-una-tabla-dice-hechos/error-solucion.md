# Solución: las notas sobre las cosechas

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. La clave larga rechaza menos.** Dos filas que coinciden en colmena, fecha y kilos también coinciden en colmena y fecha, así que todo lo que rechaza la larga lo rechaza la corta. Al revés no pasa. **Evidencia:** la primera regla, una cosecha por colmena y por día. **Prueba mínima:** cargar `7, 'C3', '2026-01-24', 'Rosa', 5`. La regla no lo permite, porque la C3 ya tiene una cosecha ese día. (colmena, fecha) lo rechaza; (colmena, fecha, kilos) lo deja entrar, porque 5 no es 12. **Qué hacía falta:** no confundir más columnas con más control.

**6. Las tres rechazadas son verdaderas.** La cuenta está bien: hay tres colmenas distintas, entran A, B y D y se rechazan C, E y F. Lo que falla es la explicación. **Evidencia:** la primera regla limita a una cosecha por día, no a una para siempre: C, E y F son de otro día. **Prueba mínima:** cargar A y C con la clave `colmena` y después con (colmena, fecha). La misma fila C se rechaza con una y entra con la otra: la fila no cambió, cambió la clave. **Qué hacía falta:** leer el aviso como «repite la clave», que es lo único que dice.

**8. `nro` se va a repetir.** Las tres razones de la nota son ciertas y ninguna es una regla. **Evidencia:** la tercera regla: cada temporada vuelve a empezar desde el 1, y la tabla guarda todas. **Prueba mínima:** cargar la primera cosecha de la temporada siguiente, `1, 'C3', '2027-01-09', 'Rosa', 10`. Con la clave `nro`, la base la rechaza, y es una cosecha verdadera. **Qué hacía falta:** preguntarse por las filas que todavía no están.

## Las correctas que se les parecen

- **1** es correcta: la fila se lee entera y no dice más que eso.
- **2** es correcta. Se parece a la 6 porque habla de la misma clave, pero descarta la clave y no las filas.
- **4** es correcta: A y B son de Rosa y del 10 de enero. E y F también la descartan. Además, la segunda regla permite el caso.
- **5** es correcta. No tiene el defecto de la 8: no se apoya solo en que no se repite, sino en una regla que vale para todas las temporadas.
- **7** es correcta: `STRICT` mira el tipo. 900 es un entero, aunque esté fuera del dominio.
- **9** es correcta: dice lo que se observa y no lo convierte en clave. Dos colmenas pueden dar 9 kilos el mismo día.
