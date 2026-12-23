# Solución: la memoria del filtro

Las equivocadas son la **3**, la **5** y la **8**. Las pruebas se corrieron con `red.py`, en `labs/15-una-red-que-se-comprueba`. Calculan con archivos: muestran lo que las reglas dicen, no una red.

## Las tres equivocadas

**3. Un rechazo no lo mandó este filtro.** Las reglas de la carpintería descartan con `drop`, que no contesta nada. Con ellas puestas, quien intenta la fila 10 tiene que quedar **sin respuesta**. Si dio «rechazada», el pedido llegó a `banco`, y `banco` contestó que nadie escucha en el 22. Entonces las reglas cargadas ese día no eran estas, o no estaban cargadas. **Prueba mínima:** una copia de `red.txt` sin la línea `escucha banco tcp *:22`, y `probar` desde `sierra` a `banco`, TCP 22, por IPv4. Con `ejemplo/reglas.nft` da «sin respuesta»; con `-`, «rechazada». **Qué hacía falta:** preguntar quién mandó el «no». La anotación describe una red donde ese pedido cruza: sin filtro, o con otras reglas.

**5. Las consultas de DNS también van por TCP.** Lo dice el §4.1.3: «DNS lookups can occur on UDP port 53 or TCP port 53». Y lo pide la tabla: las filas 2 y 3 dicen UDP **y** TCP. **Prueba mínima:** una copia de las reglas sin esas dos líneas, y `revisar`. No se cumplen las filas 2 y 3, por IPv4 y por IPv6. **Qué hacía falta:** comparar con la tabla y no con la costumbre. Es una falla que tarda en notarse, porque la mayoría de las consultas anda.

**8. Habla del perímetro.** El §4.1.1 dice que las direcciones privadas no tienen que cruzar el «network perimeter», el borde con internet. El router de la carpintería une tres redes de adentro, y las tres usan `10.51.x.x`. **Prueba mínima:** una copia con `ip saddr 10.0.0.0/8 drop` como primera regla de `forward`, y `revisar`. No se cumplen las filas 1, 2 y 3 por IPv4. Por IPv6 siguen, porque la regla no lo mira. **Qué hacía falta:** leer la oración completa, hasta dónde se aplica.

## Las correctas que se les parecen

- **2** es correcta y se parece a la 3: las dos cuentan una prueba que falló. La 2 tiene su control, el mismo pedido sin reglas, y por eso puede decir quién lo frenó. Habla solo de IPv4, que es lo que se probó.
- **4** es correcta y se parece a la 8: las dos citan la guía. La 4 dice lo que el §4.1 **no** trae. Reconocer respuestas con una tabla de estado está en el §2.1.2.
- **1** es correcta: ninguna regla de `forward` acepta ese pedido, y la política lo descarta en las dos familias.
- **6** es correcta: la regla de IPv6 es otra y conserva su interfaz. Con la copia, `revisar` da una sola línea: la fila 8, IPv4, pasa y no tenía que pasar.
- **7** es correcta: el primer pedido lo acepta la regla de la fila 1; el otro lo descarta la política.
- **9** es correcta: están en la misma red y sus paquetes no cruzan el router. Si hay que separarlas, van en redes distintas o cada una lleva su filtro.

La **3** es la que más conviene recordar. Un «no» puede ser la prueba de que el filtro anda o la prueba de que no estaba.
