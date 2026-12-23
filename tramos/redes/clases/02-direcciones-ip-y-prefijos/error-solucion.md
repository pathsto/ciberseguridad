# Solución: las notas de Tomás

Las equivocadas son la **2**, la **5** y la **7**. Las líneas de Python se corrieron con Python 3.14; antes de cada una hace falta `from ipaddress import ip_interface, ip_network`.

## Las tres equivocadas

**2. Con /22 están en la misma red.** De los 22 bits, 16 son los dos primeros números y 6 salen del tercero. Quedan 2 para el equipo: las redes empiezan cada 4, en 8, 12, 16… El 8 y el 11 están en la que va de `10.4.8.0` a `10.4.11.255`. **Evidencia:** 8 es `00001000` y 11 es `00001011`; sus primeros seis bits son iguales. **Prueba mínima:** `ip_interface('10.4.8.20/22').network == ip_interface('10.4.11.20/22').network` da `True`. **Qué hacía falta para darse cuenta:** no leer «número distinto» como «red distinta». Eso vale solo cuando el corte cae justo entre dos números.

**5. No vale en los dos sentidos.** Cada equipo usa su propio prefijo. **Evidencia:** la computadora y la impresora de la lectura 2. Con `192.168.10.20/24` y `192.168.10.200/25`, la primera ve a la segunda en su red, y la segunda no ve a la primera. **Prueba mínima:** `ip_interface('192.168.10.200/25').ip in ip_interface('192.168.10.20/24').network` da `True`, y con las dos direcciones cambiadas de lugar da `False`. **Qué hacía falta:** preguntar «¿según quién?». La afirmación sería cierta si agregara «y las dos tienen el mismo prefijo».

**7. Hay lugar, pero no empieza donde hace falta.** De `.96` a `.159` hay 64 direcciones, justo las de una /26. Pero una /26 empieza en un múltiplo de 64, y 96 no lo es. Las dos que tocan ese lugar son `.64/26` y `.128/26`, y a cada una le falta la mitad. **Evidencia:** 96 es `01100000` y 159 es `10011111`: difieren en el primer bit, así que no comparten los primeros 26 de la dirección. **Prueba mínima:** `ip_network('192.168.40.96/26')` da un error, `192.168.40.96/26 has host bits set`. **Qué hacía falta:** comprobar la alineación además de la cantidad. Ahí entran dos redes /27, en `.96` y en `.128`.

## Las correctas que se les parecen

- **1** usa el mismo razonamiento que falta en la 2: busca dónde empieza y dónde termina la red, y se fija si las dos direcciones están adentro.
- **3** es correcta: 32 menos la de red y la de broadcast son 30, y una es del router.
- **4** es correcta: la red es `10.4.8.0/22` y su broadcast, `10.4.11.255`. Que un número termine en 255 no dice nada si no se mira el prefijo.
- **6** se parece a la 5, pero no promete una regla: dice que puede pasar y da un caso. `10.4.1.9` está entre las 256 direcciones que ve el primero, y `10.4.1.5`, entre las 16 que ve el segundo.
- **8** es correcta: ninguna de las cuatro condiciones prohíbe los huecos. A diferencia de la 7, no dice que en cualquier hueco entre cualquier red.
- **9** es correcta: decide la cuenta de cada equipo, no el cable. No tiene el defecto de la 5, porque no supone qué concluye el otro.

Buscar «una equivocada por par» no alcanza: la 3 y la 4 son las dos correctas, y la 7 no tiene pareja.
