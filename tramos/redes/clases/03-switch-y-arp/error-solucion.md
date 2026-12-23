# Solución: las notas del estudio

Las equivocadas son la **3**, la **5** y la **8**. Las pruebas con `red.py` se corrieron. El programa aplica las reglas de la clase: muestra qué dicen las reglas, no qué hizo una red. Las pruebas con comandos de Linux salen de la documentación y **no se corrieron**.

## Las tres equivocadas

**3. Un broadcast también tiene origen.** El switch no mira a quién va una trama para aprender, sino quién la manda. **Evidencia:** la trama 4 de la parte 2 es un broadcast de `notebook`, y la 5, que va a `notebook`, sale solo por el puerto 3. **Prueba mínima:** `python3 red.py seguir redes/tramas.txt`. La trama 4 dice `aprende notebook en el 3`. **Qué hacía falta:** separar los dos usos. «Para todos» habla del destino, que decide por dónde sale. El origen es siempre un equipo.

**5. La trama va al router, el paquete no.** La dirección Ethernet de destino es la del router. La IP de destino es `198.51.100.7`. Si fuera la del router, el router creería que el paquete es para él y no tendría cómo saber a dónde iba. **Evidencia:** la trama 7 de la parte 3. **Prueba mínima:** `python3 red.py seguir redes/arp.txt`. Dice `edicion -> router  IP: de 192.168.30.20 a 198.51.100.7`. En una red de verdad, `tcpdump -e -n` muestra las dos direcciones en la misma línea. **Qué hacía falta:** preguntar por separado a quién se le entrega ahora y a dónde tiene que llegar.

**8. Son dos tablas.** `edicion` pregunta por ARP cuando la impresora falta en **su** tabla de vecinos. No sabe qué tiene el switch, y no le importa: si el switch no conoce a la impresora, manda la trama por todos los puertos y llega. **Evidencia:** en la parte 4, después de vaciar solo la tabla del switch, el paquete sale sin ninguna pregunta antes. **Prueba mínima:** en una copia de `redes/tablas.txt`, agregá `vaciar switch` y `pedir edicion 192.168.30.30`. La trama 5 es `edicion -> impresora`, sale por 2 3 4 y no hay otra pregunta de ARP. **Qué hacía falta:** decir de qué equipo es la tabla antes de sacar la conclusión.

## Las correctas que se les parecen

- **1 y 2** son dos correctas. Cada una usa una de las dos direcciones: con el origen se aprende, con el destino se decide. La 3 contradice a la 1 sin nombrarla.
- **4** es correcta y va antes que la 5. Se pregunta por el router porque el destino está en otra red. De ahí sale la confusión de la 5: que se pregunte por el router no convierte al router en el destino del paquete.
- **6** es correcta. La pregunta llega a `impresora`, pero no era para ella y no tenía una entrada que actualizar. El switch, en cambio, sí aprendió a `notebook` con esa trama.
- **7** es correcta: la respuesta va solo a `edicion`, así que no verla no prueba que falte. En `red.py`, que pregunta una sola vez, se ve lo mismo si la impresora está apagada. En una red con Linux puede haber una pista: si nadie contesta, la pregunta se repite. Es un indicio de que `edicion` no recibió la respuesta, no de por qué.
- **9** es correcta, y el «pueden» importa. Una entrada vieja manda al lugar equivocado; una que falta, no. Por eso la 9 es un problema y lo que cuenta la 8, no.

Los atajos no sirven acá: el primer par es de dos correctas, la 6 y la 7 también, y las equivocadas no son las más largas.
