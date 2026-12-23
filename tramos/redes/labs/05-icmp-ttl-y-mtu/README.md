# Avisos, TTL y MTU · práctica local

Para la clase 5 de Redes de datos. Son dos cosas separadas:

| Archivo | Qué es | Dónde corre |
| --- | --- | --- |
| `avisos.py`, `redes/`, `preparar.sh` y `check.sh` | La práctica obligatoria: redes en texto y las reglas de la clase | En cualquier computadora con Python 3.9 o más nuevo, sin red y con tu usuario común |
| `laboratorio.sh` | La red de la clínica, con network namespaces | Solo en tu máquina virtual Linux, con `sudo` |

## Con redes en texto

```sh
python3 avisos.py mandar redes/clinica.txt recepcion placas datos=1400
python3 avisos.py trazar redes/clinica.txt recepcion placas
bash preparar.sh     # arma una ronda al azar en trabajo/, sin pisar otra
bash check.sh        # revisa trabajo/respuestas.txt; sale con 0 si están bien las siete
```

Escribí tu predicción antes de correr cada orden. Una red es un archivo de texto: `equipo` o `router` y un nombre, y debajo sus líneas.

| Línea | Qué quiere decir |
| --- | --- |
| `interfaz 10.5.0.1/30 mtu 1400` | Su dirección y el MTU de ese enlace; sin `mtu`, 1500 |
| `ruta 192.168.60.0/24 via 10.5.0.2` | Una fila de su tabla. Las de las redes conectadas no se escriben |
| `calla` | No manda avisos ICMP propios |
| `filtra` | No deja pasar los avisos de otros |

Un equipo que no está en el archivo es un equipo ausente. En las respuestas de la ronda valen también los números (`3/1`), otro orden de los tres datos y las palabras en inglés `arrives`, `no-route`, `absent` y `yes`.

**El programa calcula, no observa.** No abre conexiones ni mira la red de tu computadora. Supone que la respuesta de un `ping` sale sin DF, como en [el kernel de Linux 6.12](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/icmp.c), y que cada router mira la ruta, el TTL, el tamaño y el vecino, en ese orden. No tiene tiempos, límites de avisos, `rp_filter`, memoria del MTU avisado ni fragmentos que se pierdan. En IPv6 tampoco parte en el origen. `check.sh` calcula las respuestas con las mismas reglas. Sirve para practicar, no para demostrar quién las escribió.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar     # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh ver
sudo bash laboratorio.sh callar    # r1 deja de mandar y de pasar dos tipos de aviso
sudo bash laboratorio.sh hablar    # los devuelve
sudo bash laboratorio.sh borrar
```

Hacen falta `iproute2`, `iputils-ping`, `iputils-tracepath`, `nftables`, `procps` y `tcpdump`, los nombres de los paquetes en Debian. Instalarlos puede necesitar internet una vez. Los cuatro equipos son los namespaces `rd5-recepcion`, `rd5-r1`, `rd5-r2` y `rd5-placas`, y nada se conecta con la red de la máquina. El filtro de `callar` queda adentro de `rd5-r1`. Si ya usás alguno de esos nombres para otra cosa, no lo corras: `armar` y `borrar` los eliminan. Leé el script antes de darle `sudo`.

## Mantenimiento

`bash probar.sh`, con un usuario común, comprueba las cuatro fallas, los límites de tamaño, las trazas y treinta rondas al azar, resueltas por otro camino. De `laboratorio.sh` solo mira, con un `ip` de mentira, que las órdenes nombren esos cuatro namespaces y que se pueda repetir. En el CI no se puede armar la red de verdad: ese usuario no tiene permiso para crear interfaces.
