# Tres alertas con el mismo texto

Caso ficticio. La Biblioteca Rodante Amancay tiene un agente de IA que corrige fichas de libros, y una regla que avisa cuando lee muchos archivos de una carpeta nueva para él. Se practica a investigar cada aviso comparando explicaciones: qué evento o qué búsqueda contradice a cada una, y con qué salida se cierra. Todo lee archivos locales: no se usa la red ni se miran registros de tu computadora.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `preparar.sh` | Crea `trabajo/`, con los registros y una carpeta por alerta. |
| `investigar.py` | Corre una consulta, la muestra y la anota en la bitácora de esa alerta. Abre los registros solo para leer. |
| `check.sh` | Revisa tu investigación y dice qué mirar. |

Dentro de `trabajo/`:

| Archivo | Qué es |
| --- | --- |
| `semana.db` | Los registros de AL-31 y AL-34, siempre los mismos. |
| `otra.db` | Los de la parte 5. |
| `alerta-1/`, `alerta-2/` y `alerta-3/` | AL-31, AL-34 y la de la parte 5. |
| `numero.txt` | El número de ronda de la parte 5. |

Dentro de cada `alerta-N/`:

| Archivo | Qué es |
| --- | --- |
| `consultas.sql` | Tus consultas. Cada una empieza con un renglón `-- C1`, `-- C2`... |
| `tabla.csv` | La evidencia en las filas y las explicaciones en las columnas, con C, I o N. |
| `cierre.txt` | La salida, qué queda, con qué evidencia y qué la cambiaría. |
| `bitacora.csv` | Lo que corriste: hora, consulta, cuántas filas dio y el SQL. La escribe `investigar.py`. |

`armar.py`, `revisar.py` y `probar.py` tienen lo que hay que encontrar: abrilos después de la parte 5.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
nano trabajo/alerta-1/consultas.sql
python3 investigar.py 1 C1
python3 investigar.py 1 "SELECT * FROM alertas"
nano trabajo/alerta-1/tabla.csv
nano trabajo/alerta-1/cierre.txt
bash check.sh 1
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 3` arma siempre la ronda 3 de la otra alerta. `bash check.sh`, sin nada más, revisa las tres. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

En `salida` valen también `real problem`, `allowed activity`, `wrong rule` y `cannot be determined`. Si agregás una explicación tuya, sumá una columna `E5` a la tabla: `check.sh` mira que esté completa y no opina sobre ella.

## Las tablas

`eventos` tiene una fila por línea de registro:

| Columna | Qué guarda |
| --- | --- |
| `id` | El archivo y el número de línea de donde salió, como `agente.log:12` |
| `hora`, `hora_llegada` | Cuándo pasó y cuándo se guardó, en UTC |
| `fuente`, `equipo` | De qué registro es y qué equipo lo mandó |
| `actor`, `en_nombre_de` | La cuenta que actuó y, en `agente` y `permisos`, el número de permiso |
| `accion`, `objeto`, `resultado` | Qué hizo, sobre qué y cómo salió. La señal de cada hora es una `accion` más |
| `origen` | La dirección desde la que se actuó, si la línea la dice |
| `original` | La línea tal cual, con todo lo que no entra en las otras columnas |
| `repite` | Si es igual a una línea anterior de la misma fuente, sin contar la llegada, el `id` de la primera |

Un dato que la fuente no trae queda en `NULL`. Las `accion` llevan tilde y eñe: `señal`. `alertas` tiene el `id`, la hora, la regla y el texto de cada aviso.

## Qué revisa `check.sh`

- **Los eventos citados:** que existan y que contradigan de verdad la explicación que marcaste con I.
- **Las búsquedas sin resultados:** las corre sobre los registros y sobre una copia en memoria a la que le agrega lo que tendría que haber encontrado. También cuenta las señales de esa fuente. Vale cualquier consulta que busque lo mismo.
- **La cuenta de archivos distintos:** la repite en una copia con menos archivos y líneas repetidas. Si tu consulta cuenta líneas en lugar de archivos, no vale.
- **La bitácora:** que cada consulta que usaste se haya corrido, y que sea la misma.
- **El cierre:** la salida, qué queda y que la evidencia incluya la prueba principal.

**No lee los textos libres:** esos los comparás con la solución.

## Si algo falla

- **«No such file or directory»** o **«no encuentro trabajo/semana.db»**: no estás en la carpeta del laboratorio, o falta correr `preparar.sh`. `pwd` muestra en cuál estás.
- **«falta «espero»»**: anotá qué esperás ver antes de correr la consulta. Es parte del ejercicio.
- **«SQLite no pudo con la consulta»**: el final del mensaje dice cerca de qué palabra. Suele faltar una coma, una comilla o un `AND`, o queda un `____` sin completar.
- **«no such column»**: un texto va entre comillas simples, `'agente'`. Sin ellas, SQLite busca una columna con ese nombre. Si la consulta va en el comando, encerrala entre comillas dobles.
- **«agregué … y tu búsqueda no lo encontró»**: el aviso dice qué agregó y a qué hora. Buscá qué condición lo deja afuera: suele ser una fecha o un nombre mal escrito.
- **«trae filas»**: para mostrar que algo no aparece, la consulta tiene que buscar justo eso y dar cero filas. `COUNT(*)` siempre da una.
- **«senales: esos números no salen»**: hay una señal por hora entre tu `desde` y tu `hasta`, que no entra.
- **«en E1 va C, I o N»**: falta una letra, o hay una coma de más en `evidencia`. Un texto con comas va entre comillas dobles.
- **«cambió después de la última vez que la corriste»**: corré esa consulta de nuevo con `investigar.py`.
- **«Ya existe trabajo»**: `preparar.sh` no pisa lo que hiciste. Cambiale el nombre a la carpeta.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en unos segundos: da por buenas varias maneras de resolverla, rechaza las equivocadas más probables y resuelve 90 rondas. En cada una compara lo que `revisar.py` deduce de los registros con lo que `armar.py` puso. También comprueba que las salidas publicadas en la clase sean las que salen.
