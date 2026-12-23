# El informe de la semana siguiente

Caso ficticio. El taller de barriletes ya configuró su switch así:

```text
dhcp solo desde: 2
anuncios solo desde: 1, 9
aislar: 4, 5, 10
```

El martes siguiente, la captura de `mesa` (`192.168.70.20`, puerto 5) muestra siete paquetes. La lista de equipos es la de la práctica: `router` es la `.1` con `:01`, en el puerto 1; `respaldo`, `:03`, en el 9; `reparto`, `:02`, en el 2.

| N.º | Hora | De | Para | Mensaje |
| --- | --- | --- | --- | --- |
| 1 | 10:00 | `:01` | todos | ARP, aviso: la `.1` está en `:01` |
| 2 | 10:02 | `:6a` | `mesa` | ARP, respuesta: la `.1` está en `:6a` |
| 3 | 10:02 | `mesa` | `:6a` | Pedido de `mesa` a `203.0.113.9`, un sitio de afuera |
| 4 | 10:02 | `:01` | `mesa` | Respuesta de `203.0.113.9` a `mesa` |
| 5 | 10:05 | `:03` | todos | Anuncio de router: prefijo `2001:db8:70::/64` |
| 6 | 10:06 | `:02` | `mesa` | OFFER de `192.168.70.2`, con router `192.168.70.1` |
| 7 | 10:09 | `:01` | todos | ARP, aviso: la `.1` está en `:01` |

La tabla del switch dice que `:6a` entró por el puerto 7.

Alguien le pidió a un asistente un informe. El informe se escribió para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué paquete, qué renglón de la lista o qué caso alcanza. Para las correctas, escribí qué las sostiene. Se resuelve en papel.

> **Informe del martes**
>
> 1. El paquete 2 contradice la lista: la `.1` tiene que estar en `:01`.
> 2. El paquete 1 y el 7 vienen de `:01`. Que siga hablando después del 2 no encaja con que la hayan reemplazado por la placa `:6a`.
> 3. La respuesta del paquete 4 la entregó `:01`, así que `mesa` también le había mandado a `:01` el pedido del 3.
> 4. El filtro de DHCP y de anuncios estaba puesto y el paquete 2 llegó igual. Es lo esperable: ese filtro no mira ARP.
> 5. Sumar el puerto 7 a los aislados habría impedido que el paquete 2 llegara a `mesa`, que está en el 5.
> 6. El anuncio del paquete 5 no viene de `router`: contradice la lista, y el filtro tendría que haberlo descartado.
> 7. El paquete 6 coincide con la lista en la MAC, en el servidor y en el router que entrega.
> 8. El 2 fue a propósito: un equipo no contesta por la dirección de otro sin que alguien lo busque.
> 9. Ya se puede escribir que una MAC que no está en la lista contesta por la `.1`. Quién es y por qué, todavía no.

Con este informe se va a decidir qué hacer: lo que no corrijas, alguien lo va a creer.
