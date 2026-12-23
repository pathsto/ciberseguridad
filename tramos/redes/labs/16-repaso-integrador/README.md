# Repaso integrador · práctica local

Para la clase 16 de Redes de datos. Corre en cualquier computadora con Python 3.9 o más nuevo, sin red, sin instalar nada y como usuario común.

**El programa calcula, no observa.** Lee una red escrita en un archivo de texto y aplica reglas de los protocolos. No abre conexiones, no captura y no mira la red de tu computadora.

```sh
bash preparar.sh           # copia las dos redes a trabajo/, sin pisar las que ya estén
bash check.sh              # compara trabajo/aeroclub.txt con su tabla de permisos
bash check.sh refugio      # lo mismo con la red del ensayo
```

| Orden de `diagnostico.py` | Qué muestra |
| --- | --- |
| `pedir RED EQUIPO URL` | lo que ve un programa que pide esa página; con `-4` o `-6` al final prueba solo esa versión |
| `nombre RED EQUIPO NOMBRE` | qué le contesta el DNS a ese equipo |
| `ping RED EQUIPO DIRECCIÓN` | si vuelve la respuesta, y con qué TTL |
| `conectar RED EQUIPO DIRECCIÓN PUERTO` | si se abre una conexión TCP |
| `capturar RED EQUIPO DIRECCIÓN PUERTO PUNTO` | ese mismo intento, visto desde un punto |
| `intentos RED PUNTO` | la captura del astillero |
| `mostrar RED EQUIPO` | la configuración de un solo equipo |

Un punto es un equipo, como `planes`, o una interfaz del router, como `r1:oficina`.

## Cómo se escribe una red

Cada equipo empieza con `equipo` o `router`, y lo que sigue abajo es suyo:

```text
equipo planes
    interfaz equipos 10.112.40.26/24                 # la red a la que se conecta, su dirección y su prefijo
    ruta default via 10.112.40.1                     # también vale «ruta 10.9.0.0/16 via …»
    dns 10.112.40.53                                 # a quién le pregunta los nombres
    confia Autoridad del aeroclub                    # qué autoridad acepta cuando pide por HTTPS
    escucha *:9443 https                             # * es IPv4 e IPv6; 0.0.0.0 y [::] son una sola
    certificado a.test, b.test | Autoridad | 2027-03-31
    registro a.test A 10.112.40.26                   # solo en el equipo que contesta el DNS
```

El router lleva además `politica drop` o `politica accept`, y una `regla` por línea. Es una parte chica del lenguaje de `nft`: `iifname`, `oifname`, `ip` e `ip6` con `saddr` y `daddr`, `tcp`, `udp` y `th` con `sport` y `dport`, `ct state`, `meta l4proto` y `meta nfproto`, con `!=`, conjuntos `{ }` y rangos de puertos; al final, `accept`, `drop`, `reject` o `reject with tcp reset`. Si algo no está en esa lista, el programa nombra la línea y para. Un bloque se escribe con su primera dirección: `10.112.40.0/24`, no `10.112.40.26/24`. Que él la acepte no quiere decir que `nft` la acepte.

## Lo que simplifica

- `pedir` prueba primero IPv6 y después IPv4. Si las dos fallan, **cuenta solo la última**. Los programas de verdad varían en el orden y en lo que muestran.
- Las respuestas de ARP y de vecinos que sí llegan no se muestran. Se ve solo la pregunta que nadie contesta.
- Muestra un solo intento. En `intentos`, un SYN sin respuesta se repite al segundo y a los tres segundos, con la espera inicial y la duplicación del RFC 6298. Un Linux actual puede repetir en otros momentos.
- Las reglas son las de lo que **cruza** el router. A lo que va dirigido al propio router no se le aplica ningún filtro.
- No hay copias guardadas de DNS, ni pérdidas, ni tamaños máximos. Los números de secuencia de `capturar` son de ejemplo.
- `aviso: …` quiere decir que llegó un aviso de otro equipo. `sin ruta` y `sin vecino` los dice el propio equipo.
- Con un certificado malo dice una sola falla, en este orden: autoridad, nombre, fecha.

## Qué mira el comprobador

Hace los pedidos de la tabla, por IPv4 y por IPv6 cuando corresponde, desde el equipo de cada red y desde otros dos que agrega en la misma red. Mira también que el DNS no dé, además, la dirección de otro equipo. Después prueba una muestra de lo que ninguna fila permite, con paquetes nuevos y con paquetes que el seguimiento no reconoce (`invalid`). **«Desde» es la interfaz por la que entra el pedido**, no la dirección que dice el paquete.

Dice qué fila no se cumple, o por qué interfaz pasa algo de más. No dice dónde está la falla. Acepta cualquier reparación que cumpla la tabla sin cambiar los equipos, las redes, las direcciones del router, los puertos y servicios, el DNS que usa cada uno ni las autoridades en las que confía. El `ping` puede pasar o no: la tabla no lo nombra.

Un resultado bueno quiere decir que la red cumple la tabla en lo que se probó. No compara cada valor con el plano: en `planes`, un `/19` o un `/25` pasan, aunque el prefijo de la red sea `/24`.

## Mantenimiento

`bash probar.sh`, como usuario común, comprueba las salidas que cita la clase, la reparación paso a paso, otras reparaciones que valen y una lista de reparaciones que no valen.
