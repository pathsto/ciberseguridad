# Solución: las notas sobre los préstamos

Las equivocadas son la **2**, la **4** y la **7**. Cada cambio se corrió en una copia de `prestamos/`.

## Las tres equivocadas

**2. Sin `commit`, `test_prestar` sigue pasando.** `prestar` y `prestados` usan la **misma conexión**, `self.base`, y una conexión ve lo que ella misma escribió, también sin confirmar. **Prueba mínima:** borrar `base.commit()` de `prestar` y correr: pasan las tres. **Qué hacía falta:** preguntar desde dónde se lee. El error es real, porque al cerrar el programa el préstamo se perdería, y estas pruebas no lo ven. Haría falta una base en un archivo y leerla desde otra conexión, como `guardados` en la práctica.

**4. Guardar 1 en `dias` no hace fallar nada.** `test_prestar` compara lo que devuelve `prestados`, y esa consulta pide solo `libro`. **Prueba mínima:** cambiar `(libro, socio, dias)` por `(libro, socio, 1)` y correr: pasan las tres. **Qué hacía falta:** mirar qué columnas llegan a la comparación. «Mira la base» no quiere decir que mire toda la fila.

**7. Guardar antes de controlar sí se nota.** El `ValueError` se lanza igual, y `assertRaises` queda conforme. Pero `test_no_presta_de_mas` tiene otra línea: exige que Ada no tenga nada, y ahora tiene `El mapa`. **Prueba mínima:** pasar las dos líneas del `if` abajo de `base.commit()` y correr: falla con `['El mapa'] != []`. **Qué hacía falta:** leer la prueba hasta el final.

## Las correctas

- **1.** La única que pide de más pide 60, y 60 también pasa de 30. Una prueba con 22 días avisaría.
- **3.** Se parece a la 4: algo se rompe y nada avisa. La nota lo dice bien. Harían falta dos préstamos y devolver uno.
- **5.** `from prestamos import …` nombra la función. Sale una `E`, de error, y no una `F`: no llegó a comparar nada.
- **6.** Cada prueba tiene su base en memoria. Ninguna encuentra lo que dejó otra.
- **8.** `test_prestar` y `test_no_presta_de_mas` no llaman a `devolver`.
- **9.** Ninguna pide 0 días ni menos. Es el mismo hueco de la 1, en la otra punta.

La **2** es la que más conviene recordar. La nota describe un problema verdadero y le atribuye a la prueba algo que no puede ver.

> **Fuente:** que cualquier otra excepción es un error y no una falla, de la documentación de [unittest](https://docs.python.org/es/3/library/unittest.html), de la Python Software Foundation: solo enlace y paráfrasis. El caso es propio, y los nueve resultados son del registro de la prueba del laboratorio.
