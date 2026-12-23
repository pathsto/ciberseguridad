# Un servidor HTTP propio

Caso ficticio. Un servidor de práctica con los precios de la ferretería de Marta, para escribir pedidos HTTP a mano y ver qué contesta. Todo pasa en `127.0.0.1`: nada sale de tu máquina, salvo una consulta por un nombre terminado en `.test`, reservado para pruebas.

Necesitás Linux (sirve la máquina virtual del tramo de Arquitectura), Python 3.10 o posterior, Bash y `curl`. No hacen falta permisos especiales ni cuentas. En macOS anda casi todo, pero el puerto mudo puede comportarse distinto: usá la máquina virtual para esa parte.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `servidor.py` | Abre la ferretería en el puerto 8012, un intermediario en el 8013 y un puerto que no contesta en el 8014. El 8015 queda libre a propósito. |
| `enviar.py` | Manda un archivo tal cual por una conexión y muestra lo que llega, con los fines de línea a la vista. No sabe HTTP. |
| `preparar.sh` | Arma una conexión con varias respuestas en `trabajo/`. |
| `check.sh` | Compara tus respuestas con esa conexión y dice qué revisar. |

`ronda.py` y `comun.py` los usan los demás. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta, en una terminal:

```sh
python3 servidor.py
```

Dejala abierta: ahí se ve cada conexión y cada pedido. Se cierra con Ctrl-C, o sola a los 90 minutos. En otra terminal, en la misma carpeta, seguí la práctica.

Para la parte 3 no hace falta el servidor:

```sh
bash preparar.sh
cat trabajo/conexion.txt
nano trabajo/respuestas.txt
bash check.sh
```

`bash preparar.sh 12` arma siempre la ronda 12. Para empezar otra ronda, cambiale el nombre a `trabajo/`.

## Si algo falla

- **«No puedo usar los puertos»**: otro programa ocupa alguno, o quedó abierto un servidor anterior. Miralo con `ss -ltn` o usá otros con `python3 servidor.py --puerto 9012`, y sumá lo mismo a los números de la práctica.
- **`enviar.py` dice que no hubo conexión**: fijate que `servidor.py` siga abierto en la otra terminal.
- **Un 408 que no esperabas**: al pedido le falta la línea en blanco del final. Mirá lo que mandaste en la salida de `enviar.py`: cada línea tiene que terminar en `\r\n`.

## Mantenimiento

`bash probar.sh` levanta el servidor, hace todos los pedidos de la práctica, resuelve tres rondas y cierra todo. Usa una carpeta temporal. `PUERTO=9012 bash probar.sh` cambia los puertos.

El servidor no manda la cabecera `Date`, para que las salidas se puedan comparar. Un servidor con reloj tiene que mandarla en las respuestas 2xx, 3xx y 4xx. Rechaza cualquier pedido con cuerpo.
