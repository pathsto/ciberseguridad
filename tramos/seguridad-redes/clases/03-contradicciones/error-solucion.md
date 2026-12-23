# Solución: el informe de la semana siguiente

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. La ida y la vuelta se entregan por separado.** **Evidencia:** el paquete 3 va dirigido a `:6a`. **Prueba mínima:** leer su columna «Para». Que haya vuelto una respuesta muestra que el pedido llegó afuera, así que algo lo pasó después de `:6a`. Pudo pasárselo a `:01`, y eso no cambia a quién se lo mandó `mesa`. **Qué hacía falta:** mirar a quién va cada trama, sin deducirlo de la otra. Es la que más importa: «hubo respuesta, así que anda bien» tranquiliza justo cuando hay un equipo en el medio.

**6. `respaldo` está en la lista para eso.** **Evidencia:** `:03` es el router de reserva, que también anuncia, y el prefijo es el previsto. **Prueba mínima:** buscar `:03` en la lista y el puerto 9 en `anuncios solo desde: 1, 9`. El filtro hizo lo que tenía que hacer. **Qué hacía falta:** comparar con la lista, no con la idea de que el router es uno solo.

**8. Un paquete no trae la intención.** **Evidencia:** en la práctica, una máquina vieja con la dirección puesta a mano contestó por `planos` sin que nadie lo buscara. **Prueba mínima:** ese caso alcanza, porque la afirmación dice que no puede pasar. Un router hogareño que viene de fábrica con la misma dirección haría lo mismo. Puede haber sido a propósito; el paquete 2 no lo muestra. **Qué hacía falta:** separar lo que pasó de por qué pasó.

## Las correctas que se les parecen

- **1** es correcta: compara la pareja del paquete con la de la lista.
- **2** es correcta: si la placa se hubiera reemplazado, `:01` no volvería a aparecer. No dice qué es `:6a`; solo descarta una explicación.
- **4** es correcta. Se parece a la 6, porque habla del mismo filtro: mira ofertas y anuncios, y una respuesta de ARP no es ninguna de las dos.
- **5** es correcta: el 5 ya está aislado, y dos puertos aislados no se hablan. A los que no están aislados, como el router, `:6a` les seguiría llegando.
- **7** es correcta: son las tres cosas que hay que comparar en una oferta.
- **9** es correcta. Se parece a la 8, pero se queda en lo que muestran los paquetes.
