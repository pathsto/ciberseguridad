# IPv6 en la misma red · práctica local

Para la clase 6 de Redes de datos. Son dos cosas separadas:

| Archivo | Qué es | Dónde corre |
| --- | --- | --- |
| `red6.py`, `redes/`, `preparar.sh` y `check.sh` | La práctica obligatoria: direcciones y redes en texto | En cualquier computadora con Python 3.9 o más nuevo, sin red y con tu usuario común |
| `laboratorio.sh` | La imprenta con IPv4 y con IPv6, con network namespaces | Solo en tu máquina virtual Linux, con `sudo` |

## Con redes en texto

```sh
python3 red6.py escribir 2001:0db8:0020:0000:0000:0000:0000:0030
python3 red6.py formar fe80::/64 mac 00:00:5e:00:53:10
python3 red6.py direcciones redes/imprenta.txt caja
python3 red6.py probar redes/imprenta.txt caja 2001:db8:20::30
python3 red6.py --sin-ipv4 pedir redes/imprenta.txt caja plotter.imprenta.test 8080
bash preparar.sh       # arma una ronda al azar en trabajo/, sin pisar otra
bash check.sh ronda    # revisa trabajo/respuestas.txt
bash check.sh red      # revisa trabajo/inmobiliaria.txt
bash check.sh          # las dos cosas; sale con 0 si están bien
```

Escribí tu predicción antes de correr cada orden. **El programa calcula, no observa:** no abre conexiones ni mira la red de tu computadora.

Una red es un archivo de texto. Estas son sus líneas:

| Línea | Qué dice |
| --- | --- |
| `equipo caja`, `router r1` | empieza un equipo; el router no arma direcciones con anuncios de otros |
| `interfaz eth0 mostrador 00:00:5e:00:53:10` | nombre, cable al que está enchufada y MAC |
| `ip 2001:db8:20::30/64` | una dirección puesta a mano en esa interfaz |
| `anuncia 2001:db8:10::/64` | el router anuncia ese prefijo en ese cable, y se ofrece como ruta por defecto |
| `anuncia-dns 2001:db8:10::53` | en el mismo anuncio, un servidor de nombres |
| `reenvia ipv4 ipv6` | qué reenvía |
| `final mac`, `final estable CLAVE` | cómo arma el equipo la parte final |
| `temporal 6c1e:93d7:0a5b:e248` | además, una dirección temporal con esa parte final |
| `ruta ::/0 via fe80::1%eth0` | una ruta puesta a mano |
| `dns 192.168.10.53` | a quién le pregunta los nombres |
| `escucha :: 8080` | un programa que acepta pedidos en ese puerto |
| `nombre plotter.imprenta.test 2001:db8:20::30` | una dirección para un nombre |

No es un simulador completo. No tiene filtros, tiempos, avisos de error ni vecinos apagados. En este programa, `escucha ::` acepta solo IPv6; en Linux depende de un ajuste y del programa. `estable` usa la idea del RFC 7217, pero no es el código de Linux: los números no van a coincidir con los de tu máquina. `check.sh` acepta cualquier reparación que ande. Sirve para practicar, no para demostrar quién la escribió.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar          # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh armar opaca    # igual, pero la parte final de la caja no sale de su MAC
sudo bash laboratorio.sh ver            # muestra direcciones y rutas
sudo bash laboratorio.sh sin-ipv4       # les quita IPv4 a los tres equipos simulados
sudo bash laboratorio.sh borrar         # borra todo lo del laboratorio
```

Hacen falta `iproute2`, `iputils-ping`, `procps`, `tcpdump` y `radvd`, los nombres de los paquetes en Debian. Instalarlos puede necesitar internet una vez. `radvd` es el programa que manda los anuncios del router: el laboratorio corre uno propio, adentro de `rd6-r1`. Si el paquete dejó además un servicio y no lo usás, apagalo con `sudo systemctl disable --now radvd`. El del laboratorio corre como root mientras está armado. En sus anuncios no pone la dirección física de `r1` (`AdvSourceLLAddress off`), para que la caja tenga que preguntarla; en una red real suele venir.

Los tres equipos son los namespaces `rd6-caja`, `rd6-r1` y `rd6-plotter`, y nada se conecta con la red de la máquina. Si ya usás alguno de esos nombres, o la carpeta `/run/rd6-lab`, para otra cosa, no lo corras: `armar` y `borrar` los eliminan. Leé el script antes de darle `sudo`.

## Mantenimiento

`bash probar.sh`, con un usuario común, comprueba las cuentas, los recorridos, veinte rondas al azar resueltas por otro camino y varias reparaciones de la inmobiliaria, buenas y malas. De `laboratorio.sh` solo mira, con un `ip` de mentira, que las órdenes nombren esos tres namespaces y que se pueda repetir. En el CI no se puede armar la red de verdad: `unshare -Urn` responde `Operation not permitted`.
