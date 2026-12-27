# Una tabla que se pueda perder (7 min)

Escribiste la política nueva, corriste la tabla y dio todo bien. ¿Qué sabés?

Depende de la tabla. Si solo tiene filas de «permitido», la política anterior también la pasa: con permiso para todo, nada falla. Las filas de «rechazado» son las que notan un permiso de más.

## Probar la prueba

Una alarma se prueba haciéndola sonar. Con la tabla es igual: **abrí la política a propósito, en una copia, y mirá si alguna fila falla.** De a un cambio por vez:

| Qué abrís | Qué fila lo nota |
| --- | --- |
| La acción: `s3:*` en lugar de los nombres | Una que pida otra acción en el **mismo** lugar, como borrar |
| El recurso: todo el almacenamiento | Una que pida la misma acción en **otro** lugar |
| La barra: `turnos*` | Una sobre el vecino que empieza igual |
| La condición: se saca | Una que pida la lista sin prefijo, o con otro |

Cada abertura necesita su fila. Una tabla que solo prueba «leer las fichas» no se entera de que ahora se pueden borrar los turnos. Si abrís y ninguna fila falla, la tabla tiene un hueco: **agregá la fila que falta**, y probá de nuevo.

También sirve al revés: sacá un permiso que la tarea necesita y fijate que falle una fila de «permitido».

Después, la tabla se guarda al lado de la política y se corre cada vez que alguien la cambia. Dentro de seis meses, alguien apurado va a poner un comodín. La tabla avisa si hay quien la corra.

## Lo que la tabla no dice

- **Nada sobre los pedidos que no están.** Diez filas bien son diez pedidos bien.
- **Nada sobre lo que un permiso justo deja hacer.** «Guardar en `turnos/`» incluye guardar un archivo vacío arriba de uno bueno. Para eso hay otras defensas, como conservar versiones.
- **Nada sobre la nube real, si usás un evaluador de estudio.** El de esta clase lee una sola política. El proveedor junta varias.

## Cambiar sin cortar

1. Guardá la política anterior, con fecha, para poder comparar.
2. Hacé el cambio cuando puedas mirar, y no justo antes de que el programa corra.
3. Corré la tarea entera una vez, **también lo que pasa poco**. Si el programa restaura copias, restaurá una en un lugar de prueba.
4. Mirá los rechazos de los primeros días. Cada uno es una pregunta: ¿falta en la tarea, o no tenía que pasar?
5. Si algo falla y la tarea lo necesita, sumá **esa** acción sobre **ese** recurso, y su fila. Volver a la política de antes arregla la urgencia y reabre todo lo demás: si lo hacés, anotá hasta cuándo.

## Para llevarte

- El permiso sale de la tarea escrita. El registro hace preguntas.
- Se achica por tres lados: acción con nombre, recurso con su barra y, si hace falta, una condición.
- La tabla tiene dos lados, y se prueba abriendo la política a propósito.
- «Todo bien» habla de las filas que escribiste.

> **Fuentes**, en inglés y solo enlazadas: probar una política antes de usarla, de [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html); las versiones y otras defensas para no pisar un archivo, de [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html). Son de Amazon Web Services. Las aberturas, los cinco pasos y los ejemplos son propios.
