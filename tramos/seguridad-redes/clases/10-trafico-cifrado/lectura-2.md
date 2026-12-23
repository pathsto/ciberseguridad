# El nombre que se ve no siempre es el del sitio (8 min)

En muchos casos, el dato que más dice de una conexión cifrada es un nombre. Hay que saber de dónde sale.

## Qué queda a la vista de TLS

Una misma dirección puede atender muchos sitios. Por eso el equipo dice cuál quiere en su primer mensaje, el **ClientHello**, en un campo llamado **SNI** (*Server Name Indication*). El servidor contesta con su certificado, que dice para qué nombres vale.

| | Nombre pedido (SNI) | Certificado | Ruta, como `/precios`, y contenido |
| --- | --- | --- | --- |
| **TLS 1.2** | Se ve | Se ve | Cifrado |
| **TLS 1.3** | Se ve | Cifrado | Cifrado |
| **TLS 1.3 con ECH** | Se ve otro nombre | Cifrado | Cifrado |

Si falta el certificado en un registro de TLS 1.3, no quiere decir que el sitio no tenga: viajó cifrado.

En los tres casos siguen a la vista las direcciones, los puertos, la hora y, más o menos, cuánto viajó. TLS no esconde el tamaño, aunque cada lado puede agregar relleno para disimularlo.

> **Solo consulta:** qué cifra TLS 1.3 y qué pasa con los tamaños, en los §§1, 1.3 y F.3 de [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html). Los registros de las dos versiones, uno al lado del otro, en [ssl.log](https://docs.zeek.org/en/master/reference/logs/ssl.html), de la documentación de Zeek. En inglés. Paráfrasis. En la página de Zeek, el ejemplo de ESNI/ECH es de ESNI, el mecanismo anterior: ahí no queda ningún nombre a la vista.

## ECH: un nombre afuera y otro adentro

**ECH** (*Encrypted Client Hello*) mete el pedido verdadero, con su nombre, en una parte cifrada. Afuera va otro ClientHello, con un nombre **público**: el del servidor que recibe la conexión, que puede ser un proveedor con miles de sitios detrás. Ese es el nombre que anota el sensor.

Entonces, si una línea dice que hubo ECH y que el nombre era `portada.example`:

- está probado que ese nombre se vio en TLS;
- **no** está probado que ese fuera el sitio. Adentro puede ir otro.

Tampoco se puede asegurar que fuera otro. Algunos programas mandan una extensión de mentira, llamada GREASE, que se parece a ECH y no esconde nada: ahí el nombre de afuera es el del sitio.

Y usar ECH no es una señal de culpa. Puede venir activado en el programa, sin que la persona lo haya elegido.

> **Solo consulta:** [RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html), §1, qué oculta y qué no; §6.1, qué nombre va afuera; §6.2, GREASE. En inglés. Paráfrasis.

## Un proxy en el medio

Un **proxy** es un programa que se conecta en nombre de otros. Para una conexión cifrada, el equipo le pide un túnel con el método `CONNECT`: le dice el nombre y el puerto de destino, y desde ahí el proxy pasa los bytes sin leerlos.

Eso cambia qué dice cada registro:

- El sensor ve **dos** conexiones: del equipo al proxy y del proxy al sitio. En la segunda, el origen es el proxy.
- El registro del proxy junta las dos puntas: qué equipo pidió qué nombre. La ruta y el contenido no los tiene.

> **Solo consulta:** [§9.3.6 de RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.6), en inglés. Paráfrasis.

## Un caso para completar

**Caso ficticio.** En la fábrica de letreros, el proxy es `10.11.2.8`. Quedaron estas líneas:

```text
flujo   F7  16:02:10 a 16:02:31  10.11.2.8:41200 -> 198.51.100.61:443  tcp  300 paquetes  61.000 bytes
tls     T7  16:02:10  10.11.2.8:41200 -> 198.51.100.61:443  TLS 1.3  nombre pedido: gases.example  ECH: no
proxy   X7  16:02:31  10.11.1.9  cuenta: tito  CONNECT gases.example:443  resultado 200
```

| Afirmación | Categoría | Por qué |
| --- | --- | --- |
| `10.11.1.9` pidió un túnel hacia `gases.example` | Probada | X7 trae el equipo y el nombre |
| `10.11.1.9` abrió la lista de precios de `gases.example` | ______ | ______ |

Completá la segunda antes de seguir. Fijate qué parte de la dirección de una página le llega al proxy y cuál no.
