# Una red chica que se puede comprobar · práctica local

Para la clase 15 de Redes de datos. Son dos cosas separadas:

| Archivo | Qué es | Dónde se corre |
| --- | --- | --- |
| `red.py`, `red.txt`, `ejemplo/`, `casos/`, `informe/`, `plantillas/`, `preparar.sh` y `check.sh` | La práctica obligatoria: redes, tablas y reglas escritas en texto | En cualquier computadora con Python 3.9 o más nuevo, sin red y como usuario común |
| `laboratorio.sh` | Las tres redes y su router, con network namespaces | Solo en tu propia máquina virtual Linux, con `sudo` |

## Con archivos de texto

```sh
bash preparar.sh           # arma trabajo/ con las plantillas, sin pisar otra
bash check.sh tabla        # compara trabajo/tabla.txt con las notas de la reunión
bash check.sh reglas       # compara trabajo/reglas.nft con tu propia tabla
python3 red.py revisar ejemplo/red.txt ejemplo/tabla.txt ejemplo/reglas.nft
python3 red.py probar  ejemplo/red.txt ejemplo/reglas.nft clienta sierra tcp 8080 ipv4   # qué ve quien pide
python3 red.py mirar   ejemplo/red.txt ejemplo/reglas.nft clienta sierra tcp 8080 ipv4   # qué se ve en el router
python3 red.py decide  ejemplo/red.txt ejemplo/reglas.nft clienta sierra tcp 8080 ipv4   # qué regla decidió
```

Un guion solo, en lugar del archivo de reglas, es el router sin ningún filtro. Escribí tu predicción antes de correr cada orden. `check.sh` dice qué no se cumple, no cómo se arregla, y sale con 0 solo si está todo bien. Es para practicar, no para probar quién lo escribió.

**Cómo se escribe una red.** Una cosa por línea:

```text
interfaz servicios 10.51.20.1/24 2001:db8:51:20::1/64     # una red, con la dirección del router en ella
equipo sierra servicios 10.51.20.30 2001:db8:51:20::30    # nombre, red y direcciones
escucha sierra tcp *:8080                                 # * es IPv4 e IPv6; 0.0.0.0 y [::] son una sola
```

Hay dos fallas que se pueden agregar: `sin-router-ipv4` o `sin-router-ipv6` al final de un equipo, si le falta la ruta por defecto, y `router no-reenvia ipv4` o `ipv6`.

**Cómo se escribe una tabla.** Ocho columnas separadas con `|`: número, desde, hacia, protocolo, puerto, familias, si pasa y por qué. El origen es una red o un equipo. El destino puede ser también `router`. Una fila con «sí» permite el pedido, sus respuestas y los avisos de ICMP que hablan de él. **El origen es la interfaz por la que entra el pedido**, no la dirección que dice el paquete.

**Qué reglas entiende.** Una parte chica del lenguaje de `nft`:

- tablas `ip`, `ip6` e `inet`; cadenas de filtro `input`, `forward` y `output` (esta última se lee y no se usa);
- `iifname`, `oifname`, `ip` e `ip6` con `saddr` y `daddr`, `tcp`, `udp` y `th` con `sport` y `dport`, `icmp type`, `icmpv6 type`, `ct state`, `meta l4proto` y `meta nfproto`, con `!=`, conjuntos `{ }` y rangos de puertos;
- `accept`, `drop`, `reject`, `counter` y `comment`.

Si algo no está en esa lista, nombra la línea y para. No entiende `flush ruleset`, y los puertos van con su número: `22`, no `ssh`. Para vaciar el router simulado está `laboratorio.sh`. Con varias cadenas en el mismo lugar, las recorre en el orden en que están escritas, no por su prioridad: cambia quién decide, no si el paquete pasa.

**Qué prueba y qué no.** `revisar` toma los valores que aparecen en tus reglas y en tu tabla, y prueba un ejemplo de cada clase de pedido que distinguen: TCP, UDP, `ping`, otro mensaje de ICMP y GRE, desde cada red, hacia cada equipo y hacia el router. En IPv6 prueba también con una dirección link-local (`fe80:`), como origen y como dirección del router: todas las interfaces tienen una. Es una muestra, no todo lo que puede cruzar una red. Además:

- mira solo las reglas: las fallas de la red las ven `probar` y `mirar`;
- da por buenos, sin exigir una fila, los mensajes de vecinos y de anuncios del router que tus reglas acepten;
- no mira lo que crea el propio router, ni prueba con direcciones de origen de afuera de las tres redes, ni con destinos multicast o broadcast, salvo los de vecinos;
- si por una interfaz no entran las preguntas y las respuestas de vecinos, las que salen de una link-local y las que salen de una global, da por cortado todo IPv6 en esa red. En una red de verdad puede tardar en notarse.

No abre conexiones, no mira la red de tu computadora y no usa `nft`: que acepte un archivo no quiere decir que `nft` lo acepte.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual, y ningún archivo de reglas se cargó con `nft`. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar                       # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh cargar trabajo/reglas.nft   # revisa el archivo y lo carga en el router simulado
sudo bash laboratorio.sh sin-reglas                  # vacía el router simulado, para la prueba de control
sudo bash laboratorio.sh ver                         # lo muestra
sudo bash laboratorio.sh borrar                      # lo borra
```

Necesitás `iproute2`, `nftables`, `procps`, `curl`, `tcpdump` y `python3`, con los nombres de paquete de Debian. Instalarlos puede necesitar internet una vez. Los namespaces son `rd15-trabajo`, `rd15-servicios`, `rd15-invitados` y `rd15-r1`, y nada se conecta con la red de la máquina. Cada uno de los tres primeros hace de todos los equipos de su red. Las reglas se cargan y se vacían solo en `rd15-r1`. Si ya usás alguno de esos nombres para otra cosa, no lo corras: `armar` y `borrar` los eliminan. Leé el script antes de darle `sudo`.

No arma DHCP, anuncios de IPv6, DNS ni HTTPS: eso es de tu proyecto.

## Mantenimiento

`bash probar.sh`, como usuario común, comprueba los resultados que cita la clase, tablas y reglas buenas y malas contra los comprobadores, más de cuarenta cambios de a uno en unas reglas buenas, reglas que confunden las direcciones link-local con los mensajes de vecinos y cuarenta mil pedidos al azar contra una lista escrita a mano. De `laboratorio.sh` mira solamente, con un `ip` de mentira, que las órdenes nombren esos cuatro namespaces, que las direcciones sean las de `red.txt`, que se pueda repetir y que no vacíe las reglas si las nuevas tienen un error. El CI no arma la red de verdad: a `laboratorio.sh` hay que probarlo en una máquina virtual, y todavía no se hizo.
