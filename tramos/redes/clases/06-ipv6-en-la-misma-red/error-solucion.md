# Solución: las notas de la imprenta, ahora con IPv6

Las equivocadas son la **3**, la **6** y la **7**. Las pruebas con `red6.py` se corrieron. Lo que es de Linux o de un filtro sale de la documentación y **no se corrió**.

## Las tres equivocadas

**3. El `%` nombra la interfaz propia, no la del otro.** El plotter sí tiene una `eth0` en el taller, y no importa: quien manda es `r1`, y su interfaz hacia el taller es `eth1`. Con `%eth0`, `r1` pregunta en el mostrador. **Evidencia:** el dibujo de la lectura 2, y el §6 del RFC 4007, que dice que ese dato vale solo dentro de cada equipo. **Prueba mínima:** `python3 red6.py probar redes/imprenta.txt r1 fe80::200:5eff:fe00:5330%eth0`. Dice `nadie en el cable mostrador tiene fe80::200:5eff:fe00:5330` y `NO LLEGA`. Con `%eth1`, `LLEGA`. **Qué hacía falta:** preguntarse en qué equipo se escribe la orden antes de elegir la interfaz.

**6. Una interfaz puede tener varias globales.** La caja sola tiene dos: la estable y la temporal. Además, la temporal cambia con los días. **Evidencia:** la lista de direcciones de la parte 3. **Prueba mínima:** `python3 red6.py direcciones redes/imprenta.txt caja`, que muestra dos con el prefijo `2001:db8:10::/64`. Eso alcanza para refutar el «son de dos equipos», porque muestra que pueden ser de uno. No prueba que en ese registro lo sean: para saberlo hace falta otro dato, como el usuario o la tabla de vecinos de `r1` en ese momento. **Qué hacía falta:** notar una costumbre de IPv4 trasladada sin mirar.

**7. Traducir y filtrar son dos cosas.** El router puede reenviar sin traducir y, aun así, tener una regla que deje pasar las respuestas a lo que empezó adentro y frene lo que empieza afuera. **Evidencia:** la lectura 4 y el §2.2 del RFC 4864: la protección que se le atribuye a NAT viene de recordar qué conexiones salieron, y eso lo da también un filtro. **Prueba mínima:** `red6.py` no tiene filtros, así que acá no se puede mostrar. Haría falta una red propia con una regla así en el router y dos intentos: uno que empiece adentro, que tiene que andar, y uno que empiece afuera, que no. **Qué hacía falta:** separar «se lo puede nombrar» de «se lo deja entrar». La primera frase de la nota suele ser cierta; lo que no se sigue es el «entonces».

## Las correctas que se les parecen

- **1** es correcta: `python3 red6.py escribir 2001:db8:0:0:5::7` da la forma fija de la nota. Distingue entre una dirección válida y la forma recomendada.
- **2 y 4** hablan de link-local, como la 3, y las dos dicen bien de quién es cada cosa. En la 2 la dirección la armó la caja sola. En la 4, `r1` y la caja comparten el mostrador: el siguiente salto tiene que ser un vecino.
- **5** es correcta y prudente: dice qué falla, el nombre, y qué queda sin probar. Con la dirección escrita, el mismo pedido anda.
- **8** es correcta y se parece a la 6: las dos leen direcciones de un registro. La diferencia es que la 8 pide comparar antes de afirmar.
- **9** es correcta y se parece a la 7, porque habla de filtros. No dice que no se pueda filtrar IPv6: dice qué no se puede cortar.

Los atajos no sirven acá: la nota más corta, la 2, está bien. Y de las tres que hablan de link-local, solo una falla.
