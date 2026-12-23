# Las notas para quien siga

Caso ficticio. Quien armó los sensores de la salina dejó estas notas para la próxima persona. Hablan de las mismas capturas y las mismas preguntas de tu práctica. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** (una captura y un número de paquete, un dato del plano o un campo) y **la prueba mínima** que lo muestra: qué mirarías y qué esperás ver. Para las correctas, escribí qué las sostiene.

> **Sensores de la salina**
>
> 1. `antes` y `tunel` contestan cinco de las seis preguntas. `despues` contesta dos, pero al lado de `antes` no suma ninguna.
> 2. En `tunel`, lo que va a `192.0.2.80` sale de `203.0.113.9`. Con esa captura sola no se sabe qué equipo de la oficina habló, aunque el puerto de origen sea el mismo que en `antes`.
> 3. En `tunel` no hay ningún paquete para el puerto 5432: el intento de `agente` no llegó a salir de la salina.
> 4. En `equipo` tampoco aparece ese intento. Es lo que se espera, y no aporta nada a favor ni en contra de que haya existido.
> 5. Según `equipo`, a las 14:07:18 UTC `balanza` mandó un peso. Para ese momento, `romaneo` ya había rechazado la conexión de `agente`.
> 6. A `antes` le faltan tres paquetes que mandó `romaneo`. Se sabe cuáles son porque `equipo` los tiene.
> 7. El contador de `tunel` marca 0, y ahí no se ve ningún peso de `balanza`. Las dos cosas pueden ser ciertas a la vez.
> 8. Para contestar la pregunta 1 durante la semana alcanza con guardar 7 días de flujos de `antes`, que además pesan mucho menos que las cabeceras.
> 9. Guardar 180 días de contenido de `tunel` no entra en el disco. Y si entrara, tampoco serviría para leer qué le mandó `despacho` a `romaneo`.

La próxima persona va a decidir con estas notas dónde mirar y qué borrar.
