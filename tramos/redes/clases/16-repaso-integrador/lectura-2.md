# Una prueba por vez

## Cuatro pasos

1. **Qué vi, desde dónde y desde dónde sí anda.** El mensaje exacto. Un equipo en el que funciona vale tanto como uno en el que falla: lo que comparten los dos queda casi descartado.
2. **Dos causas.** Si escribís una sola, vas a buscar pruebas que le den la razón.
3. **Una prueba que dé distinto con cada una.** Escribí los dos resultados **antes** de hacerla. Si esperás lo mismo con las dos, no la hagas: no te va a decir nada.
4. **Un cambio y el mismo pedido.** El mismo equipo, el mismo nombre, el mismo puerto. Si cambiás dos cosas a la vez y anda, no sabés cuál hacía falta.

## Un caso resuelto

Caso ficticio. Una orquesta sube grabaciones desde `atril` a `archivo`. Los archivos de texto llegan. Las grabaciones empiezan y se quedan quietas, sin ningún error.

**Dos causas:**

- **A.** Los paquetes grandes no entran en un tramo del camino, y el aviso de que son grandes no vuelve.
- **B.** El programa que recibe se traba al rato y deja de leer.

| Prueba | Con A | Con B | ¿Separa? |
| --- | --- | --- | --- |
| subir otra grabación | se queda quieta | se queda quieta | no |
| `ping` común a `archivo` | contesta | contesta | no |
| `Recv-Q` de esa conexión, en `archivo` | cero o casi: lo grande no llega | alto y quieto: llegó y nadie lo lee | sí |

Miran `Recv-Q` con `ss -tn` en `archivo`, mientras la subida está quieta: 0. Eso debilita B y apoya A. Para seguir con A, un `ping` con DF y del tamaño de los paquetes grandes: si no pasa y uno más chico sí, ahí está el tramo.

El 0 no prueba A. Descarta que haya datos esperando a ese programa **en ese momento**. Podría haber otra causa que nadie escribió.

## El mensaje sigue igual

Es el momento en que más se pierde tiempo. Cambiaste algo, repetiste el pedido y dice lo mismo. Hay tres explicaciones:

- el cambio no tenía que ver;
- el cambio era necesario y **más adelante hay otra falla** que da el mismo mensaje;
- el cambio no llegó a aplicarse: el programa no volvió a leer el archivo, o alguien contesta con una copia guardada.

«Sin respuesta» se presta mucho para la segunda, porque muchas fallas distintas terminan así. Para elegir entre las tres, no alcanza el mensaje. Mirá si el pedido llega ahora **más lejos** que antes: una captura en la entrada y en la salida del router, o en el equipo de destino, lo muestra.

¿Y el cambio, queda? Depende de si tiene un motivo propio. Si el plano o la tabla de permisos dicen que así tiene que ser, queda, aunque no se note. Si lo hiciste para probar, deshacelo antes de seguir. Lo que no conviene es dejar una red llena de cambios que nadie puede explicar.

## Cuando ya anda

«Anda» quiere decir que anduvo ese pedido, desde ese equipo, por un camino. Antes de cerrar:

- repetí desde cada red que lo tiene que poder hacer, y por IPv4 y por IPv6 por separado;
- comprobá que lo que no tenía que pasar siga sin pasar;
- anotá qué estaba mal, cómo lo supiste y qué quedó sin probar.

## Para completar

Caso ficticio. Un club de ajedrez mudó su página a otro servidor. Desde la sede, `torneos.ajedrez.test` todavía da la dirección anterior.

| Prueba | Causa A: tu resolver guarda una copia | Causa B: nadie cambió el registro en la zona |
| --- | --- | --- |
| preguntarle a tu resolver otra vez, 20 segundos después | la dirección anterior, con un TTL 20 más bajo | … |
| preguntarle al servidor con autoridad de esa zona | … | … |

Completá las tres celdas. ¿Cuál de las dos pruebas separa las causas? Pensalo con cuidado en la primera: tu resolver guarda copias en los dos casos.

> **Fuente:** que el aviso de un paquete grande se puede perder se vio en la clase 5; qué cuenta `Recv-Q`, en la 8, y qué contesta un servidor con autoridad, en la 11. El método, las tablas y los casos son propios.
