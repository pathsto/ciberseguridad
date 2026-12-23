# Qué se hace con una diferencia, y qué no se ve

Para comparar con tu tabla de la lectura 2: las de `remera` y los paquetes retenidos son «igual», porque se pudo mirar y no había nada, como estaba decidido. La del registro es «no lo pude comprobar»: el silencio no dice que el servicio no haya escrito.

## Una pregunta para cada diferencia

¿**Contradice una decisión escrita**?

- **Sí.** Se repara el equipo. No se cambia la línea de base para que deje de avisar.
- **No: cae en lo que quedó libre.** No hay nada que reparar. Se actualiza la línea de base, con la fecha y el motivo, o se vuelve atrás. Las dos valen.
- **No hay decisión sobre eso.** Falta una. Se toma, se escribe y recién entonces se sabe si hay que reparar.

Lo que decide es el texto de la decisión, no lo raro que se vea. Una terminal distinta llama la atención y puede no romper nada. Una palabra de más en una regla de sudo se pierde de vista y puede romperla.

## Reparar sin borrar el rastro

1. **Guardar el informe** antes de tocar algo. Es la foto de lo que había.
2. **Buscar quién y cuándo**, si importa: el registro del sistema dice con qué cuenta, y hasta dónde.
3. **Reparar de a una**, en el lugar que corresponde. Si es urgente, primero lo que abre una entrada.
4. **Probar los dos lados**: lo que no tenía que poder, ya no puede; lo que tenía que poder, sigue.
5. **Volver a correr todo**, no solo esa fila. Un arreglo puede mover otra cosa.

## Lo que un informe limpio no dice

Un informe sin diferencias dice que las filas que se miraron están como se decidió, en el momento en que se miraron. Quedan afuera:

- **Lo que no está en ninguna fila.** Si nadie mira los permisos de un programa, un cambio ahí no aparece.
- **Lo que está escrito en un lado y corre en otro.** La unidad de un servicio puede estar corregida y el proceso seguir siendo el de antes.
- **Lo que pasó entre dos revisiones** y se deshizo.
- **Lo que cambió quien tenía root**, si cambió también la lista o el script. Con root se puede hacer que la comparación dé bien.

Para el último punto, el manual de Debian propone guardar los datos de referencia en un medio de solo lectura. También sirve una copia en otro equipo: se compara la lista antes de usarla.

Hay herramientas que cubren otras partes. `dpkg --verify` compara archivos con las sumas del paquete que los instaló, y AIDE guarda una huella de cada archivo y avisa cuáles cambiaron. Encuentran cosas que tu script no mira. No saben qué decidiste: eso lo ponés vos.

## Para decidir sin ayuda

Caso ficticio. Un club de radioaficionados tiene un equipo con cuatro decisiones: entran Odilia y Fermín, cada uno con una clave; el servicio `antena` corre con su propia cuenta; los registros se guardan 60 días. El informe de hoy, hecho con `sudo`, muestra dos diferencias: la clave de Fermín tiene otro comentario al final, y hay una clave nueva en la cuenta de Odilia. Los registros están en 60 días, y `antena`, igual. Alguien propone: «Agreguemos la clave nueva a la lista, así el mes que viene no molesta». Antes del chequeo, escribí qué hacés con cada diferencia, en qué orden, y qué dato te falta. La lectura no lo resuelve.

## Para llevarte

- Lo esperado se escribe desde las decisiones, no copiando lo que hay.
- Son tres respuestas: igual, distinto y no lo pude comprobar. La tercera nunca se redondea a «bien».
- Una diferencia se repara si rompe una decisión. La línea de base no se cambia para que se calle.
- Un informe limpio habla de lo que se miró, en ese momento. Escribí también lo que no mira.

> **Fuente:** que un cambio inesperado merece investigarse, los límites de `dpkg --verify` y de una base guardada en el mismo equipo, y la copia en un medio de solo lectura, adaptado de §14.3.4 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.supervision.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es); cambios: resumen y palabras propias. El orden para reparar y los casos son propios. Que el proceso puede seguir con la configuración anterior lo probamos en el laboratorio de esta clase, en Debian 13.
