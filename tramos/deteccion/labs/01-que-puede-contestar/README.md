# Una semana de registros con huecos

Caso ficticio. La Biblioteca Rodante Amancay guarda registros de cuatro fuentes, y cada fuente de cada equipo manda una señal por hora. Con una semana guardada en SQLite se practica a decidir qué preguntas se pueden contestar: qué falta, qué llegó tarde y qué llegó dos veces. Todo lee archivos locales: no se usa la red ni se miran registros de tu computadora.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `preparar.sh` | Crea `trabajo/`, con las dos bases y los archivos para completar. |
| `consultar.py` | Corre una consulta, escrita en el comando o en un archivo `.sql`. Abre la base solo para leer. |
| `consultas/` | Dos consultas hechas, `cuenta.sql` y `demora.sql`, y una para completar, `huecos.sql`. |
| `check.sh` | Compara lo que anotaste con las bases y dice qué dato mirar. |

Dentro de `trabajo/`:

| Archivo | Qué es |
| --- | --- |
| `semana.db` y `respuestas.txt` | La semana de la clase y lo que anotás de ella. |
| `otra.db` y `otra.txt` | La semana de la parte 6 y lo que anotás de ella. |
| `huecos.sql` | Tu copia de la consulta para completar. |
| `numero.txt` | El número de ronda. |

`semana.py` arma las semanas y `revisar.py` tiene la solución: abrilos después de la parte 6. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 consultar.py trabajo/semana.db consultas/cuenta.sql
nano trabajo/huecos.sql
python3 consultar.py trabajo/semana.db trabajo/huecos.sql
nano trabajo/respuestas.txt
bash check.sh semana
bash check.sh otra
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 3` arma siempre la ronda 3 de la otra semana; la de la clase es siempre la misma. Para empezar otra ronda, cambiale el nombre a `trabajo/`. `bash check.sh`, sin nada más, revisa las dos.

## La tabla `eventos`

| Columna | Qué guarda |
| --- | --- |
| `id` | El archivo y el número de la línea original, como `flujos.log:271` |
| `hora`, `hora_llegada` | Cuándo pasó y cuándo se guardó, en UTC |
| `fuente`, `equipo` | De qué registro es y qué equipo lo mandó |
| `actor`, `en_nombre_de` | La cuenta que actuó y, si es el agente, quién se lo pidió |
| `accion`, `objeto`, `resultado` | Qué hizo, sobre qué y cómo salió. La señal es una `accion` más |
| `origen` | La dirección desde la que se actuó, como `10.4.1.21`, si la línea la dice |
| `original` | La línea tal cual |
| `repite` | Si es igual a una línea anterior de la misma fuente, sin contar la llegada, el `id` de la primera |

Un dato que la fuente no trae queda en `NULL`.

## Si algo falla

- **«No such file or directory»** o **«No encuentro trabajo/semana.db»**: no estás en la carpeta del laboratorio, o falta correr `preparar.sh`. `pwd` muestra en cuál estás.
- **«no such column: ____»**: queda un `____` sin completar en `huecos.sql`.
- **«near … syntax error»**: mirá la palabra que nombra y la línea anterior. Suele faltar una coma, una comilla o un `AND`.
- **La consulta da cero filas y no lo esperabas**: revisá la `ñ` de `señal` y que la hora tenga la forma `2026-11-09T14`.
- **La consulta tarda mucho**: Ctrl-C la corta. Suele faltar la comparación de la hora en el `LEFT JOIN`.
- **«revisá hasta»**: es la primera hora que ya no tiene el problema, no la última que lo tiene.
- **«Ya hay una ronda»**: `preparar.sh` no pisa tu trabajo. Cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto: corre las consultas de la solución, acepta varias formas de escribir las respuestas, rechaza respuestas equivocadas y resuelve 31 rondas con las mismas consultas. También comprueba que las salidas publicadas en la clase sean las que salen.
