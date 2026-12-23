# El switch y ARP · práctica local

Para la clase 3 de Redes de datos. Son dos cosas separadas:

| Archivo | Qué es | Dónde corre |
| --- | --- | --- |
| `red.py`, `redes/`, `preparar.sh` y `check.sh` | La práctica obligatoria: una red en texto y las reglas del switch y de ARP | En cualquier computadora con Python 3.9 o más nuevo, sin red y con tu usuario común |
| `laboratorio.sh` | Cuatro equipos y un switch, con network namespaces | Solo en tu máquina virtual Linux, con `sudo` |

## Con la red en texto

```sh
python3 red.py seguir redes/tramas.txt             # cada trama y las tablas al final
python3 red.py capturar redes/arp.txt notebook     # lo que se ve en el cable de un equipo
bash preparar.sh     # arma una ronda al azar en trabajo/, sin pisar otra
bash check.sh        # revisa trabajo/respuestas.txt; sale con 0 si están bien las ocho
```

Escribí tu predicción antes de correr cada orden. Una red es un archivo de texto. Primero van los equipos, uno por puerto, y después los sucesos, uno por línea:

| Línea | Qué hace |
| --- | --- |
| `puertos 5` | Cuántos puertos tiene el switch. Todos tienen algo enchufado y encendido |
| `vence switch 120`, `vence vecinos 900` | Los plazos, en segundos |
| `equipo NOMBRE puerto N ip IP/PREFIJO via ROUTER` | Un equipo. `via` es su default gateway. `ip` y `via` se pueden omitir. Con `router` en lugar de `equipo`, reenvía |
| `trama ORIGEN DESTINO` | Una trama suelta. El destino puede ser `todos` |
| `enviar ORIGEN IP`, `pedir ORIGEN IP` | Un paquete, o un paquete y su respuesta, con ARP si hace falta |
| `esperar SEGUNDOS` | Pasa el tiempo sin tramas |
| `mover NOMBRE PUERTO` | El equipo cambia de puerto sin que el switch se entere |
| `vaciar switch`, `vaciar NOMBRE` | Borra la tabla del switch o la de vecinos de un equipo |
| `apagar NOMBRE`, `encender NOMBRE` | El equipo deja de recibir, o vuelve |

**El programa calcula, no observa.** No abre conexiones ni mira la red de tu computadora. Tampoco es un simulador completo: hay un equipo por puerto, una sola pregunta de ARP por vez, y una entrada vencida se borra, sin el paso intermedio que tiene Linux. No muestra qué pasa después del router. `check.sh` calcula las respuestas con las mismas reglas: sirve para practicar, no para demostrar quién las escribió.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar     # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh ver       # la tabla del switch y las de vecinos
sudo bash laboratorio.sh borrar
```

Hacen falta `iproute2`, `iputils-ping`, `procps` y `tcpdump`, los nombres de los paquetes en Debian. Instalarlos puede necesitar internet una vez. Los namespaces son `rd3-switch`, `rd3-edicion`, `rd3-impresora`, `rd3-notebook` y `rd3-router`, y nada se conecta con la red de la máquina. Si ya usás alguno de esos nombres para otra cosa, no lo corras: `armar` y `borrar` los eliminan. Leé el script antes de darle `sudo`.

## Mantenimiento

`bash probar.sh`, con un usuario común, comprueba las tramas de cada archivo, los dos plazos y treinta rondas al azar, resueltas por otro camino. De `laboratorio.sh` solo mira, con un `ip` de mentira, que las órdenes nombren esos cinco namespaces y que se pueda repetir. En el CI no se puede armar la red de verdad: `unshare -Urn` responde `Operation not permitted`.
