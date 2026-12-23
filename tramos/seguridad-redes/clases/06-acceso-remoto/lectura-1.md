# La clave dice quién es, no a dónde va

## Tres equipos que no están ahí

Caso ficticio. Una quesería de montaña tiene en `servicios` tres equipos: `recetas`, `camaras`, que muestra la temperatura de las cámaras donde madura el queso, y `pedidos`. Tres equipos los usan desde lejos:

- la notebook de `sabina`, para mirar `camaras` de noche;
- la del `distribuidor`, para cargar en `pedidos`;
- el router del `refugio`, una cámara que está más arriba, que anota su temperatura en `camaras`.

Entran con **WireGuard**, un programa que arma túneles cifrados. Un **túnel** lleva paquetes enteros adentro de otros: por internet se ve tráfico UDP entre dos equipos, y lo de adentro va cifrado. En cada punta aparece una interfaz de red más, que acá se llama `wg0`. Los equipos que se conectan así se llaman **peers**.

Cada equipo tiene un par de claves. La **privada** no sale de él. La **pública** se reparte, y sirve para reconocerlo: solo quien tiene la privada puede demostrar que esa pública es suya.

## Resuelto: qué dice la configuración

Esto es lo que tiene el router de la quesería, sin su clave privada. Las claves públicas son inventadas y se les nota:

```text
[Interface]
Address = 10.34.99.1/24
ListenPort = 51820

[Peer]
# sabina
PublicKey = SABINA/clave/inventada/para/la/clase//////0=
AllowedIPs = 10.34.99.2/32

[Peer]
# distribuidor
PublicKey = DISTRIBUIDOR/clave/inventada/para/la/clase0=
AllowedIPs = 10.34.99.3/32

[Peer]
# refugio
PublicKey = REFUGIO/clave/inventada/para/la/clase/////0=
AllowedIPs = 10.34.99.4/32, 10.34.50.0/24
```

`[Interface]` es el propio router: su dirección dentro del túnel y el puerto UDP donde escucha. Hay un `[Peer]` por cada equipo que puede entrar. `/32` es una sola dirección. El refugio tiene además una red chica detrás, `10.34.50.0/24`.

**`AllowedIPs`** es la línea que hay que leer despacio, porque trabaja en los dos sentidos:

| El paquete | Qué busca WireGuard en la tabla | Si no lo encuentra |
| --- | --- | --- |
| **sale** del router por `wg0` | la dirección de **destino**: ¿de qué peer es? Lo cifra para ese | lo descarta |
| **entra** cifrado y se puede descifrar | la dirección de **origen** que trae adentro: ¿es de la clave con la que llegó? | lo descarta |

Cuatro paquetes:

1. **Sale hacia `10.34.50.8`.** Está en la red del refugio: va cifrado para `refugio`.
2. **Sale hacia `10.34.51.8`.** No está en ninguna lista. Se descarta, aunque se parezca a la anterior.
3. **Entra con la clave del distribuidor y dice venir de `10.34.99.3`.** Es la suya: se acepta.
4. **Entra con la clave del distribuidor y dice venir de `10.34.99.2`.** Esa es de Sabina. Se descarta, aunque el paquete esté bien cifrado.

El cuarto muestra algo valioso. En una red común, cualquiera puede escribir una dirección ajena como origen. Lo que sale de `wg0` ya pasó por esta comprobación: si dice `10.34.99.2`, lo mandó quien tiene la clave de Sabina.

Si dos peers tienen redes que se superponen, le toca a la más específica: entre `/24` y `/32`, a la `/32`. Una dirección es de un solo peer por vez.

## Lo que esa línea no dice

Volvé al tercer paquete. El túnel lo aceptó. ¿A dónde iba?

La tabla no lo pregunta. Podía ir a `pedidos`, que es lo que el distribuidor necesita, o a `recetas`, que no. Para WireGuard es igual: el origen está bien. `AllowedIPs` suena a «a qué direcciones puede llegar este equipo», y en el router quiere decir otra cosa: **qué direcciones puede usar como propias**.

El primer filtro que tuvo la quesería decía, para lo que cruza el router: `iifname "wg0" accept`. Es decir, aceptar todo lo que entra por `wg0`. Con ese filtro, una conexión del distribuidor a `recetas`, TCP 8443, **pasa**.

Son dos preguntas, y cada una tiene su lugar:

- **¿Quién es?** La contesta la clave, y `AllowedIPs` la une a una dirección.
- **¿A qué puede llegar?** No la contestó nadie todavía. La tiene que contestar otra cosa: un filtro, y después cada servicio con su propio ingreso.

Es la misma idea que ya usaste con las cuentas: autenticarse no es estar autorizado. Con un túnel se olvida más fácil, porque armarlo da trabajo y, cuando anda, parece que la seguridad ya está hecha.

> **Fuente:** qué hace WireGuard con lo que sale y con lo que entra, de «Simple Network Interface» y «Cryptokey Routing», en la [página de WireGuard](https://www.wireguard.com/), y de los §§2 y 3 del [artículo que lo presenta](https://www.wireguard.com/papers/wireguard.pdf), de Jason A. Donenfeld. Qué es cada campo, de [wg(8)](https://manpages.debian.org/trixie/wireguard-tools/wg.8.en.html); `Address`, de [wg-quick(8)](https://manpages.debian.org/trixie/wireguard-tools/wg-quick.8.en.html). Que gana la red más específica, de la función `find_node` de [`allowedips.c`](https://github.com/torvalds/linux/blob/v6.12/drivers/net/wireguard/allowedips.c), en Linux 6.12. Todos se enlazan y no se copian. Que tener acceso a un recurso no da acceso a los demás, del §2.1 de [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), del NIST, de dominio público. El caso es propio, y los resultados los calculó `tunel.py`, el programa de la práctica.
