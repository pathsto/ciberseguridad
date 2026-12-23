# Solución: las notas del mostrador

Las equivocadas son la **4**, la **6** y la **9**. Las pruebas se corrieron con el laboratorio; las transcripciones están en `guardado/`.

## Las tres equivocadas

**4. `BEGIN` no congela lo que leíste.** En el modo por defecto, cada `SELECT` saca su propia foto. **Evidencia:** en `lectura-1.txt`, B lee 3 en el paso 6 y 2 en el paso 8, sin cerrar su transacción. **Prueba mínima:** en B, `BEGIN;` y leer el taladro; en A, descontarlo, sin `BEGIN`, así se confirma solo; en B, leer otra vez. Da 1 y después 0. **Qué hacía falta:** separar «mis cambios se guardan todos o ninguno» de «nadie cambia lo que leí».

**6. Quien esperó recibe el número actualizado.** **Evidencia:** en `5-bloqueo.txt`, B pregunta cuando lo confirmado es 1 y, al terminar la espera, recibe 0. **Prueba mínima:** esos mismos siete primeros pasos. **Qué hacía falta:** notar que la respuesta sale cuando termina la espera, con la fila ya actualizada. Leer de nuevo no rompe nada, pero no agrega nada: la fila está reservada y nadie más puede cambiarla.

**9. Esperar no es volver a decidir.** El `UPDATE` de B espera, sí. Cuando le toca, descuenta sin preguntar si queda alguno, porque B ya había decidido con su `SELECT` común. **Evidencia:** en `6-uno-reserva-y-el-otro-no.txt`, B espera en el paso 7, recibe `UPDATE 1` en el 8 y todo termina con dos préstamos y `disponibles` en -1. **Prueba mínima:** esa secuencia, con el `SELECT` común y el `UPDATE` de B antes de que A confirme. **Qué hacía falta:** preguntarse en qué paso decide B, no en qué paso espera.

## Las correctas que se les parecen

- **1** es correcta y es lo que la 4 niega.
- **2** es correcta: un `SELECT` común muestra lo confirmado y no avisa que hay un cambio en curso.
- **3** es correcta. `UPDATE 0` no es un error, y la base no sabe que el préstamo dependía de ese descuento. El programa tiene que cancelar.
- **5** es correcta: la reserva es de la fila del taladro. El casco está en otra.
- **7** es correcta, y se distingue de la 9 en quién decide: acá la condición se revisa otra vez, sobre la fila actualizada, después de la espera. Un `SELECT` previo puede servir para mostrar el número en pantalla, pero no es lo que protege.
- **8** es correcta: `4-condicion-y-la-primera-cancela.txt` muestra `UPDATE 1` para B.
