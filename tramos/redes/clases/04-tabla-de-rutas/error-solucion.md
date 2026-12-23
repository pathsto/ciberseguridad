# Solución: las notas de la imprenta

Las equivocadas son la **3**, la **5** y la **8**. Las pruebas con `rutas.py` se corrieron. Las que usan comandos de Linux salen de la documentación y **no se corrieron**.

## Las tres equivocadas

**3. No hay un segundo intento.** El equipo elige la fila más larga que incluye al destino y manda el paquete hacia ahí. La tabla no dice si el router está encendido. Mientras la fila siga, la más corta no entra en juego. **Evidencia:** el enlace viejo de la lectura 2: la guillotina queda incomunicada aunque la fila `192.168.20.0/24` sirva. **Prueba mínima:** `python3 rutas.py recorrer redes/vivero.txt mostrador camara`. En `r1` hay una `/24` que lleva al lugar correcto, y el paquete igual va hacia el router que ya no está. **Qué hacía falta:** separar «qué fila elige» de «si esa fila sirve». Una fila más corta sirve de respaldo solo si la larga **desaparece** de la tabla.

**5. La respuesta no desanda el camino.** Es un paquete nuevo, con otro destino, y el primero que decide es el plotter, con su tabla. **Evidencia:** las variantes A y C de la parte 3: el pedido llega y la respuesta no. **Prueba mínima:** `python3 rutas.py recorrer redes/imprenta-a.txt caja plotter`: la ida dice `LLEGA` y la vuelta, `NO LLEGA`. **Qué hacía falta:** hacer para la vuelta la misma cuenta que para la ida, desde el otro extremo.

**8. El siguiente salto tiene que ser un vecino.** La caja está conectada solo a `192.168.10.0/24`. Para `10.0.0.2` no tiene cómo entregar una trama: esa dirección está del otro lado de `r1`. **Evidencia:** la única interfaz de la caja y el prefijo de su red. **Prueba mínima:** `python3 -c "import ipaddress as i; print(i.ip_address('10.0.0.2') in i.ip_network('192.168.10.0/24'))"` da `False`. En Linux, `ip route add` tendría que rechazar esa fila, y no se corrió. **Qué hacía falta:** preguntar a qué redes está conectado el equipo que recibe la fila, no si el router existe.

## Las correctas que se les parecen

- **1 y 2** son dos correctas sobre la misma regla. La 2 no la contradice: la ruta por omisión tiene largo cero, y por eso queda para el final.
- **4** es correcta y se parece a la 5. La diferencia es la evidencia: una respuesta recibida prueba los dos viajes, y un pedido recibido prueba uno. Además se limita a esas dos direcciones, porque una fila más larga puede tratar distinto a otra del mismo taller.
- **6** es correcta: quitar una fila no toca a las demás. Los vecinos de la caja entran en `192.168.10.0/24`, que sigue ahí.
- **7** es correcta: contestar un `ping` a su propia dirección no es reenviar. El «puede» importa: tiene que haber una fila para la respuesta, y acá está la conectada.
- **9** es correcta y es la más prudente. La captura descarta un corte en la ida, pero el plotter puede tener su ruta y no contestar esos pedidos.

Los atajos no sirven acá: el primer par es de dos correctas y las equivocadas no son las más largas de la lista.
