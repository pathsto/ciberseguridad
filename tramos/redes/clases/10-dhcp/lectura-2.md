# Con dirección, pero sin salida

## Qué viene en la respuesta

Tener dirección no alcanza para usar la red. El OFFER y el ACK traen varios datos, y cada uno contesta una pregunta distinta:

| Dato | Dónde viene | Para qué lo usa el equipo |
| --- | --- | --- |
| Dirección | campo `yiaddr` («tu dirección») | Para decir quién es |
| Máscara | opción 1 | Para saber quién está en su red. `255.255.255.0` es el prefijo `/24` |
| Router | opción 3 | Para saber a quién darle lo que va a otra red. Es su *default gateway* |
| Servidores DNS | opción 6 | Para saber a quién preguntarle qué dirección tiene un nombre |
| Duración | opción 51 | Para saber hasta cuándo puede usar la dirección |
| Servidor | opción 54 | Para saber quién se la dio |

La dirección va siempre en el mismo lugar del mensaje. Lo demás son **opciones**: una lista en la que cada elemento dice su código, cuántos bytes ocupa el valor y el valor. Por ejemplo, este router, en hexadecimal:

```text
03   04   0a 28 00 01
│    │    └── el valor: 10.40.0.1
│    └─────── el valor ocupa 4 bytes
└──────────── opción 3: router
```

El largo cuenta los bytes del valor, no los elementos: si hay dos routers, dice `08`. La lista termina con un byte `ff`. Si una opción no está, ese dato **no se entregó**, y el mensaje no trae ningún error.

## Un caso resuelto: qué dato falló

Volvamos a la veterinaria. La red es `10.40.0.0/24` y su router es `10.40.0.1`. `recepcion` recibió `10.40.0.114/24`. Imprime en `10.40.0.30`. No llega a los turnos, en `10.40.7.20`, ni a `203.0.113.50`, un sitio de afuera, aunque use el número.

1. **¿Recibió algo?** Sí: tiene una dirección de esta red. El intercambio terminó y el servidor funciona.
2. **¿Llega a un vecino?** Sí, imprime. La dirección y la máscara sirven para eso. La máscara puede estar mal igual.
3. **¿Llega por número a otra red?** No, a ninguna. Para salir hace falta un dato más: el router. **Ahí está el problema.**
4. **¿Y el DNS?** Todavía no se puede saber. Sin salida, un nombre también falla, aunque el servidor DNS conteste bien.

Falta mirar qué router recibió. Hay tres casos:

- **No recibió ninguno.** No hay ruta: el programa ve un error enseguida.
- **Una dirección que nadie tiene.** Pregunta por ARP, nadie contesta y falla al rato.
- **La dirección de un equipo que no es router.** El equipo recibe los paquetes y no los reenvía. Suele verse como una espera larga.

El tercero es fácil de provocar. `dnsmasq`, un servidor DHCP muy usado, entrega **su propia dirección** como router si no se le escribe otra. Cuando corre en el router, anda bien. Si corre en otro equipo, hay que decirle cuál es el router.

## Dos síntomas que no hay que mezclar

«No hay internet» puede ser dos cosas muy distintas:

| | No recibió nada | Recibió un dato malo |
| --- | --- | --- |
| Dirección | Ninguna, o una `169.254.x.x` | Una de esta red |
| Vecinos | En general, no llega a los que tienen direcciones de esta red | En general, llega |
| En una captura del cliente | DISCOVER que se repite, sin ACK | El intercambio completo |
| Dónde seguir | Si el pedido llega al servidor, y si le quedan direcciones | Qué dice cada opción del ACK |

`169.254.0.0/16` es un rango especial. Algunos equipos se ponen solos una dirección de ahí cuando nadie les entrega una. Les sirve para hablar con otros equipos del mismo cable que hagan lo mismo, y ningún router la reenvía. No la repartió ningún servidor: dice que el equipo no obtuvo su configuración, no por qué.

## Para completar: la distribuidora

Caso ficticio. La red es `10.60.4.0/23`, de `10.60.4.0` a `10.60.5.255`. El router es `10.60.4.1` y el servidor DNS, `10.60.4.9`, que no reenvía paquetes. Hay una impresora en `10.60.5.70`, un servidor de facturas en `10.60.20.8`, que está en otra red, y un sitio de afuera. Tres equipos recibieron esto:

| Equipo | Dirección | Router | DNS | No llega a… porque… |
| --- | --- | --- | --- | --- |
| `ventas` | `10.60.4.71/23` | `10.60.4.1` | `10.60.4.9` | Llega a todo |
| `compras` | `10.60.4.72/23` | `10.60.4.9` | `10.60.4.9` | Las facturas y el sitio, porque… |
| `reparto` | `10.60.4.73/16` | `10.60.4.1` | `10.60.4.9` | … |

Completá las dos que faltan. Para `reparto`, escribí primero qué direcciones cree que están en su red, y después compará eso con cada destino.

> **Fuente:** los campos y las opciones, de los §§2 y 4.3.1 de [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) y de los §§3.2, 3.3, 3.5, 3.8, 9.2 y 9.7 de [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html). Qué entrega `dnsmasq` por defecto, de `--dhcp-option` en [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html). El rango `169.254.0.0/16`, de los §§1, 2.6.2 y 2.7 de [RFC 3927](https://www.rfc-editor.org/rfc/rfc3927.html). El error cuando no hay ruta, de [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html). Todo eso solo se enlaza. Los casos y las tablas son propios.
