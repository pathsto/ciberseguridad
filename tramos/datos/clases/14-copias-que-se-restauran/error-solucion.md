# Solución: las notas del orquideario

Las equivocadas son la **2**, la **6** y la **8**. Las pruebas se corrieron con los archivos del laboratorio.

## Las tres equivocadas

**2. `integrity_check` no mira eso.** Revisa que el archivo esté bien armado, no que sus filas sean de un mismo momento. **Evidencia:** la misma salida que dice `ok` muestra plantas en la ronda 7 y en la 8, y el programa las cambia a todas en una transacción. **Prueba mínima:** correr `mirar.sql` sobre `trabajo/cp-2.db`; se espera una sola ronda y salen dos. **Qué hacía falta:** buscar algo que siempre se cumpla en esa base y comprobarlo en la copia.

**6. Crear los roles no repite las órdenes que fallaron.** Las `OWNER TO` y las `GRANT` se corrieron una vez, fallaron y se perdieron. **Evidencia:** con los roles ya creados, `orq_lectura` recibe `permission denied for table plantas` en `ensayo`. **Prueba mínima:** entrar a `ensayo` con `-U orq_lectura` y contar las plantas; se espera 6 y sale el error. **Qué hacía falta:** distinguir los dos mensajes. «No existe el rol» y «permiso denegado» son dos problemas, y el segundo recién se ve cuando se arregla el primero.

**8. El archivo tiene todos los datos.** Es cierto que las contraseñas de los roles no están ahí: van en `roles.sql`. La conclusión no se sigue, porque las filas sí están, en texto común. **Evidencia y prueba mínima:** `grep -A 3 "^COPY public.plantas" trabajo/copia.sql` muestra las primeras plantas sin conectarse a nada ni usar ningún rol. **Qué hacía falta:** preguntarse qué gana quien se lleva el archivo, además de lo que falta en él.

## Las correctas que se les parecen

- **1** es correcta. Salió bien porque los cambios todavía no habían llegado al archivo. Se parece a la 2, pero no saca una conclusión de más.
- **3** es correcta: negarse es lo que se espera de una herramienta que sabe que hay una escritura en curso.
- **4** es correcta: son 40 y 40. La 12 está solo en la copia y la 41, solo en la base de hoy.
- **5** es correcta: por defecto, `psql` sigue después de un error, y 0 quiere decir que llegó al final.
- **7** es correcta. Con `-1` todo es una transacción, y un error deshace también las tablas ya creadas. La base vacía que hizo `createdb` queda. Solo con `ON_ERROR_STOP`, sin `-1`, quedaría una restauración a medias.
- **9** es correcta: es la 12. Restaurar no solo pierde lo nuevo, también trae de vuelta lo que se había borrado. Si se borró porque alguien lo pidió, hay que volver a borrarlo.
