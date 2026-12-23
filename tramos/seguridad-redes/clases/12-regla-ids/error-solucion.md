# Solución: la nota de traspaso

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Que la regla calle no dice qué se pidió.** **Evidencia:** la captura 3 es una conexión TLS al puerto 8443. `leer.py` muestra solo bytes que no se leen como texto, y el `eve.json` trae un evento `tls`, con el nombre del servidor, y ninguno de `http`. **Prueba mínima:** buscar en el registro de pedidos del propio `pedidos` lo que recibió por el 8443 a las 14:15 UTC. Puede figurar la ruta vieja o cualquier otra: con la captura sola no se sabe. **Qué hacía falta:** separar «no lo vi» de «no pasó».

**6. La regla coincidió con el comienzo de otra ruta.** **Evidencia:** el campo `url` del aviso dice `/interno/respaldo-guia`, y la respuesta es una página que explica dónde se piden ahora las copias. `startswith` pide que la ruta empiece así, no que termine ahí. **Prueba mínima:** leer la captura 7 o el campo `url`. **Qué hacía falta:** ir del aviso al pedido, en lugar de leer solo el texto de `msg`.

**8. Leer una captura no frena nada.** **Evidencia:** esos paquetes ya viajaron; el archivo es una copia. En la parte 5, la regla con `drop` sobre un archivo da `allowed`. **Prueba mínima:** buscar en la captura 2 la respuesta de `pedidos`, con código 200: el pedido llegó y fue contestado. **Qué hacía falta:** preguntar dónde está el programa, además de qué dice la regla.

## Las que se sostienen y se les parecen

- **1** es correcta: B avisa en la 2 y la 6; C, en la 2 y la 5. Son dos avisos cada una, y B está mal.
- **2** es correcta: el aviso dice `10.12.2.20:80 -> 10.12.1.14:40112`. El texto estaba en la respuesta.
- **4** es correcta. El 404 dice que esa página no está en ese puerto, no que nadie la haya pedido.
- **5** es correcta, y es la otra cara de la 8: el campo habla de lo que hizo Suricata.
- **7** se parece a la 3, porque en las dos C calla. Pero acá la causa está a la vista: `leer.py` muestra el pedido y dice que la apertura no está en la captura.
- **9** es correcta: la 7 lo muestra.
