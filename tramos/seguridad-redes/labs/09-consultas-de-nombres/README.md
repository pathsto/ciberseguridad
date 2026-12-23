# Cruzar consultas de nombres, préstamos y flujos

Caso ficticio. Una sodería guarda las consultas que recibe su servidor de nombres (DNS), los préstamos de direcciones (DHCP) y los flujos que pasan por su router. Con los registros de un día se practica a decir qué equipo preguntó por un nombre, si después se conectó y qué no se puede saber. Los programas leen archivos: ninguno pregunta nombres, captura tráfico ni usa la red.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `registros.py` | `mostrar` escribe un archivo en columnas, entero o filtrado, y `resumir` cuenta una serie de consultas. |
| `datos/consultas.csv` | Lo que le preguntaron al servidor de nombres de la sodería, en UTC. |
| `datos/prestamos.csv` | Qué equipo tuvo cada dirección, en hora local (`-03:00`). |
| `datos/flujos.csv` | Quién le mandó paquetes a quién, en UTC. |
| `datos/rafaga.csv` y `datos/largos.csv` | Dos series de consultas raras, en UTC. |
| `preparar.sh` | Crea `trabajo/`, con los archivos para tus respuestas y los registros de otro día. |
| `check.sh` | Revisa lo que escribiste y dice qué mirar. |

`revisar.py` y `rondas.py` arman la ronda y saben las respuestas: abrilos después de la parte 5. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 registros.py mostrar datos/consultas.csv
python3 registros.py mostrar datos/flujos.csv 10.7.1.34
nano trabajo/respuestas.txt
bash check.sh cruces
bash check.sh ronda
nano trabajo/linea.csv
bash check.sh linea
bash check.sh sueltos
python3 registros.py resumir datos/rafaga.csv
bash check.sh series
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 3` arma siempre la ronda 3. Para empezar otra, cambiale el nombre a `trabajo/`. `bash check.sh`, sin nada más, revisa las cinco partes: los cruces (`cruces`), la ronda (`ronda`), la línea de tiempo (`linea`), los flujos sin consulta (`sueltos`) y las dos series (`series`).

En `respuestas.txt`, `F7` y `F07` son lo mismo, y el orden de los datos de un renglón no importa. También valen `with`, `without` y `none`. En `linea.csv` podés separar con comas, punto y coma, tabulaciones o `|`, y la hora va en UTC, sola (`11:20:02`) o con la fecha (`2026-11-18T11:20:02Z`).

## Si algo falla

- **«No such file or directory»** o **«No puedo abrir»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«revisá el préstamo»**: fijate a qué hora UTC empieza y termina cada préstamo de esa dirección. Las horas del archivo son locales.
- **«revisá la dirección»**: sale de la columna `respuestas` de esa consulta. Si trajo más de una, va la del flujo.
- **«revisá el flujo»**: tiene que ser del mismo equipo, posterior a la consulta y hacia una dirección que recibió. Si no hay ninguno, va `ninguno`.
- **«revisá la vuelta»**: buscá un flujo con las mismas direcciones y puertos, cambiados de lugar.
- **«no entiendo»**: compará tu renglón con los ejemplos que están arriba en `respuestas.txt`.
- **«esa hora no es la de»**: la hora de la línea de tiempo es la del registro que citás, en UTC. En préstamos y flujos vale la de inicio o la de fin.
- **«Falta citar el registro que muestra»**: a tu línea le falta un paso. El aviso dice cuál, no con qué registro.
- **«Ya hay una ronda»**: `preparar.sh` no pisa tu trabajo. Cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto: vuelve a armar las dos series y las compara, da por buenas varias formas de escribir lo mismo, rechaza las respuestas equivocadas más probables y resuelve 61 rondas por otro camino que el de `revisar.py`. También comprueba que las salidas publicadas en la clase sean las que salen.

Los registros del día están escritos a mano y las series y las rondas las inventa `rondas.py`. Los nombres terminan en `.example` o `.test`, las direcciones de internet son de los rangos de documentación y las MAC, de `00:00:5e:00:53:xx`, el rango reservado para ejemplos.
