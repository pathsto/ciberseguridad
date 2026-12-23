# ¿Falló el nombre, la conexión o el servidor?

## Tres momentos, tres fallas

«No anda la página» puede ser muchas cosas. Antes de que llegue una respuesta pasan tres cosas en orden, y cada una falla a su manera:

| Momento | Qué se ve si falla | Código de salida de `curl` | Qué se sabe |
| --- | --- | --- | --- |
| 1. Resolver el **nombre** | «Could not resolve host» | 6 | Ni siquiera se intentó conectar |
| | Sin respuesta del DNS, hasta agotar el tiempo | 28 | No se llegó a tener una dirección |
| 2. Abrir la **conexión** | Rechazada, enseguida | 7 | Alguien contestó que no: lo más común es que en ese puerto no haya nadie |
| | Sin respuesta, hasta agotar el tiempo | 28 | Nadie contestó. No se sabe quién calló ni dónde |
| 3. Recibir la **respuesta** | Se conectó y no llegó nada | 28 | La conexión se abrió; el programa no contestó a tiempo |
| | Se conectó y el servidor cerró sin contestar | 52 | La conexión se abrió; el programa cerró sin mandar nada |
| | Llegó cortada | 18 | Faltan bytes de los que anunció |
| | Llegó un 4xx o un 5xx | 0 | Llegó una respuesta: entre vos y quien contestó, la red anduvo |

Tres detalles que confunden:

- **El 28 aparece tres veces.** `curl` lo usa para cualquier **timeout**, es decir, siempre que se agota el tiempo de espera. Con `-w '%{time_connect}'`, muestra a los cuántos segundos se conectó; si nunca lo logró, muestra 0. Un número mayor que 0 señala el tercer momento. Si es 0, el texto del error separa los otros dos: `Resolving timed out` es el nombre, y `Connection timed out`, la conexión.
- **El 6 y el 7 no dicen todo.** Con el 6, el nombre puede no existir o puede no contestar el servidor DNS. El 7 es «no se pudo conectar»: un rechazo es lo más común, y `curl -v` agrega la causa, por ejemplo `Connection refused`.
- **Con un 404 o un 500, `curl` sale con 0.** Para `curl` la transferencia salió bien, y es verdad: pidió, y le contestaron.

Entre vos y el programa puede haber un **filtro** (*firewall*): reglas, en el equipo de destino o en el camino, que deciden qué paquetes pasan. Puede tratar distinto a cada puerto. Si rechaza, ves lo mismo que con un puerto cerrado; si descarta en silencio, ves un timeout. La clase 14 muestra cómo se escriben esas reglas.

## Qué dice la primera cifra

- **4xx**: quien contestó dice que el problema está en el pedido. 404: no hay nada en esa ruta. 400: no entendió el mensaje.
- **5xx**: quien contestó dice que el pedido parecía válido y que no pudo cumplirlo. 500: algo falló adentro.

En los dos casos no hace falta revisar cables ni rutas entre vos y quien contestó: el pedido fue y la respuesta volvió.

## ¿Quién contestó?

Muchas veces no hablás con el servidor que tiene los datos, sino con un **intermediario** (*proxy* o *gateway*, según el caso): un programa que recibe tu pedido, se lo hace a otro servidor y te devuelve la respuesta. Son dos conexiones distintas:

```text
vos ──── conexión 1 ────> mostrador ──── conexión 2 ────> ferretería
```

En el laboratorio, el mostrador recibe dos pedidos que terminan mal:

```text
HTTP/1.1 502 Bad Gateway                 HTTP/1.1 500 Internal Server Error
Server: mostrador                        Server: ferreteria
Content-Type: text/plain; charset=utf-8  Content-Type: text/plain; charset=utf-8
Content-Length: 48                       Content-Length: 24
                                         Via: 1.1 mostrador
```

- El **500** lo escribió la ferretería. El mostrador solo lo pasó, y dejó su nombre en `Via`.
- El **502** lo escribió el mostrador: quiere decir que actuaba como intermediario y no obtuvo una respuesta válida del otro servidor. Acá, en el puerto al que quiso conectarse no había nadie.

Entonces, con un 502, la red anduvo **entre vos y quien contestó**. De la conexión 2 no sabés casi nada: el otro servidor puede estar apagado, puede haber un filtro en el medio, o puede haber contestado algo que no se entiende. Su pariente, el **504**, dice que el otro servidor no contestó a tiempo.

`Server` y `Via` son pistas, no pruebas: pueden faltar, y cada servidor escribe lo que quiere. Lo que decide es el registro de cada programa, o repetir el pedido desde la máquina del intermediario.

## Para decidir sin ayuda

Caso ficticio. Te mandan tres notas del mismo día, del sistema de turnos de un club:

- «A las 9, `curl` salió con 28. Decía que se había conectado a los 0,002 segundos.»
- «A las 10, `curl` salió con 7, enseguida.»
- «A las 11, `curl` salió con 0 y el código era 502.»

Antes del chequeo, escribí para cada una hasta qué momento se llegó, qué descartás y qué mirarías después. La lectura no lo resuelve.

## Para llevarte

- TCP entrega bytes en orden, sin marcas entre mensajes. El largo lo dice cada mensaje: con la línea vacía, con `Content-Length` o con el chunk de tamaño 0.
- `Content-Length` cuenta bytes, y los tamaños de los chunks están en hexadecimal.
- Un 200 dice cómo salió el pedido, no que la respuesta haya llegado entera.
- Primero el nombre, después la conexión, después la respuesta. Si llegó un 4xx o un 5xx, la red anduvo entre vos y quien contestó, que puede ser un intermediario.

> **Fuente:** qué informa la primera cifra y qué dicen 400, 404, 500, 502 y 504, de los §§15, 15.5 y 15.6 del [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html); intermediarios y `Via`, de sus §§3.7 y 7.6.3. Que un equipo rechaza una conexión a un puerto cerrado, del §3.5.2 del [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html). Los códigos de salida y `time_connect`, del [manual de curl](https://curl.se/docs/manpage.html). El texto `Resolving timed out` se obtuvo en el laboratorio con un tiempo máximo de un milisegundo, que vence antes de que conteste el DNS, y no con un DNS caído. Que el 502 también se usa cuando el intermediario no logra conectarse, del [código fuente de nginx 1.26.3](https://github.com/nginx/nginx/blob/release-1.26.3/src/http/ngx_http_upstream.c). Todo eso solo se enlaza. Las dos respuestas son salidas reales del laboratorio, puestas una al lado de la otra y sin el cuerpo; el caso y las tablas son propios.
