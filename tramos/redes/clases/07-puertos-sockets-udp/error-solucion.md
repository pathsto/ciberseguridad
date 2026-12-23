# Solución: la guía para el próximo turno

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. El silencio no dice que la cocina esté abierta.** En Linux, un socket sin conectar no recibe el aviso de que nadie escucha, así que cerrada también da «tiempo agotado». **Evidencia:** la primera fila de la tabla de la parte 3. **Prueba mínima:** cerrar la cocina y correr `cliente_1.py`; se espera «tiempo agotado». **Qué hacía falta para darse cuenta:** preguntar si ese cliente podía ver un rechazo. La ausencia de un aviso solo dice algo si el aviso te habría llegado.

**6. El checksum no reconoce copias.** Detecta datos dañados. Una copia exacta trae la misma cuenta, igual de correcta, y pasa. **Evidencia:** la cabecera de UDP no tiene ningún campo que numere los mensajes. **Prueba mínima:** abrir `servidor_2.py` con `pierde-respuesta` y correr `cliente_3.py`. Los dos envíos salen del mismo puerto con los mismos datos, así que llevan el mismo checksum, y se esperan dos pedidos anotados. **Qué hacía falta:** separar «llegó sano» de «llegó una sola vez».

**8. Es a lo sumo una vez, no exactamente una.** El identificador evita la copia. No evita que se pierdan los tres intentos, y entonces el pedido se anota cero veces. Además, la memoria se borra con un reinicio, y ahí pueden ser dos. **Evidencia:** la última salida de la parte 4: tres intentos sin respuesta y código 1. **Prueba mínima:** correr `cliente_3.py` con la cocina cerrada y después abrirla; se espera que no haya nada anotado. **Qué hacía falta:** buscar un caso en que el arreglo no alcanza antes de escribir «exactamente».

## Las correctas que se les parecen

- **1** es correcta: no promete ni la llegada ni la pérdida.
- **2** se parece a la 3 y tiene lo que a la otra le falta: el cliente está conectado, el aviso es sobre su único envío y no hay filtrado que lo invente. Habla de «ese momento», no de ahora.
- **4** y **5** son dos usos correctos de qué identifica un puerto. Cada protocolo tiene sus números, y el origen viaja en cada mensaje.
- **7** es correcta: decide el identificador, no el texto ni la hora. Es lo que la 6 le pide, mal, al checksum.
- **9** es correcta y contradice a la 8. Dice «puede», porque depende de que el primer intento se haya anotado.
