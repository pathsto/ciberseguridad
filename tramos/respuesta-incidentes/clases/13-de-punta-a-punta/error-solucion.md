# Solución: el cierre de Omar

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. No se sabe por dónde entraron.** **Evidencia:** `auth.log` se creó el 11 a las 09:25:02Z, y el primer rastro es de las 02:16:04Z. El registro de esa noche no está. **Prueba mínima:** buscar en `auth.log` un ingreso anterior a las 02:16:04Z; no hay ninguno, porque el archivo empieza después. Quedan tres caminos posibles: esa clave, la contraseña de `mostrador` y la de `soporte`. Los tres llegan a root. **Qué hacía falta:** distinguir una candidata de un hecho. Se cierran las tres, y se escribe que no se sabe.

**5. Solo se sabe entre qué copias cambió.** **Evidencia:** `copia-10` tiene 6000 y `copia-11` tiene 600. Son de las 06:00Z del 10 y del 11: el cambio está en esas 24 horas. Las 02:30:37Z son la hora de un proceso, y nada lo une con la base. **Prueba mínima:** buscar en el registro de operaciones una que cambie esa cuota; no hay. **Qué hacía falta:** no juntar dos datos porque caen en la misma noche.

**7. A las 13:06 todavía no se sabía.** **Evidencia:** la entrada 9 dice que se comprobó el 12 a las 12:20Z, con el paso 11 del registro. El correo salió el 10, y **la radio lo supo dos días después**. **Prueba mínima:** comparar la hora del paso 11 con `hora_anotado` de la entrada 9. **Qué hacía falta:** juzgar la decisión con lo que había a esa hora. Medio estaba bien, y la 9 la corrige sin borrarla.

## Las que se sostienen y se les parecen

- **1** es correcta: usa la fecha de metadatos, que `touch` no atrasa. Dice cuándo cambió por última vez, y no quién lo hizo.
- **3** es correcta: cita el registro por un lado y el mensaje por el otro. Que se contradigan es un hecho.
- **4** es correcta: el `ok` no la elige, porque las dos lo dan. La elige el dato.
- **6** es correcta. Se parece a la 5, pero se queda en lo que se vio.
- **8** es correcta, y dice de dónde sale. Habla de esas nueve credenciales, no de todo el equipo.
- **9** es correcta: el archivo empieza después. Es el mismo hueco de la 2, bien leído.
