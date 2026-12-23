# DHCP · práctica local

Para la clase 10 de Redes de datos. Son dos cosas separadas:

| Archivo | Qué es | Dónde corre |
| --- | --- | --- |
| `dhcp.py`, `redes/`, `clase/`, `preparar.sh` y `check.sh` | La práctica obligatoria: mensajes DHCP en archivos y qué anda con lo entregado | En cualquier computadora con Python 3.9 o más nuevo, sin red y con tu usuario común |
| `laboratorio.sh` | Un servidor y un cliente DHCP de verdad, con network namespaces | Solo en tu máquina virtual Linux, con `sudo` |

## Con mensajes en archivos

```sh
python3 dhcp.py leer clase/mensajes.txt 4
python3 dhcp.py intercambio redes/variante-a.txt recepcion
python3 dhcp.py probar redes/variante-a.txt recepcion
python3 dhcp.py tiempos 8h 3h 9h     # el servidor calla entre las 3 y las 9 horas
bash preparar.sh                     # arma una ronda al azar en trabajo/, sin pisar otra
bash check.sh ronda                  # revisa trabajo/respuestas.txt
bash check.sh red                    # revisa trabajo/centro.txt
```

Escribí tu predicción antes de correr cada orden. `dhcp.py` arma los mensajes byte por byte y los vuelve a leer. **No abre conexiones ni mira la red de tu computadora.** `clase/mensajes.txt` y `clase/mensajes.pcap` los armó este programa: no se capturaron en una red.

Una red es un archivo de texto:

| Línea | Qué dice |
| --- | --- |
| `red 10.40.0.0/24` | La red verdadera |
| `equipo NOMBRE IP MAC [reenvia]` | Un equipo de esa red. Con `reenvia`, hace de router |
| `cliente NOMBRE MAC` | Un equipo que pide su configuración |
| `afuera NOMBRE IP` | Un destino en otra red |
| `nombre NOMBRE IP` | Un nombre y su dirección |
| `resuelve IP` | Quién contesta consultas de nombres |
| `libres IP IP` | Entre qué direcciones se sabe que no hay ninguna puesta a mano |
| `dhcp IP` | El servidor. Debajo van `rango`, `mascara`, `router`, `dns` y `duracion`: lo que entrega |
| `tiene CLIENTE IP/PREFIJO router IP dns IP` | Lo que un cliente recibió antes y sigue usando |

En este programa, si falta la línea `router`, el servidor no entrega ese dato. `dnsmasq` hace otra cosa: entrega su propia dirección.

No es un simulador completo. No tiene filtros ni equipos apagados, un cliente que no recibe nada no se pone una `169.254.x.x`, supone que la vuelta anda, y las direcciones se entregan en el orden en que están los clientes. `check.sh` sirve para practicar, no para demostrar quién escribió las respuestas.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar              # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh pedir              # el cliente pide su configuración desde cero
sudo bash laboratorio.sh servidor bien      # también: servidor mal, servidor apagado
sudo bash laboratorio.sh ver
sudo bash laboratorio.sh borrar
```

Hacen falta `dnsmasq-base`, `dhcpcd-base`, `tcpdump`, `iproute2`, `iputils-ping` y `procps`, los nombres de los paquetes en Debian. Instalarlos puede necesitar internet una vez.

Los equipos son los namespaces `rd10-switch`, `rd10-recepcion`, `rd10-servidor` y `rd10-router`. No hay ningún cable hacia la red de la máquina: el servidor DHCP solo puede oír al cliente del laboratorio. Lo que se escribe en el disco es `/run/rd10-lab` y los archivos que `dhcpcd` guarda para la interfaz `rd10c`. Si ya usás alguno de esos nombres para otra cosa, no lo corras: `armar` y `borrar` los eliminan. Leé el script antes de darle `sudo`.

**Si tu máquina virtual ya usa `dhcpcd` para su propia red, no lo corras.** Ese programa atiende órdenes en `/run/dhcpcd/sock`, un archivo que un network namespace no separa: el cliente del laboratorio podría pasarle la orden al de tu máquina. El script lo mira antes de tocar nada y se niega. La ruta sale de [dhcpcd(8)](https://manpages.debian.org/trixie/dhcpcd-base/dhcpcd.8.en.html). La negativa se prueba con un socket de mentira; con el `dhcpcd` de una máquina no se probó.

**No corras un servidor DHCP en una red que compartís con otros:** los demás equipos podrían tomar su configuración de él.

## Mantenimiento

`bash probar.sh`, con un usuario común, vuelve a leer los mensajes con otro código, revisa sus checksums, las variantes, la renovación, cuarenta rondas al azar y varias reparaciones de la red de la parte 5, buenas y malas. De `laboratorio.sh` solo mira, con un `ip` de mentira, que las órdenes nombren esos cuatro namespaces, que se pueda repetir y que se niegue si encuentra el socket de `dhcpcd`.

`python3 dhcp.py guardar redes/variante-a.txt recepcion clase` vuelve a armar los archivos de `clase/`. Si cambian los bytes, hay que cambiar también los de la parte 2 de la práctica.
