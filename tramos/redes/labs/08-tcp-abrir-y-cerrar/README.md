# Abrir y cerrar una conexión TCP · práctica local

Para la clase 8 de Redes de datos. Son tres cosas separadas:

| Archivo | Qué es | Dónde corre |
| --- | --- | --- |
| `tcp.py`, `casos/`, `redes/`, `preparar.sh` y `check.sh` | Las partes 2 y 6: los números de una conexión y qué segmento llega | En cualquier computadora con Python 3.9 o más nuevo, sin red |
| `check.sh servidor` | Prueba tu servidor de la parte 5 | Python 3.10 o más nuevo; usa `127.0.0.1` y un puerto libre |
| `laboratorio.sh` | Opcional: dos equipos y un router, con network namespaces | Solo en tu máquina virtual Linux, con `sudo` |

## Calcular

```sh
python3 tcp.py numeros casos/practica.txt
python3 tcp.py conectar redes/sin-vuelta.txt estudio fonoteca 20008
bash preparar.sh     # arma una ronda al azar en trabajo/, sin pisar otra
bash check.sh        # revisa trabajo/respuestas.txt; sale con 0 si está todo bien
```

`tcp.py` **calcula, no observa**: no abre conexiones ni mira tu red. Supone que ningún segmento se pierde salvo por falta de ruta, que cada envío se confirma aparte y que no hay filtros ni `rp_filter`. Una red se escribe como en `redes/`: `equipo` o `router`, y sus líneas `interfaz`, `ruta <destino> via <router>` y `escucha <puerto>`. La fila de cada red conectada sale de la interfaz.

## Probar tu servidor

```sh
bash check.sh servidor ~/redes08/servidor_2.py
```

Abre tu programa con un número de puerto, hace de cliente y dice qué falta. Tarda menos de un minuto y cierra lo que abre. Espera que el servidor escriba un renglón cuando ya escucha, que conteste `disponible` y que después cierre la conexión, también con un cliente que no pide nada, uno que se va y uno que corta de golpe. No importa de qué forma la cierres. No comprueba que se libere el descriptor.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar     # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh ver
sudo bash laboratorio.sh borrar
```

Hacen falta `iproute2`, `procps`, `tcpdump` y `curl`, los nombres de los paquetes en Debian. Los tres equipos son los namespaces `rd8-estudio`, `rd8-r1` y `rd8-fonoteca`, y nada se conecta con la red de la máquina. Si ya usás alguno de esos nombres, no lo corras: `armar` y `borrar` los eliminan.

## Mantenimiento

`bash probar.sh`, con un usuario común, tarda poco más de un minuto, porque espera que venza un `TIME-WAIT`. Vuelve a hacer las cuentas por otro camino, resuelve veinte rondas, corre en `127.0.0.1` las consolas y los programas que publica la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte tres servidores que cumplen y rechace ocho que no. Necesita Linux, `ss` y los puertos 20008 a 20011 libres. De `laboratorio.sh` solo mira, con un `ip` de mentira, qué namespaces nombra. Tiene las respuestas: no lo uses como referencia del ejercicio.
