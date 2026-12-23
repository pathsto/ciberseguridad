# La guía para el programa de precios

Caso ficticio. El sobrino de Marta va a dejar su programa de precios en manos de otra persona y le escribió esta guía. El programa habla HTTP/1.1 y hace solo pedidos `GET`. A veces le pregunta a la ferretería, y a veces al mostrador, que es un intermediario. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás que dé. Para las correctas, escribí qué la sostiene.

> **Guía para mantener el programa de precios**
>
> 1. Una sola lectura de la conexión puede traer el final de una respuesta y el comienzo de la siguiente: TCP entrega bytes en orden, no mensajes separados.
> 2. Si pasa una décima de segundo sin que llegue nada, la respuesta ya terminó: el programa puede dejar de leer y mostrar lo que tiene.
> 3. Para saber cuánto leer después de la línea vacía, `Content-Length` cuenta bytes: un texto con eñes o acentos en UTF-8 mide más bytes que letras.
> 4. En una respuesta chunked, un chunk que anuncia tamaño `10` trae dieciséis bytes de contenido, y el mensaje termina con el chunk de tamaño 0 y una línea vacía.
> 5. Si la ferretería contesta 404, el nombre se resolvió y la conexión se abrió.
> 6. Si el mostrador contesta 502, la ferretería está apagada: con el servidor andando, el mostrador habría recibido una respuesta.
> 7. Una respuesta que empieza con `HTTP/1.1 200 OK` llegó entera: con ese código, el servidor confirma que el pedido salió bien.
> 8. Cuando `curl` sale con 28, puede que la conexión nunca se haya abierto o que se haya abierto y no llegara la respuesta a tiempo: hay que mirar otro dato para saberlo.
> 9. Si una respuesta 200 no trae `Content-Length` ni es chunked, termina cuando el servidor cierra.

Quien reciba el programa va a seguir esta guía al pie de la letra: lo que no corrijas, lo va a programar.
