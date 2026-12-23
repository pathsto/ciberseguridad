# Solución: el parte del mariposario

Las equivocadas son la **4**, la **5** y la **8**.

## Las tres equivocadas

**4. El inicio de un flujo es el primer paquete que vio el sensor, no el comienzo de la conexión.** **Evidencia:** el paquete 7, de las 13:20:03.200, ya lleva 80 bytes de datos y no tiene `SYN`. Tampoco hay un `SYN` de ese puerto en toda la captura. Zeek lo marca `OTH`, que usa cuando no vio la apertura. **Prueba mínima:** buscar en una captura que empiece antes el `SYN` de `10.8.1.12:41830`. Tendría que aparecer con una hora anterior. **Qué hacía falta:** mirar los flags del primer paquete, en lugar de leer «inicio» como «se abrió».

**5. Que no haya respuesta no dice que no llegue.** **Evidencia:** `clima` manda por UDP, que no confirma nada por su cuenta. Los ocho paquetes pasaron por el sensor rumbo al registro, y un programa que solo recibe mediciones puede no contestar nunca. **Prueba mínima:** buscar en el registro las mediciones de las 13:20. Si están, llegaron. **Qué hacía falta:** recordar que en TCP la vuelta es parte de la conversación y en UDP depende del programa.

**8. La causa no está en los renglones.** **Evidencia:** la serie 1 muestra 24 intentos sin vuelta, y eso también pasa si un filtro descarta los paquetes sin avisar. **Prueba mínima:** mirar en el propio registro si estaba prendido a las 13:40 y si algún programa atendía el puerto 8443. Si estaba prendido y atendiendo, la afirmación cae, y hay que buscar en los filtros. **Qué hacía falta:** separar «no vi una respuesta» de «sé por qué no la hubo».

## Las que se sostienen y se les parecen

- **1** usa los bytes de IP y lo dice. Sale de sumar los paquetes 4, 6, 10, 12, 13, 16 y 18 para la ida, y 5, 11, 14, 15 y 17 para la vuelta.
- **2** y **3** hablan de cantidades de renglones distintas, y las dos están bien. Cambia cómo se reparten los paquetes, no cuántos son. Zeek también suma 30 y 6.820 bytes.
- **6** es correcta: hay 24 puertos de origen en cada serie.
- **7** se parece a la 8: las dos hablan de intentos sin respuesta. La 7 se queda en lo que muestran los renglones. La 8 agrega una causa.
- **9** es correcta: de quién es el equipo y si alguien pidió esa tarea está en otro lado.
