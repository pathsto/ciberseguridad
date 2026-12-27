# Solución: las notas sobre las miniaturas

Las equivocadas son la **2**, la **6** y la **7**.

## Las tres equivocadas

**2. Los retratos están al alcance.** **La refuta P1:** el recurso es `fotos*`, sin barra, y `fotos-donantes/` empieza con `fotos`. Que sea otra carpeta no importa: el comodín compara letras. **Prueba mínima:** agregar la fila «leer `fotos-donantes/perez.jpg`, rechazado». Hoy da permitido, y falla. **Arreglo:** `fotos/*`. **Qué hacía falta:** leer el patrón letra por letra, y no la intención.

**6. La tabla no habla de lo que no tiene.** **La refutan P3 y M3:** la política permite pedir la lista de `fotos/`, y la ficha dice que no pide listas. También la refuta P1, por los retratos. Ninguna de las cinco filas prueba esos pedidos. **Prueba mínima:** agregar «pedir la lista con prefijo `fotos/`, rechazado». Hoy da permitido, y falla. **Qué hacía falta:** preguntarse qué pedido no está en la tabla.

**7. T4 borra en otro lugar.** **La refuta T4:** prueba un borrado en `fotos/`, y P2 habla de `miniaturas/`. Con `s3:*` en P2, borrar una miniatura pasa a estar permitido y T4 sigue dando rechazado. **Prueba mínima:** hacer ese cambio en una copia y correr las cinco filas: todas dan bien. La fila que falta es «borrar `miniaturas/2026/anfora.jpg`, rechazado». **Qué hacía falta:** mirar la acción **y** el lugar de cada fila.

## Las que se sostienen

- **1** usa el mismo comodín que la 2, y acierta: `fotos*` sigue de largo en las barras. Con `fotos/*` también se podría.
- **3:** P2 es la única regla que guarda, y termina en `miniaturas/*`, con su barra.
- **4:** M3 dice que no pide listas. El cero solo no alcanzaba: en noviembre tampoco se ve la tarea de enero.
- **5:** `StringEquals` no se cumple si el pedido no trae el dato. Entonces P3 no lo alcanza, y ninguna otra regla lo permite.
- **8:** guardar un archivo nuevo y guardar arriba de otro son la misma acción, `s3:PutObject`. P2 la da, y M2 la necesita.
- **9** se parece a la 6, porque también habla de lo que la tabla no dice. Esta acierta: las filas prueban qué pedidos pasan, y no qué hace el programa con ellos.
