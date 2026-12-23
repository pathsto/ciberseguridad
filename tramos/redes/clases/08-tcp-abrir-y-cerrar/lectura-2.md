# Aceptada, rechazada o sin respuesta

## Tres finales para el mismo `connect`

El estudio llama a `connect` y manda un SYN. Puede pasar una de estas tres cosas:

| Vuelve | `connect` | Python muestra |
| --- | --- | --- |
| Un SYN+ACK | termina bien | nada: sigue la línea siguiente |
| Un RST | falla enseguida | `ConnectionRefusedError` |
| Nada | espera | `TimeoutError`, cuando se cumple el plazo |

**Aceptada.** Había un socket en `LISTEN` y las dos direcciones del camino andan: el SYN llegó y el SYN+ACK volvió.

**Rechazada.** El SYN llegó a un equipo donde nadie escucha en ese puerto. Su kernel contesta con un **RST**. Es la regla general: si llega un segmento para una conexión que no existe, se contesta con un RST. Fijate en lo que prueba, si no hay filtros en el camino: el equipo está encendido y **la ida y la vuelta andan**. Un rechazo es una respuesta.

**Sin respuesta.** No volvió nada. El kernel insiste por su cuenta un rato y después abandona. En Linux, con los valores habituales, tarda unos dos minutos. Por eso el programa pone su propio plazo con `settimeout`.

A veces hay un cuarto resultado, `Network is unreachable` o `No route to host`: no hay ruta en tu propio equipo, el equipo buscado está en tu red y nadie contestó por él, o llegó un aviso de ICMP. Habla del camino o de un equipo que falta, no del programa.

## Un filtro puede hacerse pasar por cualquiera

Un equipo de filtrado puede contestar con un RST, o descartar en silencio, aunque el programa esté abierto. Si puede haber uno en el medio, «rechazada» dice que *alguien* rechazó, y nada más.

## Cuando falta la vuelta

El SYN+ACK es un paquete nuevo, de la fonoteca hacia el estudio. En la clase 4 viste que la vuelta se decide aparte: usa las tablas del otro extremo. Supongamos que a la fonoteca le falta esa ruta:

```text
estudio                       r1                      fonoteca
   |------- SYN ------------->|------- SYN ------------->|   llegó
   |                          |                          |   no tiene ruta para contestar
   |   (silencio)             |                          |
```

El programa de la fonoteca está abierto, el equipo está encendido y el SYN **llegó**. En el estudio solo hay silencio. Si la fonoteca estuviera desenchufada, `r1` preguntaría por ella sin respuesta y podría avisarle al estudio, por ICMP, que ese equipo no aparece (*Host unreachable*). Ese aviso separa los dos casos, si llega. Si no llega, se ven iguales.

¿Y si además el puerto estuviera cerrado? El RST también es un paquete y también necesita una ruta. **Sin vuelta no hay rechazo**: hay silencio. Un timeout no distingue un programa abierto de uno cerrado.

## Qué muestra `ss` en cada extremo

En el estudio, mientras espera, hay una conexión en `SYN-SENT`. Eso solo dice que salió el SYN y no volvió nada.

En la fonoteca, uno espera ver `SYN-RECV`. Puede aparecer o no:

- **Si la fonoteca no tiene ninguna ruta hacia el estudio**, Linux descarta el intento sin guardarlo. `ss` muestra `LISTEN` y nada más, igual que si el SYN no hubiera llegado.
- **Si tiene una ruta, pero la respuesta se pierde más adelante**, el SYN+ACK sale y aparece `SYN-RECV`. Si un router avisa por ICMP que no hay ruta, Linux borra ese intento.

Entonces, ver `SYN-RECV` prueba que el SYN llegó. **No verlo no prueba que no haya llegado.** Lo que decide es una captura en la interfaz de la fonoteca: ahí se ve entrar el SYN aunque el kernel lo descarte después.

## Para completar

Cuatro intentos, sin filtros. Completá lo que falta antes del chequeo:

| En la fonoteca | Vuelta | El estudio ve | `ss` en el estudio, mientras tanto |
| --- | --- | --- | --- |
| El programa escucha | anda | … | `ESTAB` |
| Nadie escucha | anda | rechazada, porque… | nada: el intento ya terminó |
| El programa escucha | falta | … | … |
| Nadie escucha | falta | … | … |

¿Qué dos filas no se pueden separar desde el estudio? ¿Qué mirarías, y en qué equipo?

> **Fuente:** cuándo se contesta con un RST, del §3.5.2 del [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html). Cuánto insiste Linux, de `tcp_syn_retries` en la [documentación del kernel](https://docs.kernel.org/networking/ip-sysctl.html): 131 segundos con los valores por defecto del kernel más nuevo. Que el intento se descarta si no hay ruta para contestar, de la función `tcp_conn_request` en [net/ipv4/tcp_input.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_input.c), y que un aviso de ICMP lo borra, de `tcp_v4_err` y `tcp_req_err` en [net/ipv4/tcp_ipv4.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_ipv4.c), versión 6.12. Que un router puede avisar que no hay ruta o que un equipo no aparece, de «Destination Unreachable» en el [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html). Solo se enlazan. El caso, el diagrama y las tablas son propios.
