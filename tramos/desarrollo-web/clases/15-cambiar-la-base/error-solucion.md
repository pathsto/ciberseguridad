# Solución: las notas de la migración

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. SQLite no toca ese número.** **Evidencia:** la página de `PRAGMA` dice que `user_version` está para que lo use la aplicación y que SQLite no lo usa. **Prueba mínima:** `python3 consultar.py antes-de-1.db "ALTER TABLE arreglos ADD COLUMN prioridad TEXT" "PRAGMA user_version"` contesta 0. Sin esa línea, la corrida siguiente vuelve a intentar el cambio y se frena con `duplicate column name: prioridad`. **Qué hacía falta:** distinguir lo que hace la base de lo que anota tu programa.

**5. Una base sin filas acepta cambios que una con filas rechaza.** La de Dante anda en las dos, pero la nota habla de cualquier migración, y con esa regla se va a probar la próxima. **Evidencia:** la parte 2, paso 3: la misma instrucción, `NOT NULL` sin valor por defecto, pasa con la tabla vacía y falla con 300 arreglos. **Prueba mínima:** esos dos pedidos. **Qué hacía falta:** preguntarse qué tiene la base de verdad que no tiene la de prueba.

**7. Volver a la copia no arregla la página: la rompe.** **Evidencia:** la tabla de la parte 4. El código nuevo con la base vieja da 500, porque pide una columna que no está. Además se pierde lo cargado después. **Prueba mínima:** `python probar_codigo.py` con la copia y la base, y mirar la tercera combinación. Lo primero es dejar la base como está y volver al código viejo, o corregir el nuevo. **Qué hacía falta:** separar qué está mal, el código o los datos.

## Las correctas que se les parecen

- **1** es correcta: es lo que hace un valor por defecto. Que nadie los haya mirado es el costo de esa decisión.
- **3 y 4** son correctas las dos. Dentro de una transacción, `VACUUM` contesta con un error. Y como la copia va antes, el corte no la deshace: por eso el reintento necesita otro nombre.
- **6** habla de los mismos dos códigos que la 7 y es correcta: el `INSERT` viejo nombra sus columnas, y la base pone `normal`.
- **8** es correcta: los dos arreglos que cambiaron de estado no mueven ninguna cuenta.
- **9** es correcta: el número se mira antes de copiar.

Los atajos no sirven: hay pares con las dos correctas, la 5 no tiene pareja, y las dos más largas, la 1 y la 6, son correctas.

> **Fuente:** que SQLite no usa `user_version`, de [PRAGMA](https://www.sqlite.org/pragma.html#pragma_user_version), del proyecto SQLite, de dominio público. El caso es propio, y las pruebas mínimas se corrieron en la prueba del laboratorio.
