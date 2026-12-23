# Solución: las notas para quien siga

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. No se ve porque va adentro del túnel.** **Evidencia:** `despues`, paquetes 15 y 16: el `SYN` hacia `romaneo`, puerto 5432, y el `RST` con el que contestó. Si volvió una respuesta, el intento salió. **Prueba mínima:** buscar en `tunel` esa misma hora, las 14:05:58. Están los paquetes 28 y 29, uno de ida y uno de vuelta entre las puntas del túnel. **Qué hacía falta:** preguntar si en ese lugar se puede leer el puerto, además de si pasa el paquete.

**5. La hora es de un reloj que adelanta.** **Evidencia:** el mismo `SYN` de `despacho` está a las 14:07:21.400 en `equipo` y a las 14:05:04.000 en `antes`, y `r1` es el que toma la hora por NTP. Ese peso es de las 14:05:01.200. **Prueba mínima:** restarle 137,4 segundos y compararlo con el rechazo, de las 14:05:58 en `antes`. El peso fue casi un minuto antes. **Qué hacía falta:** no comparar horas de dos relojes sin un paquete que los una. El «UTC» de la nota dice la zona, no que el reloj esté bien.

**8. En un flujo no hay flags.** **Evidencia:** la pregunta 1 pide un `RST`, y los campos de un flujo son direcciones, puertos, protocolo, horas, paquetes y bytes. **Prueba mínima:** resumir a mano los paquetes 22 y 23 de `antes`. Quedan dos renglones, uno de 60 bytes y otro de 40. Hacen pensar en un rechazo, pero no lo dicen. **Qué hacía falta:** buscar el registro más chico **que contesta**, no el más chico. Lo del peso es cierto, y por eso convence.

## Las correctas que se les parecen

- **1** es correcta: las dos de `despues`, la 1 y la 5, ya están en `antes`.
- **2** es correcta y se parece a la 3: las dos hablan de lo que `tunel` no deja saber. La 2 dice «con esta captura no se sabe». La 3 convierte ese hueco en «no pasó». Que el puerto coincida ayuda a unir las dos capturas, pero para eso hay que tener `antes`.
- **4** es correcta: `equipo` ve solo los paquetes de `despacho`. El lugar explica el hueco, así que el hueco no informa.
- **6** es correcta: son el 7, el 9 y el 12 de `equipo`. `despues` también los tiene.
- **7** es correcta: el contador habla de lo que llegó a `wan0`. Los pesos van por el switch.
- **9** es correcta: 180 × 25 GB son 4.500 GB, y lo de la casa central está cifrado.
