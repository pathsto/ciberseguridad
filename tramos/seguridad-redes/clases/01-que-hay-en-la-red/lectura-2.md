# El equipo que nadie anotó

## Cada fuente ve una parte

`ss` sirve en los equipos donde podés entrar. ¿Cómo encontrás uno que ni sabés que existe? Comparando el papel con lo que la red vio pasar.

| Fuente | Qué muestra | Qué se le escapa |
| --- | --- | --- |
| El plano | Lo que alguien anotó, hasta la fecha que dice | Todo lo que cambió después |
| Los préstamos de DHCP | Quién pidió una dirección, y con qué dirección física | Los equipos con la dirección puesta a mano |
| La tabla de vecinos del router | Con quién habló, o quiso hablar, el router en esa red | Quien no le habló, y las redes que no son suyas |
| `ss` | Qué espera ese equipo | Todos los demás |
| Los intentos de conexión | Qué contesta, visto desde un lugar y en un momento | Lo que nadie probó |

Un recordatorio de tres palabras. **DHCP** reparte direcciones IP y las presta por un tiempo. La **dirección MAC** es la física, la de la placa de red. Para hablar con un equipo de su misma red, el router necesita su MAC; la averigua y la guarda en la **tabla de vecinos** (*neighbour table*), que se mira con `ip neigh`.

La última fila de la tabla tiene una trampa. Si las direcciones para probar se copian del plano, la prueba hereda sus huecos: puede dar todo bien y no tocar nunca el equipo que falta.

## Un caso para completar

Caso ficticio. En la estación de anillado, el plano dice:

| Equipo | Dirección | MAC |
| --- | --- | --- |
| `fichas` | 192.168.50.10 | 02:00:00:50:00:10 |
| `camara-1` | 192.168.50.31 | 02:00:00:50:00:31 |

El router guarda sus préstamos en un archivo de texto, como lo hace `dnsmasq`, un servidor DHCP muy usado. Cada renglón trae el vencimiento en segundos, la MAC, la dirección, el nombre y un identificador:

```text
1796339520 02:00:00:50:00:31 192.168.50.44 camara-1 *
1796341100 02:00:00:50:00:a7 192.168.50.45 camara-2 *
```

Y esta es su tabla de vecinos:

```text
192.168.50.10 lladdr 02:00:00:50:00:10 STALE
192.168.50.31 FAILED
192.168.50.44 lladdr 02:00:00:50:00:31 REACHABLE
192.168.50.45 lladdr 02:00:00:50:00:a7 REACHABLE
```

`lladdr` va delante de la MAC. `REACHABLE` quiere decir que hace muy poco se confirmó que el vecino está ahí. `STALE`, que la entrada sirve y hace rato que no se confirma. `FAILED`, que se preguntó varias veces y nadie contestó.

Si comparás solo las IP, sobran dos: la `.44` y la `.45`. Compará las MAC:

- **La `.44` tiene la MAC de `camara-1`.** Es la cámara anotada, que recibió otra dirección. Por eso la `.31` figura como `FAILED`. Se corrige el plano.
- **La `.45`…** Completalo vos, en papel, con una razón: ¿es un equipo anotado?, ¿cuáles son las dos fuentes que lo muestran?, ¿qué dice su nombre?

## Qué no te dice el nombre

`camara-2` suena a algo que alguien compró y se olvidó de anotar. Puede ser. Pero ese nombre lo suele mandar el propio equipo cuando pide la dirección; el router solo pone otro si alguien se lo cargó para esa MAC. Si se llamara `impresora` o `vera`, el archivo lo repetiría igual.

La MAC es mejor pista, porque suele quedar fija en la placa. Tampoco es una prueba de identidad: se puede cambiar, y muchos teléfonos usan una distinta en cada red.

Entonces, ante un equipo de más, lo que se escribe es: «hay un equipo con esta MAC y esta dirección, que no está en el plano; lo muestran los préstamos y los vecinos». No dice que sea un intruso ni que sea inofensivo. Lo que sigue es averiguar **qué es y de quién**: preguntar a quienes compran o conectan cosas y buscar a qué boca del switch está enchufado. Si nadie lo reconoce, se lo desconecta mientras se averigua.

## No figurar tampoco prueba nada

`fichas` no está en los préstamos. ¿Falta? No: tiene la dirección puesta a mano, como muchos servidores, y nunca la pidió. Aparece en los vecinos. Una sola fuente que no muestra un equipo no alcanza para decir que no existe.

> **Fuente:** mantener al día una lista de todos los equipos que pueden conectarse, para reconocer un uso que no corresponde, del punto 7 de [Preventing lateral movement](https://www.ncsc.gov.uk/guidance/preventing-lateral-movement), del NCSC del Reino Unido, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), parafraseado. Los estados de un vecino, de [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html). El archivo de préstamos y de dónde sale el nombre, de [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html), opciones `--dhcp-leasefile`, `--dhcp-ignore-names` y `--dhcp-host`. Los dos manuales, solo enlace. El caso, los archivos y la tabla de fuentes son propios.
