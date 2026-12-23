# Una línea de base con catorce días de flujos

Caso ficticio. Un taller de cajas de música tiene un sensor en el router, que anota lo que mandan sus equipos. Con catorce días guardados se describe lo habitual, se compara con el día quince y se averigua qué quiere decir cada diferencia. Los programas leen archivos: ninguno captura tráfico ni usa la red.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `linea.py` | `dias` junta los flujos de un equipo por día, `destinos` dice con quién habló, `linea` calcula lo habitual y `comparar` lo pone al lado de otro día. |
| `datos/historia.csv` | Los flujos del 17 al 30 de noviembre de 2026. Solo la ida: lo que mandó cada equipo. |
| `datos/dia-15.csv` | Los del 1 de diciembre. |
| `registros/` | Tareas, copias, actualizaciones y destinos necesarios. Son para la parte 4. |
| `preparar.sh` | Crea `trabajo/`, con el archivo de respuestas y otros cuatro equipos para decidir. |
| `check.sh` | Revisa lo que escribiste y dice qué renglón mirar. |

`revisar.py` y `datos.py` arman los datos: abrilos después de la parte 5. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 linea.py dias datos/historia.csv oficina
nano trabajo/respuestas.txt
bash check.sh mano
python3 linea.py linea datos/historia.csv
python3 linea.py comparar datos/historia.csv datos/dia-15.csv
python3 linea.py destinos datos/dia-15.csv oficina
python3 linea.py dias trabajo/historia.csv A
bash check.sh ronda
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 5` arma siempre la ronda 5. Para empezar otra, cambiale el nombre a `trabajo/`. `bash check.sh`, sin nada más, revisa las dos partes.

En `respuestas.txt`, los números pueden ir sin separador (`2430906`) o con puntos o comas de miles, pero sin espacios adentro. Las horas van en UTC, sueltas o con guion: `06 12-21`.

## Las reglas de esta clase

- Los días se cortan a la medianoche UTC, y un flujo cuenta en el día y en la hora en que empezó.
- Los bytes y los destinos están fuera si superan el máximo o no llegan al mínimo de la historia.
- Una hora es habitual si aparece en la mitad de los días o más. Las horas están fuera si hay actividad en una que no es habitual.

## Si algo falla

- **«No such file or directory»** o **«No puedo abrir»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«A no aparece en trabajo/historia.csv»**: ese equipo no tiene ningún flujo en ese archivo. No es una falla.
- **«van tres números, sin espacios adentro»**: el renglón tiene que quedar como `oficina bytes 5200 4100 9800`, con tus números.
- **«revisá mediana»**: con catorce valores ordenados, es el promedio del séptimo y el octavo.
- **«está dos veces en respuestas.txt»**: quedó el renglón vacío del principio y otro con tu respuesta. Dejá uno.
- **«Ya hay una ronda»**: `preparar.sh` no pisa tu trabajo. Cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto: vuelve a armar los datos y los compara, repite las cuentas por otro camino, comprueba que las tres trampas estén, acepta varias formas de escribir lo mismo, rechaza las respuestas equivocadas y resuelve 41 rondas. También comprueba que las salidas publicadas en la clase sean las que salen.

`datos.py` arma los flujos, con equipos y direcciones inventados. No son tráfico capturado. Las direcciones de internet son de rangos reservados para documentación.
