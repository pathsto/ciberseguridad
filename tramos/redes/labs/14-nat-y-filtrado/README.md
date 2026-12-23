# NAT y filtrado con estado · práctica local

Para la clase 14 de Redes de datos. Son dos cosas separadas:

| Archivo | Qué es | Dónde se corre |
| --- | --- | --- |
| `filtro.py`, `red.txt`, `reglas/`, `paquetes/`, `capturas/`, `preparar.sh` y `check.sh` | La práctica obligatoria: reglas y paquetes escritos en texto | En cualquier computadora con Python 3.9 o más nuevo, sin red y como usuario común |
| `laboratorio.sh` | El router de la librería, con network namespaces | Solo en tu propia máquina virtual Linux, con `sudo` |

## Con reglas y paquetes en texto

```sh
python3 filtro.py pasar reglas/orden.nft paquetes/orden.txt    # qué regla decide cada paquete, y cómo sale
python3 filtro.py tabla reglas/nat.nft paquetes/manana.txt     # las entradas que quedan
bash preparar.sh           # arma trabajo/ con una ronda al azar y una plantilla, sin pisar otra
bash check.sh ronda        # revisa trabajo/respuestas.txt
bash check.sh reglas       # prueba trabajo/reglas.nft con 48 casos
```

Escribí tu predicción antes de correr cada orden. `check.sh` sale con 0 solo si está todo bien; sin nada más, revisa las dos cosas. Es para practicar, no para probar quién lo escribió.

**Cómo se escribe un paquete.** Uno por línea; primero, la interfaz del router por la que llega:

```text
dentro tcp 192.168.30.20:51000 > 198.51.100.7:443 S
fuera udp 198.51.100.9:53 > 203.0.113.5:40500
fuera tcp [2001:db8:99::7]:443 > [2001:db8:30::20]:51000 S.
fuera icmpv6 2001:db8:77::1 > 2001:db8:30::20 packet-too-big sobre tcp [2001:db8:30::20]:51000 > [2001:db8:99::7]:443 .
```

En TCP, `S` es un `SYN`, `S.` un `SYN-ACK`, `.` un `ACK`, `P.` trae datos, `F.` cierra y `R` corta. Lo que sigue a `sobre` es el paquete del que habla el aviso. Con `#` empieza un comentario.

**Qué reglas entiende.** Una parte chica del lenguaje de `nft`:

- tablas `ip`, `ip6` e `inet`; cadenas de filtro `input`, `forward` y `output`, y de traducción `prerouting` y `postrouting`, estas dos solo en una `table ip`;
- `iifname`, `oifname`, `ip` e `ip6` con `saddr` y `daddr`, `tcp` y `udp` con `sport` y `dport`, `icmp type`, `icmpv6 type`, `ct state`, `meta l4proto` y `meta nfproto`, con `!=` y conjuntos `{ }`;
- `accept`, `drop`, `reject`, `masquerade` y `dnat to`.

Si algo no está en esa lista, nombra la línea y para. Quedan afuera formas comunes del manual: rangos como `1-1023`, nombres de servicio como `ssh`, `ct state vmap` e `ip6 hoplimit`. También para si una regla pide a la vez IPv4 e IPv6, o dos protocolos: ningún paquete la cumple.

**Qué no hace.** No abre conexiones, no mira la red de tu computadora y no usa `nft`: que acepte un archivo no quiere decir que `nft` lo acepte. No sigue el orden de los números de TCP ni vence las entradas con el tiempo. No sabe si un programa escucha en un puerto. No prueba lo que el propio router crea: lee una cadena `output`, pero si la cerrás no te avisa que tampoco salen los mensajes de vecinos del router. Si una regla descarta una respuesta, no la cuenta como respuesta; Linux sí. Muestra un estado también para IPv6, aunque ninguna tabla lo mire. Si dos equipos eligen el mismo puerto para el mismo destino, toma el primero libre desde el 1024; Linux elige uno al azar.

**Qué no prueban los 48 casos.** Son una muestra. Una regla que sobra puede abrir un puerto que no está en ella.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual, y ningún archivo de reglas se cargó con `nft`. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar                       # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh cargar trabajo/reglas.nft   # revisa el archivo y lo carga en el router simulado
sudo bash laboratorio.sh ver                         # lo muestra
sudo bash laboratorio.sh borrar                      # lo borra
```

Necesitás `iproute2`, `nftables`, `procps`, `curl`, `tcpdump` y `python3`, con los nombres de paquete de Debian. Instalarlos puede necesitar internet una vez. Los tres equipos son los namespaces `rd14-adentro`, `rd14-r1` y `rd14-afuera`, y nada se conecta con la red de la máquina. Las reglas se cargan solo en `rd14-r1`. Si ya usás alguno de esos nombres para otra cosa, no lo corras: `armar` y `borrar` los eliminan. Leé el script antes de darle `sudo`.

## Mantenimiento

`bash probar.sh`, como usuario común, comprueba las tablas de la clase, que las capturas salgan de `filtro.py`, treinta rondas al azar resueltas de otra manera, y reglas buenas y malas contra el comprobador. De `laboratorio.sh` mira solamente, con un `ip` de mentira, que las órdenes nombren esos tres namespaces, que se pueda repetir y que no vacíe las reglas si las nuevas tienen un error. En CI no se puede armar la red de verdad: `unshare -Urn` contesta `Operation not permitted`.
