# Las notas del cambio

Caso ficticio. Quien ordenó los accesos remotos de la quesería dejó estas notas. La red es la de las lecturas: `sabina` (`10.34.99.2`), `distribuidor` (`10.34.99.3`) y `refugio` (`10.34.99.4`, con la red `10.34.50.0/24` detrás) entran por el túnel. En `servicios` están `recetas` (`10.34.30.11`), `camaras` (`10.34.30.12`), `pedidos` (`10.34.30.13`) y `puente` (`10.34.30.20`), que tiene SSH. Los archivos están en `quesos/`, en el laboratorio:

- `wg0.conf`, el túnel en el router, tal como se cargó;
- `abierto.nft`, el primer filtro, que aceptaba todo lo que entra por `wg0`;
- `filtro.nft`, el de ahora, con una regla por persona.

A `puente` entra desde afuera el técnico de las cámaras. Su línea en `authorized_keys` empieza así:

```text
restrict,port-forwarding,permitopen="10.34.30.12:8080",command="/usr/bin/false"
```

**Tres de las nueve notas están equivocadas.**

Para cada una, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un paquete o una conexión, qué esperás y, si lo corriste, qué dio. Para las correctas, escribí qué la sostiene.

Las pruebas se corren así, desde la carpeta del laboratorio. La segunda termina con la configuración del túnel y el filtro que querés usar:

```sh
python3 tunel.py entra quesos refugio 10.34.99.4
python3 tunel.py conecta quesos distribuidor 10.34.99.3 10.34.30.13 8443 quesos/wg0.conf quesos/filtro.nft
```

> **Notas del cambio**
>
> 1. Con el primer filtro, el distribuidor podía abrir una conexión con `recetas`. El túnel no lo frenaba, porque el origen era el suyo.
> 2. Si llega un paquete con la clave del refugio y origen `10.34.50.77`, lo descarta el túnel: en la lista de equipos no hay ninguno con esa dirección.
> 3. Si el distribuidor manda un paquete con la dirección de Sabina hacia `camaras`, no pasa, aunque la regla de Sabina lo permitiría.
> 4. En la notebook del distribuidor puse `AllowedIPs = 10.34.30.13/32`. Aunque caiga en otras manos, no llega a `recetas`, ni con el primer filtro.
> 5. Una regla sin `iifname "wg0"`, que mire solo la dirección de Sabina, también la cumpliría un paquete que entre por `afuera` con esa dirección escrita.
> 6. El router anotó hoy una sola conexión del técnico, a `puente`, puerto 22. Entonces hoy no usó ningún otro servicio.
> 7. Si el técnico pide redirigir un puerto hacia `pedidos`, `puente` lo rechaza, aunque los dos equipos estén en la misma red.
> 8. Al probar la baja de Sabina, primero saqué solo su regla del filtro. Una conexión que ya estaba abierta siguió andando.
> 9. Para dar de baja a Sabina no hizo falta cambiar la configuración del distribuidor ni la del refugio: el único peer de cada uno es el router.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
