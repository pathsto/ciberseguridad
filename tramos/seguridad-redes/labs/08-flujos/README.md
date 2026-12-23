# Resumir una captura en flujos

Caso ficticio. Un mariposario tiene un sensor en el router que une sus equipos con sus servidores. Con una captura guardada de treinta paquetes y dos series de flujos, se practica a resumir, a comparar con otra herramienta y a decir qué no muestran los renglones. Los programas leen archivos: ninguno captura tráfico ni usa la red.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `flujos.py` | `mostrar` escribe un renglón por paquete, `agrupar` arma los flujos y `contar` dice cuántos valores distintos hay. |
| `datos/captura.pcap` | Los treinta paquetes de la práctica. |
| `datos/ejemplo.pcap` | Los siete paquetes de la primera lectura. |
| `datos/conn.log` | Lo que escribió Zeek al leer `captura.pcap`. |
| `datos/serie-1.csv` y `datos/serie-2.csv` | Dos series de conexiones cortas sin respuesta. |
| `preparar.sh` | Crea `trabajo/`, con el archivo para tus flujos y cuatro series para decidir. |
| `check.sh` | Revisa lo que escribiste y dice qué renglón mirar. |

`revisar.py` y `capturas.py` arman las series: abrilos después de la parte 5. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 flujos.py mostrar datos/captura.pcap
nano trabajo/respuestas.txt
nano trabajo/flujos.csv
bash check.sh flujos
python3 flujos.py contar datos/serie-1.csv
bash check.sh series
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 3` arma siempre la ronda 3. Para empezar otra, cambiale el nombre a `trabajo/`. `bash check.sh`, sin nada más, revisa las dos partes.

En `flujos.csv`, el orden de los renglones no importa. La hora va en UTC, sola (`13:20:02.110`) o con fecha (`2026-11-04T13:20:02.110Z`). Se puede separar con coma, punto y coma o tabulación.

## Si algo falla

- **«No such file or directory»** o **«No puedo abrir»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Falta el silencio en respuestas.txt»**: el renglón tiene que quedar como `silencio 90`, con tu número.
- **«revisá bytes»**: fijate si sumaste la columna `datos` en lugar de `IP`.
- **«revisá inicio, fin»**: las horas son del primer y del último paquete de **ese** sentido, en UTC. Si una planilla de cálculo te cambió el formato, abrí el archivo con un editor de texto y corregilo ahí.
- **«revisá fin, paquetes, bytes»**: el flujo empieza bien y se corta en otro lugar. Compará la pausa con tu silencio.
- **«sobra, está repetido o alguna dirección o puerto no es de la captura»**: puede ser un flujo escrito dos veces, un número mal copiado o una vuelta anotada con el sentido de la ida.
- **«Ya hay una ronda»**: `preparar.sh` no pisa tu trabajo. Cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto: vuelve a armar los datos y los compara, prueba once silencios, cruza `conn.log` con los flujos, da por buenas varias formas de escribir lo mismo, rechaza siete errores y resuelve 41 rondas. También comprueba que las salidas publicadas en la clase sean las que salen.

`capturas.py` arma los paquetes y las series, con direcciones inventadas. `conn.log` lo escribió Zeek 9.0.2 el 23 de diciembre de 2026, con la imagen `zeek/zeek:lts` (`sha256:3e411089767bdcb3c5e6c07c1326d8bbad95a7a5515c7fc345ca48373ca66366`), una sola vez y en el CI. `probar.sh` no vuelve a correr Zeek. El comando fue:

```sh
zeek -r captura.pcap LogAscii::use_json=T LogAscii::json_timestamps=JSON::TS_ISO8601
```

`flujos.py` lee solo capturas como estas: pcap clásico, Ethernet, IPv4 con TCP o UDP y sin fragmentar. No es una herramienta para otras redes.
