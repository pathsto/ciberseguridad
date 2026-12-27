# Solución: el informe del refugio

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. El pedido venció.** S-13 está aprobado y dice exactamente eso, pero llega hasta el 31 de mayo. La comprobación es del 3 de junio: hoy no autoriza nada. **Bien escrita:** «S-13 venció el 31 de mayo: el permiso vuelve atrás y lo esperado no se toca». **Qué hacía falta:** la segunda pregunta, si sigue vigente. **Prueba mínima:** el renglón de S-13.

**5. El registro no se miró.** Es cierto que no hay una diferencia del registro. No la hay porque faltaba el archivo. **Bien escrita:** «No se pudo comprobar si el registro está encendido: falta `registro.json`. Hay que conseguirlo y volver a correr». **Qué hacía falta:** leer la tercera salida, y no solo las distintas. **Prueba mínima:** el renglón «NO LO PUDE COMPROBAR».

**7. Nadie miró con qué cuenta corre.** El contenedor tiene dos filas, `Memory` y `Binds`. Si corriera como root, el comando daría lo mismo. **Bien escrita:** «La comprobación no mira con qué cuenta corre el contenedor. Falta una fila para `User`». Puede que no corra como root: con esto no se sabe. **Qué hacía falta:** preguntar qué fila lo cuida. **Prueba mínima:** el renglón «Contenedor» de la lista de filas.

## Las que se sostienen

- **1:** el renglón de los minutos y S-12. Está aprobado, no tiene fecha de fin, dice lo mismo que se observó y no hay otra decisión sobre esa duración.
- **3:** S-14 dice «En estudio». Que ya esté puesto no lo aprueba.
- **4:** la salida muestra cómo está hoy. Quién lo cambió se busca en el registro, y ese archivo falta.
- **6:** ese archivo tiene fila en Almacenamiento y no figura entre las distintas ni entre las que no se pudieron comprobar: dio igual. Habla del momento de la comprobación, y no de antes.
- **8:** la credencial más corta y el tope de memoria no dejan leer nada. La fila de las adopciones, sí.

La diferencia entre la 6 y la 7 es la que más importa. Las dos dicen que algo está bien porque el comando no avisó. La 6 tiene una fila que lo mira; la 7, no.
