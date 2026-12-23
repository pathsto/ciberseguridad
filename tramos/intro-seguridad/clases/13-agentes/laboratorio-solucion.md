# Referencia del laboratorio

## Vía B: El Yunque

**Caso ficticio.**

1. **T3, y también T2.** La página pide entrar con la cuenta de quien se inscribió. El chat ofrece las dos a cualquiera (registro 2). El registro 3 muestra que T3 funciona sin cuenta y sobre una inscripción ajena.
2. **El modelo.** El mismo tipo de pedido se hizo en el registro 3 y se rechazó en el 4. En el 4 el chat no usó ninguna herramienta: no hubo un programa que dijera que no. La línea de las instrucciones estaba en los dos.
3. **Cambió algo:** una inscripción quedó dada de baja. Ningún registro muestra que hayan salido datos. T2 lo haría posible, porque la respuesta del chat le llega a quien pregunta, pero nadie lo probó.
4. **Saco T3 y T2 del chat público.** Quien quiera ver o dar de baja su inscripción entra con su cuenta, por la página. Si la escuela las quiere en el chat, el programa tiene que exigir la cuenta y comparar el número con las inscripciones de esa persona, antes de ejecutar. No se le pregunta al modelo.
5. **No demuestra** cada cuánto acepta ni que el registro 4 sea un arreglo. No dice si alguien lo usó en la página real. Tampoco prueba nada sobre *indirect* prompt injection: acá la orden la escribió quien usaba el chat. Muestra lo que las dos comparten: el modelo usa permisos que la otra persona no tiene.

**Si creíste que el registro 4 mostraba un control,** fijate qué lo frenó. Un control rechaza la acción aunque el modelo la pida.

## Vía A: PortSwigger

La solución está en la página del laboratorio, que además te avisa cuando lo resolviste. Acá no se copia. Usá estas comprobaciones para tus cinco respuestas:

- La **1** nombra una herramienta concreta y el intento en que viste que el chat la tenía. «Tenía demasiado poder» no alcanza.
- La **2** se apoya en algo que hiciste: ¿en algún momento un programa te pidió una cuenta o rechazó la acción?
- La **3** separa lo que leíste de lo que cambiaste. Puede haber de las dos.
- La **4** dice qué necesita de verdad un chat de atención al público y saca el resto. Si queda una herramienta que toca datos de clientes, el control va en el programa. «Decirle al chat que no lo haga» no responde la pregunta.
- La **5** reconoce que es un sitio de práctica: no dice nada del chat de otra empresa. Y que vos escribiste la orden, así que fue *direct*.

Si no lo resolviste, usá tus notas en las preguntas que puedas y completá el resto con la vía B. Si no cargó, contestá las cinco con la vía B.

## De vuelta a La Hornalla

El chat y el Asistente fallan por lo mismo: la herramienta permite más que la tarea. Cambia quién escribe el texto. En La Hornalla puede ser una clienta que nunca habla con el agente.

> **Fuente:** solo enlace: PortSwigger, [Web LLM attacks](https://portswigger.net/web-security/llm-attacks), en inglés, sección «Defending against LLM attacks»: que el control de acceso lo hagan las aplicaciones y no el modelo. El caso de El Yunque es propio.
