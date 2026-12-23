# Cuatro lugares para mirar la misma red

Caso ficticio. Una salina prueba cuatro sensores: uno en una computadora y tres en su router. Con las capturas guardadas se practica a decidir qué contesta cada lugar, a corregir un reloj, a encontrar paquetes perdidos y a escribir qué se guarda. Los programas leen archivos: ninguno captura tráfico ni usa la red.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `sensor.py` | `mostrar` escribe un renglón por paquete. |
| `capturas/` | Lo que guardó cada sensor: `equipo`, `antes`, `despues` y `tunel`. |
| `contadores/` | Lo que informó cada sensor al terminar. |
| `preparar.sh` | Crea `trabajo/`, con lo que vas a completar y una ronda de eventos. |
| `check.sh` | Revisa lo que escribiste y dice qué mirar. |

`revisar.py`, `capturas.py` y `probar.sh` tienen las respuestas: no los abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 sensor.py mostrar capturas/antes.pcap
cat contadores/antes.txt
nano trabajo/respuestas.txt
bash check.sh lugares
bash check.sh reloj
cat trabajo/eventos.txt
bash check.sh eventos
nano trabajo/guardar.txt
bash check.sh guardar
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 7` arma siempre la ronda 7. Para empezar otra, cambiale el nombre a `trabajo/`. `bash check.sh`, sin nada más, revisa las cuatro partes.

En `respuestas.txt`, el orden de los lugares y de los números no importa, y los acentos tampoco. En `guardar.txt` va un renglón por registro, con esta forma, que es de otra red:

```text
guarda pasillo flujos 15 para 8,9 lee recepcion
```

## Si algo falla

- **«No such file or directory»** o **«No puedo abrir»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«python3: command not found»**: instalá Python desde los paquetes de tu sistema o desde [python.org](https://www.python.org/downloads/). Si no podés, hacé la práctica con las salidas guardadas.
- **«sobra algún lugar»**: por ahí no pasan todos los paquetes que hacen falta, o no se lee el dato que pide la pregunta.
- **«el signo no»**: aplicá tu corrección a un paquete de `equipo`. Tiene que dar la hora de `antes`.
- **«no pasa por "antes"»**: mirá en el plano por dónde va ese paquete.
- **«no lo entiendo»**: compará el renglón con el ejemplo, palabra por palabra.
- **«Ya hay una ronda»**: `preparar.sh` no pisa tu trabajo. Cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en unos segundos. Vuelve a armar las capturas y las compara, contesta las seis preguntas solo con los paquetes de cada lugar, busca los perdidos, prueba respuestas buenas y malas de cada parte y resuelve 61 rondas de eventos. Si está `tcpdump`, comprueba que lea las cuatro capturas. También comprueba que las salidas publicadas en la clase sean las que salen.

`capturas.py` arma los paquetes. Las direcciones de internet son de los bloques reservados para documentación. Hay tres simplificaciones: lo que va adentro del túnel es relleno al azar y no cifrado de verdad, no están los mensajes de control de WireGuard, y se dejaron afuera ARP, DNS y NTP. Los contadores tienen el formato de `tcpdump` y también son inventados.

`sensor.py` lee solo capturas como estas: pcap clásico, IPv4 con TCP o UDP y sin fragmentar. No es una herramienta para otras redes.
