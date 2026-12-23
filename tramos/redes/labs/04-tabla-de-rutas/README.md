# Tablas de rutas · práctica local

Para la clase 4 de Redes de datos. Son dos cosas separadas:

| Archivo | Qué es | Dónde corre |
| --- | --- | --- |
| `rutas.py`, `redes/`, `preparar.sh` y `check.sh` | La práctica obligatoria: tablas en texto y la regla del prefijo más largo | En cualquier computadora con Python 3.9 o más nuevo, sin red y con tu usuario común |
| `laboratorio.sh` | Dos redes unidas por un router, con network namespaces | Solo en tu máquina virtual Linux, con `sudo` |

## Con tablas en texto

```sh
python3 rutas.py elegir redes/central.txt central 172.16.0.77
python3 rutas.py recorrer redes/imprenta-a.txt caja plotter
bash preparar.sh     # arma una ronda al azar en trabajo/, sin pisar otra
bash check.sh        # revisa trabajo/respuestas.txt; sale con 0 si están bien las seis
```

Escribí tu predicción antes de correr cada orden. Una red es un archivo de texto: `equipo` o `router` y un nombre, sus líneas `interfaz` y sus líneas `ruta <destino> via <router>`. La diferencia entre `equipo` y `router` es que el segundo reenvía. La fila de cada red conectada no se escribe: sale de la interfaz.

El programa no abre conexiones ni mira la red de tu computadora. Tampoco es un simulador completo: no recorre la vuelta si el pedido no llega, y no tiene filtros, avisos de error, tiempos ni equipos apagados. `check.sh` calcula las respuestas con la misma regla. Sirve para practicar, no para demostrar quién las escribió.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar     # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh ver
sudo bash laboratorio.sh borrar
```

Hacen falta `iproute2`, `iputils-ping`, `procps` y `tcpdump`, los nombres de los paquetes en Debian. Instalarlos puede necesitar internet una vez. Los tres equipos son los namespaces `rd4-caja`, `rd4-r1` y `rd4-plotter`, y nada se conecta con la red de la máquina. Si ya usás alguno de esos nombres para otra cosa, no lo corras: `armar` y `borrar` los eliminan. Leé el script antes de darle `sudo`.

## Mantenimiento

`bash probar.sh`, con un usuario común, comprueba las filas elegidas, los recorridos y veinte rondas al azar, resueltas por otro camino. De `laboratorio.sh` solo mira, con un `ip` de mentira, que las órdenes nombren esos tres namespaces y que se pueda repetir. En el CI no se puede armar la red de verdad: `unshare -Urn` responde `Operation not permitted`.
