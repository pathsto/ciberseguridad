# Pérdidas, esperas y ritmo · práctica local

Para la clase 9 de Redes de datos. Son tres cosas separadas:

| Archivo | Qué es | Dónde corre |
| --- | --- | --- |
| `ritmo.py`, `preparar.sh` y `check.sh` | La práctica obligatoria: una transferencia por TCP simulada, con un reloj inventado | En cualquier computadora con Python 3.9 o más nuevo, sin red y con tu usuario común |
| `transferir.py` | Una transferencia de verdad entre dos programas | En `127.0.0.1` o dentro del laboratorio |
| `laboratorio.sh` | Tres equipos en fila, con demora o con pérdida | Solo en tu máquina virtual Linux, con `sudo` |

## El simulador

```sh
python3 ritmo.py rto 100 180 110             # las cuentas del RFC 6298, en ms
python3 ritmo.py seguir 6 rtt=40 pierde=3    # una transferencia, línea por línea
python3 ritmo.py medir 2000 perdida=2 semillas=100
bash preparar.sh     # arma una ronda al azar en trabajo/, sin pisar otra
bash check.sh        # revisa trabajo/respuestas.txt; sale con 0 si están bien las siete
```

Escribí tu predicción antes de correr cada orden. Las opciones están en la ayuda: `python3 ritmo.py`.

**El programa calcula, no observa.** No abre conexiones ni mira la red de tu computadora. Con la misma semilla da siempre el mismo resultado. Aplica el arranque lento, la reparación por tres confirmaciones repetidas y el timeout de los RFC [5681](https://www.rfc-editor.org/rfc/rfc5681.html), [6582](https://www.rfc-editor.org/rfc/rfc6582.html) y [6298](https://www.rfc-editor.org/rfc/rfc6298.html), y simplifica todo esto:

- La ida y vuelta es siempre la misma y el enlace no tiene límite de velocidad: mandar uno o mil segmentos tarda igual.
- Solo se pierden segmentos con datos, cada uno por sorteo y sin relación con los demás. No se pierden confirmaciones ni mensajes de la apertura, y nada llega desordenado.
- El receptor confirma cada segmento en el acto y anuncia siempre la misma ventana.
- Al reducir la ventana cuenta todo lo que está en viaje, también lo que el RFC 5681 pide descontar: los segmentos nuevos que salieron con la primera y la segunda repetida.
- Cuenta segmentos, no bytes. No tiene SACK, ni la detección por tiempo ni el control de congestión de Linux (CUBIC). Repite con tres repetidas o cuando vence el timeout; Linux puede hacerlo antes. `minimo=linux` cambia solo el piso del timeout.

Los tiempos sirven para comparar un caso con otro, no para predecir los de una red. En la ronda valen también las palabras `espera`, `repetidas`, `receiver` y `nothing`, los decimales con coma o con punto y una diferencia de hasta 1 ms en los tiempos. El número de segmento tiene que ser exacto. `check.sh` lee la respuesta de la propia ronda: sirve para practicar, no para demostrar quién contestó.

## Una transferencia de verdad

En dos terminales:

```sh
python3 transferir.py recibir 127.0.0.1 20009
python3 transferir.py enviar 127.0.0.1 20009 2000
```

Se cierra con Ctrl+C. En Linux muestra también el RTO, el SRTT, la ventana de congestión y cuántos segmentos se repitieron, según el kernel. Dentro de tu máquina casi no hay demora ni pérdidas.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar     # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh demora    # ida y vuelta de unos 220 ms
sudo bash laboratorio.sh perdida   # r1 descarta 2 de cada 100 hacia videoteca
sudo bash laboratorio.sh normal    # ida y vuelta de unos 20 ms, sin pérdida
sudo bash laboratorio.sh ver       # direcciones, y qué descartó r1
sudo bash laboratorio.sh borrar
```

Hacen falta `iproute2`, `ethtool`, `procps`, `tcpdump` y `python3`, los nombres de los paquetes en Debian. Instalarlos puede necesitar internet una vez. La semilla de `netem` pide Linux 6.6 o más nuevo: Debian 13 lo cumple. Los equipos son los namespaces `rd9-cabina`, `rd9-r1` y `rd9-videoteca`, y nada se conecta con la red de la máquina. Si ya usás alguno de esos nombres para otra cosa, no lo corras: `armar` y `borrar` los eliminan. Leé el script antes de darle `sudo`.

El script apaga `tso`, `gso` y `gro`, que juntan varios segmentos en uno grande. Si quedan encendidos, la captura puede mostrar segmentos de más de 1500 bytes y cada descarte se lleva varios.

## Mantenimiento

`bash probar.sh`, con un usuario común, comprueba las cuentas, los números que cita la clase, 1500 transferencias al azar contra las reglas, veinticinco rondas resueltas por otro camino y dos transferencias en `127.0.0.1`. De `laboratorio.sh` solo mira, con órdenes de mentira, que nombre esos tres namespaces y que se pueda repetir. En el CI no se puede armar la red de verdad: ese usuario no tiene permiso para crear interfaces.
