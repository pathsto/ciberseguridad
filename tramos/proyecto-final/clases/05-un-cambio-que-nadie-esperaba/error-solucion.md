# Solución: la entrega de la biblioteca

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. La prueba mira el servicio viejo.** **Evidencia:** usa un servicio de mentira que contesta con un error (dato 4), y el nuevo no contesta así: dice «recibido» (dato 3). Con esa prueba, el resultado iba a ser el mismo cambiara lo que cambiara. **Prueba mínima:** que el servicio de mentira conteste como el nuevo, «recibido» y después el informe, y ver si el programa anota la dirección mala. **Corrección:** «Una dirección mal escrita ya no se nota al mandar: `test_direccion_mala` todavía imita al servicio viejo». **Qué hacía falta para darse cuenta:** preguntar si la prueba podía fallar por el cambio.

**5. No hay adónde volver.** **Evidencia:** el servicio viejo cierra el viernes. El ensayo del martes anduvo porque todavía existía (dato 6). **Prueba mínima:** repetir el ensayo sin conexión al servicio viejo: el commit vuelve, y ningún recordatorio sale. **Corrección:** «Hasta el viernes se puede volver al commit anterior. Después, si el servicio nuevo falla, Elsa llama por teléfono». **Qué hacía falta:** ponerle fecha a la vuelta atrás.

**8. Se mudó.** **Evidencia:** antes avisaba el servicio en el momento. Ahora avisa un informe que llega a una casilla que nadie mira (datos 3 y 9). **Prueba mínima:** mandar un recordatorio a una dirección propia mal escrita y ver, al día siguiente, si alguien de la biblioteca se enteró. **Corrección:** «El riesgo de no enterarse de una dirección mala pasó al informe, y falta decir quién lo mira». **Qué hacía falta:** seguir el dato hasta una persona.

## Las correctas que se les parecen

- **1** sale del dato 1: 5 más 2 son 7.
- **3** sale del dato 2. Habla de dónde se cambió, no de hasta dónde llega el efecto.
- **4** sale del dato 5. También es una prueba que pasó antes y después, como la de la frase 2. La diferencia es que lo que mira no depende del servicio.
- **6** sale del dato 8. Una opción descartada puede estar bien pensada.
- **7** sale del dato 7. Dice «al menos uno», y uno llegó.
- **9** sale del dato 6, y solo habla de ese día. Es lo que la frase 5 estira hasta el mes siguiente.
