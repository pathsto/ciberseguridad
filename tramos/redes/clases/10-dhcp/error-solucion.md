# Solución: las notas de la veterinaria

Las equivocadas son la **2**, la **6** y la **9**. Las pruebas con `dhcp.py` se corrieron. Las que usan una red de verdad salen de la documentación y **no se corrieron**.

## Las tres equivocadas

**2. La máscara cambia para qué destinos se usa el router, no lo anula.** Con `255.255.0.0`, `recepcion` cree que todo `10.40.x.x` está en su cable. Pierde a turnos, que empieza así, y sigue usando el router para lo demás. **Evidencia:** la variante c de la parte 3. **Prueba mínima:** `python3 dhcp.py probar redes/variante-c.txt recepcion`. El sitio de afuera, `203.0.113.50`, dice `LLEGA`, y turnos, `NO LLEGA`. **Qué hacía falta:** comparar cada destino con el prefijo recibido, en lugar de decidir por todos a la vez.

**6. A las 4 horas empieza a pedir, no vence.** Es T1, la mitad del préstamo. `recepcion` insiste, a las 7 horas les pide a todos y recién a las 8 deja de usar la dirección. **Evidencia:** el §4.4.5 del RFC 2131. **Prueba mínima:** `python3 dhcp.py tiempos 8h 3h 5h`. A las 4 horas dice «sin respuesta, sigue usando la dirección», y a las 5 h 30 min renueva. El programa aplica la regla del documento. En una red se comprueba apagando el servidor propio y mirando la dirección después de T1. **Qué hacía falta:** separar tres momentos: pedir, pedirles a todos y vencer.

**9. El servidor no avisa los cambios.** `recepcion` conserva lo que recibió hasta que vuelve a pedir: porque se la hace pedir o porque llega T1. **Evidencia:** en el intercambio, los datos viajan en las respuestas a un pedido del cliente. **Prueba mínima:** en una copia de `redes/veterinaria.txt`, que ya tiene el router corregido, agregá `tiene recepcion 10.40.0.114/24 router 10.40.0.2 dns 10.40.0.2` y corré `probar`. Turnos sigue en `NO LLEGA`. Al borrar esa línea, llega. **Qué hacía falta:** preguntar cuándo le llega el dato nuevo al equipo, y no solo si está bien escrito.

## Las correctas que se les parecen

- **1** es correcta. Un broadcast se queda en su red, y el equipo que lo reenvía es el *relay agent*.
- **3** es correcta. A un vecino se le entrega directo: el router no interviene. Se parece a la 2 porque las dos hablan de qué anda y qué no, y esta no concluye de más.
- **4** es correcta. Es lo que dice el manual de `dnsmasq`, y en esta red el servidor no reenvía. Si el servidor y el router fueran el mismo equipo, ese valor estaría bien.
- **5** es correcta: escribir el número evita la consulta. El «puede» importa, porque turnos además tiene que estar andando. Es la variante d.
- **7** es correcta. Los dos casos usan solo esos mensajes. Los distingue el origen del REQUEST: `0.0.0.0` si recordaba la dirección, la suya propia si estaba renovando.
- **8** es correcta y es la más prudente: dice qué se sabe y qué falta averiguar.

Los atajos no sirven acá: las equivocadas no son las más largas de la lista, y la 5, que habla de un solo dato malo igual que la 2, es correcta.
