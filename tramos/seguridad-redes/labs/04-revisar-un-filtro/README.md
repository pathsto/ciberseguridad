# Revisar un filtro · práctica local

Para la clase 4 de Seguridad de redes y monitoreo. Son dos cosas separadas:

| Archivo | Qué es | Dónde se corre |
| --- | --- | --- |
| `revisar.py`, `veleria/`, `criadero/`, `hielo/`, `preparar.sh` y `check.sh` | La práctica obligatoria: redes, tablas y reglas escritas en texto | En cualquier computadora con Python 3.9 o más nuevo, sin red y como usuario común |
| `laboratorio.sh` y `conectar.py` | El router de la velería, con network namespaces | Solo en tu propia máquina virtual Linux, con `sudo` |

Las tres redes, sus contadores y su tráfico son inventados. `veleria/` es el caso de la práctica; `criadero/`, el de las lecturas y el error plantado; `hielo/`, el de la parte 5.

## Con archivos de texto

```sh
bash preparar.sh           # arma trabajo/ con la planilla y una copia de las reglas, sin pisar otra
bash check.sh revision     # revisa trabajo/revision.txt
bash check.sh reglas       # compara trabajo/reglas.nft con veleria/permisos.txt
python3 revisar.py probar veleria                                # la lista de conexiones, con las reglas de hoy
python3 revisar.py probar veleria trabajo/reglas.nft             # la misma lista, con las tuyas
python3 revisar.py decide veleria veleria/actual.nft oficina 10.47.10.22 10.47.30.40 22    # qué regla decide una
```

`decide` lleva el caso, el archivo de reglas, la interfaz por la que entra, el origen, el destino y el puerto de TCP. Siempre prueba una conexión nueva. Escribí tu predicción antes de correr cada orden. `check.sh` dice qué no se cumple, no cómo se arregla, y sale con 0 solo si está todo bien. Es para practicar, no para probar quién lo escribió.

**Qué reglas entiende.** Una parte chica del lenguaje de `nft`:

- `flush ruleset`; tablas `ip`, `ip6` e `inet`; cadenas de filtro `prerouting`, `input`, `forward` y `output` (esta última se lee y no se usa);
- `iifname`, `oifname`, `ip` e `ip6` con `saddr` y `daddr`, `tcp`, `udp` y `th` con `sport` y `dport`, `icmp type`, `icmpv6 type`, `ct state`, `meta l4proto`, `meta nfproto` y `fib saddr . iif oif missing`, con `!=`, conjuntos `{ }` y rangos;
- `accept`, `drop`, `reject`, `counter`, `log` y `comment`; `limit rate` solo en una regla que registra y no decide.

Si algo no está en esa lista, nombra la línea y para. Quedan afuera formas comunes del manual, como `vmap`, los conjuntos con nombre, `define` y `jump`.

**Cómo comprueba las reglas.** Toma las direcciones y los puertos que nombran tus reglas y la tabla, y arma un ejemplo de cada clase de conexión que distinguen, desde cada interfaz, también con un origen que no es de ahí. Con eso mira:

- que cada fila de la tabla pase, con su respuesta y los avisos de ICMP que hablan de ella, y que el router reciba los mensajes de vecinos de IPv6;
- que ninguna conexión nueva pase sin una fila que la pida;
- que cada regla que acepta o descarta decida algo;
- que cada regla que nombra una interfaz, una dirección o un puerto tenga `motivo`, `dueño` y `revisar`, separados con `;`, en no más de 128 bytes, y con una fecha entre el 19 de marzo de 2027 y el 18 de marzo de 2028. También valen `reason`, `owner` y `review`.

**Qué no mira.** El `ping`: acepta que lo permitas o no. Los paquetes de una conexión ya abierta con un origen imposible. Si el motivo es cierto. No sabe si `nft` acepta el archivo, y que lo acepte este programa no quiere decir que `nft` lo haga.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar                       # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh cargar trabajo/reglas.nft   # revisa el archivo y lo carga en el router simulado
sudo bash laboratorio.sh guardar                     # copia lo cargado en trabajo/antes.nft, sin pisar otra
sudo bash laboratorio.sh volver                      # vuelve a cargar esa copia
sudo bash laboratorio.sh probar                      # intenta las conexiones de la lista, salvo las de origen imposible
sudo bash laboratorio.sh ver                         # muestra las reglas y los contadores
sudo bash laboratorio.sh borrar                      # lo borra
```

Necesitás `iproute2`, `nftables`, `procps` y `python3`, con los nombres de paquete de Debian. Los equipos son los namespaces `sr04-oficina`, `sr04-taller`, `sr04-servidores` y `sr04-r1`, y nada se conecta con la red de la máquina. Las reglas se cargan solo en `sr04-r1`. Si ya usás alguno de esos nombres para otra cosa, no lo corras: `armar` y `borrar` los eliminan, con los programas que estén corriendo adentro.

## Mantenimiento

`bash probar.sh`, como usuario común, comprueba los números de la clase, planillas y reglas válidas escritas de varias maneras, reglas inválidas, y las órdenes que daría `laboratorio.sh`, con un `ip` de mentira. Si la máquina tiene `nft`, le pide que revise los archivos con `-c`, sin cargarlos y sin `sudo`, dentro de una red vacía propia. Donde el sistema no permite crear esa red, dice qué parte no se probó.
