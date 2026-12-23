# Solución: la guía para servicios chicos

Las equivocadas son la **2**, la **6** y la **7**.

## Las tres equivocadas

**2. Un techo no da permiso.** `CapabilityBoundingSet=` dice qué capabilities puede llegar a tener el servicio. No le entrega ninguna. **Evidencia y prueba mínima:** una unidad con `User=` y esa línea sola: el registro muestra `Permission denied` al abrir el puerto 80. **Qué hacía falta:** `AmbientCapabilities=CAP_NET_BIND_SERVICE`, que la da. El techo se agrega además, para que no tenga otras.

**6. `restart` puede volver antes de que el programa falle.** Con el tipo de servicio por defecto, systemd lo da por arrancado apenas lanza el proceso. **Evidencia y prueba mínima:** el paso 1 de la práctica: `restart` no mostró nada y el servicio no contestaba. Se ve con `systemctl status` y con un pedido. **Qué hacía falta:** mirar si corre y hacerle un pedido. Y para que la unidad nueva valga, `daemon-reload` antes.

**7. Escribir y leer se frenan por separado.** Con `ProtectSystem=strict`, la carpeta no se puede cambiar y se puede leer. **Evidencia y prueba mínima:** la sonda del paso 6: `escribir-comun` da `no` y `leer-pagos`, `sí`, con todo el árbol en solo lectura. O, en la misma carpeta: `escribir-etc` da `no` y `leer-passwd`, `sí`. **Qué hacía falta:** una prueba para cada cosa, y tapar con `InaccessiblePaths=` lo que no tiene que leer.

## Las correctas que se les parecen

- **1** es correcta: `disable` cambia lo que pasa al encender, no lo que corre ahora. Es la segunda fila de la tabla de la parte 2.
- **3** es correcta y va con la 2: el 8080 no es menor que 1024, y sin nada que dar, el techo puede ser «ninguna».
- **4** es correcta: escribe en un `/tmp` propio. Los demás programas ven el suyo.
- **5** es correcta: es la salida F. El puntaje lee la configuración y no sabe qué carpeta importa.
- **8** es correcta: el guion hace que systemd saltee una ruta que no existe. Es la salida D.
- **9** es correcta: la cuenta propia saca los poderes de root. Lo que está abierto a todas sigue abierto para esta.

Los atajos no sirven acá: las equivocadas no son las más largas, dos hablan de comandos o directivas que aparecen también en afirmaciones correctas y la 6 no tiene ninguna parecida.
