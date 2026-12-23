# Solución: las notas para quien cuide la mapoteca

Las equivocadas son la **2**, la **6** y la **8**. Las pruebas se corrieron con PostgreSQL 17 en Debian 13.

## Las tres equivocadas

**2. El agente tampoco puede anotar uno ya aprobado.** Su permiso para agregar es sobre dos columnas, `mapa` y `socio`. **Evidencia:** en `\dp`, su línea con `a` está en la columna de permisos por columna, y solo para esas dos. **Prueba mínima:** con `agente`, `INSERT INTO pedidos (mapa, socio, estado) VALUES (3, 13, 'aprobado')` da `42501`. La misma instrucción sin `estado` da `00000`. **Qué hacía falta:** preguntarse si `INSERT` se dio sobre la tabla o sobre algunas columnas. Con `GRANT INSERT ON pedidos TO agente`, la nota sería cierta.

**6. El permiso está; lo que falta es el socio.** El intento llegó hasta la clave foránea, la regla que pide que el socio del pedido figure en `socios`. **Evidencia:** el código es `23503`, no `42501`, y el mensaje nombra la restricción. **Prueba mínima:** con `agente`, `INSERT INTO pedidos (mapa, socio) VALUES (3, 13)` da `00000`: el mismo permiso, con un socio que existe. **Qué hacía falta:** leer el código antes de explicar el error.

**8. `GRANT` suma y no reemplaza.** Repetir los otros permisos deja el de `pedidos` como estaba. **Evidencia:** en `\dp` sigue la línea `lectura=r/propietario` en `pedidos`. **Prueba mínima:** después de repetir los otros `GRANT`, `SELECT * FROM pedidos` con `lectura` sigue dando `00000`. Se saca con `REVOKE SELECT ON pedidos FROM lectura`. **Qué hacía falta:** distinguir los `GRANT` sueltos del archivo `permisos.sql` completo. El archivo sí serviría, porque empieza con un `REVOKE ALL`.

## Las correctas que se les parecen

- **1** es correcta. La vista lee la tabla con los permisos de su dueño, `propietario`.
- **3** es correcta: `UPDATE 0` cuenta filas, y el código es `00000`.
- **4** es correcta y habla del mismo pedido que la 3. El permiso se revisa antes de buscar la fila. A `aplicacion` le falta `DELETE`, y con eso alcanza para que falle.
- **5** es correcta. Sobre una tabla nueva actúan solo su dueño y los superusuarios. PostgreSQL permite cambiar eso con `ALTER DEFAULT PRIVILEGES`, y en esta base nadie lo hizo.
- **7** es correcta y se parece a la 6: las dos son errores que no hablan de permisos. El código es `42703`, columna que no existe.
- **9** es correcta: el superusuario se saltea los controles.
