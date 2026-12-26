# Solución: las notas para la próxima función

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. La lista decide el primer pedido, no el último.** `red.abrir` sigue las redirecciones, y la dirección nueva la escribe la respuesta. **Evidencia:** en la parte 3, con la lista puesta, el enlace J se conectó a `192.31.196.10` y después a `127.0.0.1`. **Prueba mínima:** volver a poner `red.abrir` y pedir la ficha `https://fichas.repuestos.example/vieja`: `adentro` deja de estar vacío. **Qué hacía falta para darse cuenta:** preguntarse quién elige cada destino, no solo el primero.

**6. Los 10 segundos de `conectar` valen para cada espera.** `lenta.example` manda un pedazo cada 4 segundos, así que ninguna espera llega a 10. **Evidencia:** en la parte 5, antes de agregar el tope, ya le pasábamos 10 a `conectar` y la prueba de la página lenta fallaba. **Prueba mínima:** borrar la cuenta y correr esa prueba: tarda 120 segundos de la simulación. **Qué hacía falta:** distinguir cuánto se espera cada vez de cuánto se tarda en total.

**8. Un pedido a la propia máquina no pasa por el router.** El enlace B va a `127.0.0.1`, y ese pedido no sale del servidor. **Evidencia:** la lectura 3, «Qué agrega la red», y la definición de `127.0.0.1`. **Prueba mínima:** con el servidor desconectado de la red, un programa que corre en él sigue llegando a otro de la misma máquina por `127.0.0.1`. Esta no se ve en la simulación, que no tiene router. **Qué hacía falta:** seguir el camino del pedido y ver dónde está el filtro. Con el enlace C la nota sería cierta: ese equipo está del otro lado.

## Las correctas que se les parecen

- **1** habla de la lista, como la 3. La lista sirve para lo que decide: con qué nombre se empieza.
- **2** es correcta: la salida de `direcciones.py` lo muestra.
- **4** es correcta. La página es pública, y la conexión fue a la dirección revisada.
- **5** es correcta. La regla rechaza el nombre antes de conectarse. Un programa que usara solo las direcciones públicas tampoco iría adentro, pero no es lo que hace este.
- **7** es correcta. Donde hay lista, conviene; acá no se puede escribir.
- **9** es correcta. Conectarse al proveedor era lo pedido. La 3 dice que alcanza con eso, y el segundo salto es el problema.
